"""LangGraph orchestration for offline deterministic or real LangChain agents."""
from __future__ import annotations

from pathlib import Path
import ast
import logging
from typing import Literal

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, StateGraph

from agents.code_reviewer import review_generated_code, save_review_report
from agents.cobol_analyzer import analysis_json, analyze_file, load_cobol_source
from agents.langchain_agents import (
    AnalyzerInput,
    ConverterInput,
    SpecificationInput,
    create_all_agents,
)
from agents.python_converter import generate_python_code
from agents.spec_generator import SpecificationGeneratorAgent, load_analysis_json, load_specification, save_specification
from agents.testing_agent import run_python_tests, save_test_results, save_validation_report
from workflow.state import ModernizationState

logger = logging.getLogger(__name__)


def _root(state: ModernizationState) -> Path:
    return Path(state.get("project_root", "."))


def _used_langchain(state: ModernizationState) -> bool:
    return state.get("agent_mode") == "langchain"


def _specification_path(state: ModernizationState, root: Path) -> Path:
    """Return the specification selected for the current COBOL program."""
    saved_path = state.get("specification_path")
    return Path(saved_path) if saved_path else root / "specs" / "customer_account_spec.yaml"


def _invocation_update(state: ModernizationState, name: str) -> dict[str, int]:
    counts = dict(state.get("agent_invocations", {}))
    counts[name] = counts.get(name, 0) + 1
    return counts


def analyzer_node(state: ModernizationState, agents=None) -> dict:
    """Analyze the COBOL input and save its JSON facts."""
    root = _root(state)
    input_path = Path(state["input_path"])
    if not input_path.is_absolute():
        input_path = root / input_path
    analysis = (agents["cobol_analyzer"].invoke(AnalyzerInput(source_path=str(input_path)))
                if _used_langchain(state) else analyze_file(input_path))
    output = root / "output" / "analysis" / f"{input_path.stem}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(analysis_json(analysis), encoding="utf-8")
    analysis_data = {input_path.name: analysis.model_dump(mode="json")}
    return {"analysis": analysis_data, "cobol_analysis": analysis_data,
            "cobol_source": load_cobol_source(input_path), "current_stage": "analyzed",
            "agent_invocations": _invocation_update(state, "cobol_analyzer") if _used_langchain(state) else {}}


def specification_node(state: ModernizationState, agents=None) -> dict:
    """Create the YAML specification from analyzer JSON."""
    root = _root(state)
    analysis_paths = [root / "output" / "analysis" / f"{Path(state['input_path']).stem}.json"]
    copybook = root / "output" / "analysis" / "CPCI01.json"
    if copybook.exists() and copybook not in analysis_paths:
        analysis_paths.append(copybook)
    if _used_langchain(state):
        spec = agents["specification_generator"].invoke(
            SpecificationInput(analysis_paths=[str(path) for path in analysis_paths]))
        spec = spec.model_copy(update={
            "metadata": spec.metadata.model_copy(update={
                "generation_mode": "openai_langchain",
                "fact_sources": [path.name for path in analysis_paths],
            })
        })
    else:
        spec = SpecificationGeneratorAgent().generate([load_analysis_json(path) for path in analysis_paths], offline=True)
    program_name = (spec.program.program_id or Path(state["input_path"]).stem.split(".")[0]).upper()
    output_name = "customer_account_spec.yaml" if program_name == "CIINQ" else f"{program_name}_spec.yaml"
    output = root / "specs" / output_name
    save_specification(spec, output)
    spec_data = spec.model_dump(mode="json")
    return {"agent_spec": spec_data, "specification": spec_data, "specification_path": str(output),
            "current_stage": "specified",
            "agent_invocations": _invocation_update(state, "specification_generator") if _used_langchain(state) else {}}


def converter_node(state: ModernizationState, agents=None) -> dict:
    """Generate Python code from the validated specification."""
    root = _root(state)
    spec_path = _specification_path(state, root)
    if _used_langchain(state):
        result = agents["python_converter"].invoke(
            ConverterInput(specification_path=str(spec_path), output_dir=str(root / "output" / "python"),
                           review_feedback=state.get("review_feedback", "")))
        destination = root / "output" / "python"
        destination.mkdir(parents=True, exist_ok=True)
        paths = []
        for generated in result.files:
            target = destination / Path(generated.path).name
            target.write_text(generated.content, encoding="utf-8")
            paths.append(target)
        if not paths:
            paths = [Path(path) for path in result.generated_files]
        if not paths:
            raise RuntimeError("Python Converter Agent returned no generated files")
        if not any(path.suffix == ".py" for path in paths):
            raise RuntimeError("Python Converter Agent did not generate a Python source file")
        for path in paths:
            if path.suffix == ".py":
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    else:
        paths = generate_python_code(spec_path, root / "output" / "python")
    return {"generated_code": [str(path.relative_to(root)) if path.is_absolute() else str(path) for path in paths],
            "retry_count": state.get("retry_count", 0) + 1, "current_stage": "converted",
            "agent_invocations": _invocation_update(state, "python_converter") if _used_langchain(state) else {}}


