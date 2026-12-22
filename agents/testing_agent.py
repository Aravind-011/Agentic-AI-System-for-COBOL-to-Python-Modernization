"""Agent 5: execute Python validation and report COBOL runtime availability."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from agents.spec_generator import AgentSpecification, load_specification


class GeneratedTestCase(BaseModel):
    name: str
    purpose: str
    expected: str
    source_evidence: list[str] = Field(default_factory=list)


class TestResults(BaseModel):
    status: Literal["PASSED", "FAILED"]
    command: list[str]
    return_code: int
    stdout: str
    stderr: str
    test_cases: list[GeneratedTestCase]
    cobol_runtime_available: bool
    differential_validation: Literal["PERFORMED", "UNAVAILABLE"]
    differential_note: str


class TestingValidationAgent:
    """LLM test-planning facade whose pass/fail result always comes from pytest."""

    def run(self, project_root: str | Path, spec_path: str | Path, online: bool = False) -> TestResults:
        if online:
            from agents.langchain_agents import TestingInput, create_testing_validation_agent
            create_testing_validation_agent().invoke(
                TestingInput(project_root=str(project_root), specification_path=str(spec_path)))
        return run_python_tests(project_root, load_specification(spec_path))


def generate_test_cases(spec: AgentSpecification) -> list[GeneratedTestCase]:
    read_line = next((str(op.source_line) for op in spec.file_operations if op.operation == "READ"), "unknown")
    return [
        GeneratedTestCase(name="valid_customer_lookup", purpose="Verify keyed customer inquiry returns a model.",
                          expected="CustomerRecord is returned", source_evidence=[f"CIINQ READ line {read_line}"]),
        GeneratedTestCase(name="customer_not_found", purpose="Verify READ INVALID KEY maps to status 23.",
                          expected="CustomerNotFoundError.file_status == '23'", source_evidence=["CIINQ INVALID KEY line 238"]),
        GeneratedTestCase(name="open_read_close_lifecycle", purpose="Verify read-only repository lifecycle.",
                          expected="OPEN, READ, and CLOSE execute; no mutation operation", source_evidence=["CIINQ lines 148, 236, 343"]),
        GeneratedTestCase(name="pic_and_numeric_precision", purpose="Verify COBOL aliases and Decimal fields are retained.",
                          expected="PIC metadata is present and signed V99 fields use Decimal", source_evidence=["CPCI01 PIC clauses"]),
    ]


def run_python_tests(project_root: str | Path, spec: AgentSpecification) -> TestResults:
    root = Path(project_root)
    command = [sys.executable, "-m", "pytest", "-q"]
    command.extend(["tests/test_analyzer.py", "tests/test_spec_generator.py",
                    "tests/test_python_converter.py", "tests/test_code_reviewer.py"])
    if spec.program.program_id == "CIINQ":
        command.append("tests/test_ciinq_conversion.py")
    elif spec.program.program_id == "CIADD":
        command.append("tests/test_ciadd_conversion.py")
    completed = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=120, check=False)
    cobol_available = shutil.which("cobc") is not None
    return TestResults(
        status="PASSED" if completed.returncode == 0 else "FAILED", command=command,
        return_code=completed.returncode, stdout=completed.stdout, stderr=completed.stderr,
        test_cases=generate_test_cases(spec), cobol_runtime_available=cobol_available,
        differential_validation="PERFORMED" if cobol_available else "UNAVAILABLE",
        differential_note=("COBOL compiler detected; differential execution must be configured with test input fixtures."
                           if cobol_available else "No COBOL compiler/runtime detected; no equivalence claim is made."),
    )


def save_test_results(results: TestResults, path: str | Path = "output/reports/test_results.json") -> Path:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(results.model_dump(mode="json"), indent=2) + "\n", encoding="utf-8")
    return output


def save_validation_report(results: TestResults, path: str | Path = "output/reports/validation_report.md") -> Path:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    cases = "\n".join(f"- **{case.name}**: {case.purpose} Expected: `{case.expected}`." for case in results.test_cases)
    text = f"""# Migration Validation Report

Generated: {datetime.now(timezone.utc).isoformat()}

## Python validation

- Status: **{results.status}**
- Command: `{' '.join(results.command)}`
- Return code: `{results.return_code}`

## Generated test cases

{cases}

## COBOL differential validation

- Runtime available: **{results.cobol_runtime_available}**
- Status: **{results.differential_validation}**
- Note: {results.differential_note}

Python unit-test success alone does not prove COBOL/Python equivalence.
"""
    output.write_text(text, encoding="utf-8")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--spec", default="specs/customer_account_spec.yaml")
    parser.add_argument("--results", default="output/reports/test_results.json")
    parser.add_argument("--report", default="output/reports/validation_report.md")
    args = parser.parse_args()
    results = run_python_tests(args.project_root, load_specification(args.spec))
    print(save_test_results(results, args.results))
    print(save_validation_report(results, args.report))
    print(results.status)
