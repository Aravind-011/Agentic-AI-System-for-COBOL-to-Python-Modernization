"""Real LangChain agent factories for the modernization pipeline.

The existing deterministic modules remain the source of truth.  This module
adds the LLM agent boundary around them: each factory calls LangChain's
``create_agent`` and exposes only typed input/output contracts and narrowly
scoped deterministic tools.
"""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any, Callable

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain_core.tools import tool

from agents.code_reviewer import CodeReviewReport, review_generated_code
from agents.cobol_analyzer import CobolAnalysis, analysis_json, analyze_file
from agents.python_converter import generate_python_code
from agents.spec_generator import AgentSpecification, load_specification
from agents.testing_agent import TestResults, run_python_tests
from config.llm_config import create_llm
from prompts.code_reviewer_prompt import SYSTEM_PROMPT as REVIEWER_PROMPT
from prompts.python_converter_prompt import SYSTEM_PROMPT as CONVERTER_PROMPT
from prompts.spec_generator_prompt import SYSTEM_PROMPT as SPECIFICATION_PROMPT
from prompts.test_generator_prompt import SYSTEM_PROMPT as TESTING_PROMPT

logger = logging.getLogger(__name__)


class AgentInvocationError(RuntimeError):
    """Raised when an agent cannot be created, invoked, or validated."""


class AnalyzerInput(BaseModel):
    source_path: str


class SpecificationInput(BaseModel):
    analysis_paths: list[str] = Field(min_length=1)


class ConverterInput(BaseModel):
    specification_path: str
    output_dir: str = "output/python"
    review_feedback: str = ""


class ReviewerInput(BaseModel):
    specification_path: str
    generated_dir: str = "output/python"
    analysis_paths: list[str] = Field(default_factory=list)


class TestingInput(BaseModel):
    project_root: str = "."
    specification_path: str


class ConverterAgentOutput(BaseModel):
    generated_files: list[str]
    files: list["GeneratedFile"] = Field(default_factory=list)
    verified_behavior: list[str] = Field(default_factory=list)
    unresolved_requirements: list[str] = Field(default_factory=list)


class GeneratedFile(BaseModel):
    path: str
    content: str


class TestingAgentOutput(BaseModel):
    test_cases: list[dict[str, Any]] = Field(default_factory=list)
    unresolved_requirements: list[str] = Field(default_factory=list)


@tool
def analyze_cobol_source(source_path: str) -> str:
    # The LLM calls this tool instead of guessing COBOL structure.
    """Parse one COBOL source file deterministically and return validated JSON facts."""
    return analysis_json(analyze_file(source_path))


@tool
def load_analyzer_results(analysis_paths: list[str]) -> str:
    # Specifications are based on saved analyzer JSON files.
    """Load deterministic analyzer JSON files without adding inferred facts."""
    reports = {}
    for path in analysis_paths:
        report_path = Path(path)
        if not report_path.is_file():
            raise FileNotFoundError(f"Analyzer JSON not found: {report_path}")
        reports[report_path.name] = json.loads(report_path.read_text(encoding="utf-8"))
    return json.dumps(reports, indent=2, sort_keys=True)


@tool
def generate_verified_python(specification_path: str, output_dir: str = "output/python") -> str:
    """Generate Python only from a validated specification."""
    paths = generate_python_code(specification_path, output_dir)
    return json.dumps({"generated_files": [str(path) for path in paths]})


@tool
def load_validated_specification(specification_path: str) -> str:
    # The converter receives validated data, not an arbitrary YAML document.
    """Load and validate the YAML specification for the online converter."""
    return load_specification(specification_path).model_dump_json(indent=2)


@tool
def review_generated_python(specification_path: str, generated_dir: str = "output/python") -> str:
    """Run deterministic syntax and specification-conformance checks."""
    report = review_generated_code(load_specification(specification_path), generated_dir)
    return report.model_dump_json()


