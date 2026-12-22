"""Agent 4: review generated Python against the validated specification."""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from agents.spec_generator import AgentSpecification, load_specification


class ReviewFinding(BaseModel):
    severity: Literal["Critical", "High", "Medium", "Low"]
    category: str
    message: str
    evidence: list[str] = Field(default_factory=list)
    source_lines: list[int] = Field(default_factory=list)
    actionable_feedback: str


class CodeReviewReport(BaseModel):
    status: Literal["APPROVED", "REJECTED"]
    specification: str
    reviewed_files: list[str]
    findings: list[ReviewFinding] = Field(default_factory=list)
    summary: str


class CodeReviewerAgent:
    """Reviewer facade combining LLM findings with deterministic syntax checks."""

    def review(self, spec_path: str | Path, generated_dir: str | Path = "output/python",
               analysis_paths: list[str] | None = None, online: bool = False) -> CodeReviewReport:
        spec = load_specification(spec_path)
        deterministic = review_generated_code(spec, generated_dir)
        if not online:
            return deterministic
        from agents.langchain_agents import ReviewerInput, create_code_reviewer_agent

        llm_report = create_code_reviewer_agent().invoke(
            ReviewerInput(specification_path=str(spec_path), generated_dir=str(generated_dir),
                          analysis_paths=analysis_paths or []))
        findings = [*llm_report.findings, *deterministic.findings]
        # Deterministic checks remain authoritative for required converted behavior.
        status = "REJECTED" if llm_report.status == "REJECTED" or deterministic.status == "REJECTED" else "APPROVED"
        return llm_report.model_copy(update={
            "status": status,
            "findings": findings,
            "reviewed_files": sorted(set(llm_report.reviewed_files) | set(deterministic.reviewed_files)),
            "summary": f"LLM review: {llm_report.summary} Deterministic review: {deterministic.summary}",
        })


def _read_generated_files(directory: Path) -> dict[str, str]:
    return {path.name: path.read_text(encoding="utf-8") for path in directory.glob("*.py")}


def _finding(severity: str, category: str, message: str, evidence: list[str], feedback: str,
             lines: list[int] | None = None) -> ReviewFinding:
    return ReviewFinding(severity=severity, category=category, message=message, evidence=evidence,
                         source_lines=lines or [], actionable_feedback=feedback)


def review_generated_code(spec: AgentSpecification, generated_dir: str | Path) -> CodeReviewReport:
    """Check syntax, traceability, and the expected conversion level."""
    directory = Path(generated_dir)
    files = _read_generated_files(directory)
    findings: list[ReviewFinding] = []
    expected_name = f"{spec.program.program_id}_converted.py"
    if expected_name not in files:
        findings.append(_finding("Critical", "completeness", f"Missing generated file: {expected_name}", [],
                                 "Generate one converted Python source file."))
    for name, content in files.items():
        try:
            ast.parse(content, filename=name)
        except SyntaxError as exc:
            findings.append(_finding("Critical", "syntax", f"Generated file does not parse: {name}: {exc}", [],
                                     "Fix the converter output syntax."))
    source = files.get(expected_name, "")
    required = [("PROGRAM_NAME", "program name"), ("COBOL_FIELDS", "COBOL field metadata"),
                ("COBOL_SOURCE_FILE", "source file traceability")]
    if spec.program.program_id == "CIADD":
        required.extend([
            ("def validate_customer", "verified validation behavior"),
            ("def generate_customer_id", "customer-ID generation behavior"),
            ("def create_customer", "customer creation behavior"),
            ("DuplicateCustomerIdError", "WRITE INVALID KEY handling"),
            ("UnsupportedCobolRuleError", "explicit unsupported-rule handling"),
        ])
    elif spec.program.program_id == "CIINQ":
        required.extend([
            ("def inquire_customer", "keyed inquiry behavior"),
            ("def process_ai_insights", "EVALUATE AI insight behavior"),
            ("def select_menu", "menu EVALUATE behavior"),
            ("CustomerNotFoundError", "READ INVALID KEY handling"),
            ("UnsupportedCobolRuleError", "explicit unresolved-rule handling"),
        ])
    else:
        required.append(("NotImplementedError", "unresolved behavior placeholder"))
    for token, label in required:
        if token not in source:
            findings.append(_finding("High", "traceability", f"Generated output lacks {label}", [],
                                     f"Include {label} in the generated Python file."))
    if spec.program.program_id in {"CIINQ", "CIADD"} and "NotImplementedError" in source:
        findings.append(_finding("High", "implementation", "Generated program still contains NotImplementedError",
                                 [f"{spec.program.source_file}: verified conversion requested"],
                                 "Implement the verified behavior or mark the rule unresolved explicitly."))
    critical = any(f.severity == "Critical" for f in findings)
    high = any(f.severity == "High" for f in findings)
    status = "REJECTED" if critical or high else "APPROVED"
    summary = ("Rejected: generated output has critical or high-severity findings." if status == "REJECTED" else
               "Approved: generated Python contains the required source-grounded behavior and traceability.")
    return CodeReviewReport(status=status, specification="customer_account_spec.yaml", reviewed_files=sorted(files),
                            findings=findings, summary=summary)


def save_review_report(report: CodeReviewReport, path: str | Path = "output/reports/code_review_report.json") -> Path:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report.model_dump(mode="json"), indent=2) + "\n", encoding="utf-8")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec", default="specs/customer_account_spec.yaml")
    parser.add_argument("--generated", default="output/python")
    parser.add_argument("--output", default="output/reports/code_review_report.json")
    parser.add_argument("--online", action="store_true", help="Use the OpenAI LangChain reviewer agent")
    args = parser.parse_args()
    report = CodeReviewerAgent().review(args.spec, args.generated, online=args.online)
    print(save_review_report(report, args.output))
    print(report.status)