def reviewer_node(state: ModernizationState, agents=None) -> dict:
    """Review generated code with deterministic checks."""
    root = _root(state)
    spec_path = _specification_path(state, root)
    spec = load_specification(spec_path)
    deterministic_report = review_generated_code(spec, root / "output" / "python")
    findings = list(deterministic_report.findings)
    llm_report = None
    if _used_langchain(state):
        from agents.langchain_agents import ReviewerInput
        llm_report = agents["code_reviewer"].invoke(
            ReviewerInput(specification_path=str(spec_path), generated_dir=str(root / "output" / "python"),
                          analysis_paths=[str(path) for path in (root / "output" / "analysis").glob("*.json")]))
        findings.extend(llm_report.findings)
    # A rejection from either reviewer is actionable. Deterministic checks are
    # still authoritative for syntax, required functions, and traceability.
    status = "REJECTED" if deterministic_report.status == "REJECTED" or (llm_report and llm_report.status == "REJECTED") else "APPROVED"
    report = deterministic_report.model_copy(update={
        "status": status,
        "findings": findings,
        "summary": f"Deterministic review: {deterministic_report.summary}" +
                   (f" LangChain review: {llm_report.summary}" if llm_report else ""),
    })
    save_review_report(report, root / "output" / "reports" / "code_review_report.json")
    report_data = report.model_dump(mode="json")
    return {"review_results": report_data, "review_report": report_data, "current_stage": "reviewed",
            "review_feedback": report.summary + " Findings: " + "; ".join(f.message for f in findings),
            "agent_invocations": _invocation_update(state, "code_reviewer") if _used_langchain(state) else {}}


def testing_node(state: ModernizationState, agents=None) -> dict:
    """Run pytest tests for validation."""
    root = _root(state)
    spec_path = _specification_path(state, root)
    spec = load_specification(spec_path)
    if _used_langchain(state):
        from agents.langchain_agents import TestingInput
        # The LLM proposes/inspects test coverage; deterministic pytest remains
        # the only source of pass/fail status.
        agents["testing_validation"].invoke(
            TestingInput(project_root=str(root), specification_path=str(spec_path)))
    results = run_python_tests(root, spec)
    save_test_results(results, root / "output" / "reports" / "test_results.json")
    save_validation_report(results, root / "output" / "reports" / "validation_report.md")
    test_data = results.model_dump(mode="json")
    return {"test_results": test_data, "test_report": test_data, "validation_status": results.status,
            "current_stage": "tested",
            "agent_invocations": _invocation_update(state, "testing_validation") if _used_langchain(state) else {}}


def final_node(state: ModernizationState) -> dict:
    """Set the final status only when review and tests both pass."""
    review_status = state.get("review_results", {}).get("status", "UNKNOWN")
    test_status = state.get("test_results", {}).get("status", "UNKNOWN")
    status = "COMPLETED" if review_status == "APPROVED" and test_status == "PASSED" else "FAILED"
    return {"validation_status": status, "final_status": status, "current_stage": "completed"}


def _after_review(state: ModernizationState) -> Literal["testing", "revise", "final"]:
    status = state.get("review_results", {}).get("status")
    if status == "APPROVED":
        logger.info("review_route status=%s route=testing", status)
        return "testing"
    if state.get("retry_count", 0) < state.get("max_retries", 2):
        logger.warning("review_route status=%s route=converter attempt=%s", status, state.get("retry_count", 0))
        return "revise"
    logger.error("review_route status=%s route=final maximum_attempts_reached=true", status)
    return "final"


def _after_testing(state: ModernizationState) -> Literal["revise", "final"]:
    if state.get("test_results", {}).get("status") == "PASSED":
        logger.info("testing_route status=PASSED route=final")
        return "final"
    if state.get("retry_count", 0) < state.get("max_retries", 2):
        logger.warning("testing_route status=FAILED route=converter attempt=%s", state.get("retry_count", 0))
        return "revise"
    logger.error("testing_route status=FAILED route=final maximum_attempts_reached=true")
    return "final"


def build_graph(checkpointer=None, agent_mode: str = "offline", agents=None):
    """Build the workflow graph in a visible, step-by-step form."""
    if agent_mode not in {"offline", "langchain"}:
        raise ValueError("agent_mode must be 'offline' or 'langchain'")
    if agent_mode == "langchain" and agents is None:
        agents = create_all_agents()
    graph = StateGraph(ModernizationState)
    graph.add_node("analyzer", lambda state: analyzer_node(state, agents))
    graph.add_node("specification", lambda state: specification_node(state, agents))
    graph.add_node("converter", lambda state: converter_node(state, agents))
    graph.add_node("reviewer", lambda state: reviewer_node(state, agents))
    graph.add_node("testing", lambda state: testing_node(state, agents))
    graph.add_node("final", final_node)
    # Normal pipeline order.
    graph.set_entry_point("analyzer")
    graph.add_edge("analyzer", "specification")
    graph.add_edge("specification", "converter")
    graph.add_edge("converter", "reviewer")
    # A failed review goes back to conversion until the retry limit is reached.
    graph.add_conditional_edges("reviewer", _after_review, {"testing": "testing", "revise": "converter", "final": "final"})
    # Failed tests use the same repair path; a failed final result is never marked successful.
    graph.add_conditional_edges("testing", _after_testing, {"revise": "converter", "final": "final"})
    graph.add_edge("final", END)
    return graph.compile(checkpointer=checkpointer or MemorySaver())


def run_workflow(input_path: str | Path, project_root: str | Path = ".", thread_id: str = "customer-account-default",
                 max_retries: int = 2, agent_mode: str = "offline", agents=None) -> ModernizationState:
    root = Path(project_root).resolve()
    initial: ModernizationState = {
        "project_root": str(root), "input_file": str(input_path), "input_path": str(input_path),
        "source_file": str(input_path), "thread_id": thread_id, "agent_mode": agent_mode,
        "copybook_files": [str(root / "input" / "CPCI01.cobol.txt")]
        if (root / "input" / "CPCI01.cobol.txt").is_file() else [],
        "retry_count": 0, "max_retries": max_retries, "current_stage": "started",
    }
    return build_graph(agent_mode=agent_mode, agents=agents).invoke(
        initial, config={"configurable": {"thread_id": thread_id}})