@tool
def load_review_context(specification_path: str, generated_dir: str = "output/python",
                        analysis_paths: list[str] | None = None) -> str:
    """Load specification essentials and generated source for LLM review."""
    spec = load_specification(specification_path)
    condensed_spec = {
        "program_id": spec.program.program_id,
        "read_only": spec.program.read_only,
        "file_operations": [f.model_dump(mode="json") for f in spec.file_operations],
        "business_rules": [r.model_dump(mode="json") for r in spec.business_rules],
        "conversion_requirements": spec.python_conversion_requirements.model_dump(mode="json"),
    }
    main_file = next((path for path in Path(generated_dir).glob("*.py")
                      if path.stem.lower() == f"{spec.program.program_id}_converted".lower()), None)
    generated_content = main_file.read_text(encoding="utf-8") if main_file else ""
    context: dict[str, Any] = {
        "specification": condensed_spec,
        "generated_file": generated_content[:2000],  # Reduced to 2K chars to save tokens
    }
    
    return json.dumps(context, default=str)  # Compact JSON (no indent, no sort)


@tool
def load_testing_context(specification_path: str, generated_dir: str = "output/python") -> str:
    """Load validated requirements and generated source for LLM test planning."""
    spec = load_specification(specification_path)
    
    condensed_spec = {
        "program_id": spec.program.program_id,
        "read_only": spec.program.read_only,
        "operations": [f.model_dump(mode="json") for f in spec.file_operations],
        "testing_requirements": spec.testing_requirements.model_dump(mode="json"),
    }
    main_file = next((path for path in Path(generated_dir).glob("*.py")
                      if path.stem.lower() == f"{spec.program.program_id}_converted".lower()), None)
    generated_content = main_file.read_text(encoding="utf-8")[:2000] if main_file else ""
    return json.dumps({
        "specification": condensed_spec,
        "generated_file_snippet": generated_content,
    }, default=str)  # Compact JSON


@tool
def execute_python_validation(project_root: str, specification_path: str) -> str:
    """Execute the deterministic pytest validation runner."""
    results = run_python_tests(project_root, load_specification(specification_path))
    return results.model_dump_json()


SYSTEM_PROMPTS = {
    "cobol_analyzer": "You are the COBOL Analyzer Agent. Call analyze_cobol_source first. Return only facts present in its deterministic result, preserving source lines. Never infer business rules from names or comments alone.",
    "specification_generator": SPECIFICATION_PROMPT,
    "python_converter": CONVERTER_PROMPT,
    "code_reviewer": REVIEWER_PROMPT,
    "testing_validation": TESTING_PROMPT,
}


class AgentWrapper:
    """A small wrapper that invokes an agent and validates its response."""

    def __init__(self, name: str, agent: Any, output_schema: type[BaseModel], tools: list[Any]):
        self.name = name
        self.agent = agent
        self.output_schema = output_schema
        self.tools = tools
        self.system_prompt = SYSTEM_PROMPTS[name]

    def invoke(self, payload: BaseModel | dict[str, Any]) -> Any:
        """Send one request to the agent and validate the structured response."""
        try:
            if isinstance(payload, BaseModel):
                request_text = payload.model_dump_json()
            else:
                request_text = json.dumps(payload)
            messages = [{"role": "user", "content": request_text}]
            logger.info("agent_start name=%s", self.name)
            result = self.agent.invoke({"messages": messages})
            structured = result.get("structured_response") if isinstance(result, dict) else result
            if structured is None:
                raise ValueError("LangChain agent returned no structured_response")
            if isinstance(structured, self.output_schema):
                validated = structured
            else:
                validated = self.output_schema.model_validate(structured)
            logger.info("agent_complete name=%s", self.name)
            return validated
        except Exception as exc:
            logger.exception("agent_failure name=%s", self.name)
            raise AgentInvocationError(f"{self.name} invocation failed: {exc}") from exc


def _openai_model(model_name: str | None = None) -> Any:
    """Create the OpenAI model and turn setup errors into a clear message."""
    try:
        return create_llm(model_name)
    except Exception as exc:
        raise AgentInvocationError(f"Unable to construct OpenAI model: {exc}") from exc


def create_cobol_analyzer_agent(model: Any | None = None, create_agent_fn: Callable[..., Any] | None = None,
                                model_name: str | None = None) -> AgentWrapper:
    """Create Agent 1: the COBOL Analyzer Agent."""
    llm = model or _openai_model(model_name)
    factory = create_agent_fn or create_agent
    try:
        agent = factory(
            model=llm,
            tools=[analyze_cobol_source],
            system_prompt=SYSTEM_PROMPTS["cobol_analyzer"],
            response_format=CobolAnalysis,
        )
    except Exception as exc:
        raise AgentInvocationError(f"Unable to create cobol_analyzer: {exc}") from exc
    return AgentWrapper("cobol_analyzer", agent, CobolAnalysis, [analyze_cobol_source])


def create_specification_generator_agent(model: Any | None = None, create_agent_fn: Callable[..., Any] | None = None,
                                         model_name: str | None = None) -> AgentWrapper:
    """Create Agent 2: the Specification Generator Agent."""
    llm = model or _openai_model(model_name)
    factory = create_agent_fn or create_agent
    try:
        agent = factory(
            model=llm,
            tools=[load_analyzer_results],
            system_prompt=SYSTEM_PROMPTS["specification_generator"],
            response_format=AgentSpecification,
        )
    except Exception as exc:
        raise AgentInvocationError(f"Unable to create specification_generator: {exc}") from exc
    return AgentWrapper("specification_generator", agent, AgentSpecification, [load_analyzer_results])


def create_python_converter_agent(model: Any | None = None, create_agent_fn: Callable[..., Any] | None = None,
                                  model_name: str | None = None) -> AgentWrapper:
    """Create Agent 3: the Python Converter Agent."""
    llm = model or _openai_model(model_name)
    factory = create_agent_fn or create_agent
    try:
        agent = factory(
            model=llm,
            tools=[load_validated_specification],
            system_prompt=SYSTEM_PROMPTS["python_converter"],
            response_format=ConverterAgentOutput,
        )
    except Exception as exc:
        raise AgentInvocationError(f"Unable to create python_converter: {exc}") from exc
    return AgentWrapper("python_converter", agent, ConverterAgentOutput, [load_validated_specification])


def create_code_reviewer_agent(model: Any | None = None, create_agent_fn: Callable[..., Any] | None = None,
                               model_name: str | None = None) -> AgentWrapper:
    """Create Agent 4: the Code Reviewer Agent."""
    llm = model or _openai_model(model_name)
    factory = create_agent_fn or create_agent
    try:
        agent = factory(
            model=llm,
            tools=[load_review_context],
            system_prompt=SYSTEM_PROMPTS["code_reviewer"],
            response_format=CodeReviewReport,
        )
    except Exception as exc:
        raise AgentInvocationError(f"Unable to create code_reviewer: {exc}") from exc
    return AgentWrapper("code_reviewer", agent, CodeReviewReport, [load_review_context])


def create_testing_validation_agent(model: Any | None = None, create_agent_fn: Callable[..., Any] | None = None,
                                    model_name: str | None = None) -> AgentWrapper:
    """Create Agent 5: the Testing and Validation Agent."""
    llm = model or _openai_model(model_name)
    factory = create_agent_fn or create_agent
    try:
        agent = factory(
            model=llm,
            tools=[load_testing_context],
            system_prompt=SYSTEM_PROMPTS["testing_validation"],
            response_format=TestingAgentOutput,
        )
    except Exception as exc:
        raise AgentInvocationError(f"Unable to create testing_validation: {exc}") from exc
    return AgentWrapper("testing_validation", agent, TestingAgentOutput, [load_testing_context])


def create_all_agents(model_factory: Callable[[str], Any] | None = None,
                      create_agent_fn: Callable[..., Any] | None = None,
                      model_name: str | None = None) -> dict[str, AgentWrapper]:
    """Create all five agents. The optional factory makes tests easy to mock."""
    def options(name: str) -> dict[str, Any]:
        return {
            "model": model_factory(name) if model_factory else None,
            "create_agent_fn": create_agent_fn,
            "model_name": model_name,
        }

    return {
        "cobol_analyzer": create_cobol_analyzer_agent(**options("cobol_analyzer")),
        "specification_generator": create_specification_generator_agent(**options("specification_generator")),
        "python_converter": create_python_converter_agent(**options("python_converter")),
        "code_reviewer": create_code_reviewer_agent(**options("code_reviewer")),
        "testing_validation": create_testing_validation_agent(**options("testing_validation")),
    }
