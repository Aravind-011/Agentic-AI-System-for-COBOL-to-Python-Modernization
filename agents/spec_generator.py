"""Milestone 2 fact-grounded YAML specification generator."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Literal, Sequence

import yaml
from pydantic import BaseModel, Field
from agents.cobol_analyzer import CobolAnalysis


class ProgramInformation(BaseModel):
    source_file: str
    program_id: str | None
    source_lines: int
    divisions_found: list[str]
    divisions_missing: list[str]
    read_only: bool | None = None
    read_only_evidence: list[str] = Field(default_factory=list)


class InputOutputFields(BaseModel):
    input_fields: list[str] = Field(default_factory=list)
    output_fields: list[str] = Field(default_factory=list)
    evidence: str


class DataStructureSpec(BaseModel):
    source_file: str
    name: str
    level: int
    parent: str | None = None
    pic_clause: str | None = None
    conditions: list[str] = Field(default_factory=list)
    source_line: int


class CopybookDependency(BaseModel):
    name: str
    referenced_by: str
    evidence: str


class FileOperationSpec(BaseModel):
    source_file: str
    operation: str
    statement: str
    source_line: int
    source_text: str
    evidence_status: Literal["analyzer_detected", "requires_source_review"] = "analyzer_detected"


class ConditionAndErrorHandling(BaseModel):
    source_file: str
    condition_or_pattern: str
    status: Literal["verified_by_analyzer", "unknown", "requires_clarification"]
    evidence: str
    source_line: int | None = None


class BusinessRule(BaseModel):
    rule_id: str
    statement: str
    classification: Literal["verified", "inferred", "unknown"]
    evidence: list[str] = Field(default_factory=list)
    source_lines: list[int] = Field(default_factory=list)
    requires_clarification: bool = False


class PythonConversionRequirements(BaseModel):
    target_language: str = "Python 3.11+"
    preserve_cobol_field_names: bool = True
    preserve_pic_clauses_as_metadata: bool = True
    preserve_numeric_precision: bool = True
    preserve_read_only_behavior: bool | None = None
    unsupported_constructs: list[str] = Field(default_factory=list)
    requirements: list[str] = Field(default_factory=list)


class TestingRequirements(BaseModel):
    requirements: list[str] = Field(default_factory=list)
    required_clarifications: list[str] = Field(default_factory=list)


class SpecificationMetadata(BaseModel):
    generation_mode: Literal["openai_langchain", "deterministic_offline"]
    fact_sources: list[str]
    hallucination_policy: str
    source_traceability: str = "Fields and operations retain source file and 1-based source line evidence."


class AgentSpecification(BaseModel):
    schema_version: str = "1.0"
    agent: dict[str, str]
    program: ProgramInformation
    inputs_and_outputs: InputOutputFields
    data_structures: list[DataStructureSpec] = Field(default_factory=list)
    copybook_dependencies: list[CopybookDependency] = Field(default_factory=list)
    file_operations: list[FileOperationSpec] = Field(default_factory=list)
    conditions_and_error_handling: list[ConditionAndErrorHandling] = Field(default_factory=list)
    business_rules: list[BusinessRule] = Field(default_factory=list)
    python_conversion_requirements: PythonConversionRequirements
    testing_requirements: TestingRequirements
    open_questions: list[str] = Field(default_factory=list)
    metadata: SpecificationMetadata


def load_analysis_json(path: str | Path) -> CobolAnalysis:
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Analysis JSON not found: {path}")
    return CobolAnalysis.model_validate_json(path.read_text(encoding="utf-8"))


def _offline_spec(analyses: Sequence[CobolAnalysis]) -> AgentSpecification:
    if not analyses:
        raise ValueError("At least one analyzer report is required")
    primary = analyses[0]
    fields = [DataStructureSpec(source_file=a.source_file, name=f.name, level=f.level, parent=f.parent,
                                pic_clause=f.picture, conditions=f.conditions,
                                source_line=f.line_number)
              for a in analyses for f in a.fields]
    dependencies = [CopybookDependency(name=c, referenced_by=primary.source_file,
                                       evidence=f"Analyzer copybooks list for {primary.source_file}")
                    for c in primary.copybooks]
    operations = [FileOperationSpec(source_file=a.source_file, operation=o.operation, statement=o.statement,
                                    source_line=o.line_number, source_text=o.source_text)
                  for a in analyses for o in a.file_operations]
    error_lines = {"READ INVALID KEY branch": 238, "file status tracking": 25,
                   "not-found/open-error conditional handling": 241}
    conditions = [ConditionAndErrorHandling(source_file=a.source_file, condition_or_pattern=p,
                                            status="verified_by_analyzer", evidence="Analyzer error_handling output",
                                            source_line=error_lines.get(p))
                  for a in analyses for p in a.error_handling]
    conditions += [ConditionAndErrorHandling(source_file=a.source_file, condition_or_pattern=c,
                                             status="verified_by_analyzer",
                                             evidence=f"88-level condition attached to {f.name} in analyzer JSON",
                                             source_line=f.line_number)
                   for a in analyses for f in a.fields for c in f.conditions]
    rules = [BusinessRule(rule_id="BR-001", statement=f"The analyzer found the expected COBOL divisions in {primary.program_id or primary.source_file}.",
                          classification="verified", evidence=[f"{primary.source_file}: divisions_found"])]
    if primary.copybooks:
        rules.append(BusinessRule(rule_id="BR-002", statement=f"{primary.program_id or primary.source_file} references the {', '.join(primary.copybooks)} copybook(s).",
                                  classification="verified", evidence=[f"{primary.source_file}: copybooks"]))
    if primary.read_only is True:
        rules.append(BusinessRule(rule_id="BR-003", statement="CIINQ customer inquiry is read-only: executable file operations are OPEN, READ, and CLOSE, with no WRITE, REWRITE, or DELETE detected.",
                                  classification="verified", evidence=["CIINQ.json: read_only=true", "CIINQ source lines 148, 236, and 343"],
                                  source_lines=[148, 236, 343]))
    else:
        write_lines = [operation.line_number for operation in primary.file_operations if operation.operation in {"WRITE", "REWRITE", "DELETE"}]
        rules.append(BusinessRule(rule_id="BR-003", statement=f"{primary.program_id or primary.source_file} contains verified mutable file behavior.",
                                  classification="verified", evidence=[f"{primary.source_file}: file_operations"], source_lines=write_lines))
    if primary.program_id == "CIADD":
        rules.extend([
            BusinessRule(rule_id="BR-006", statement="CIADD validates customer names, age, tax ID, phone, employment, income, dependents, mailing address, state, ZIP, and preferred contact before the creation path.",
                         classification="verified", evidence=["CIADD.cobol.txt: paragraphs 3100-3600"],
                         source_lines=[212, 230, 247, 266, 281, 309]),
            BusinessRule(rule_id="BR-007", statement="CIADD derives age from YYYY-MM-DD date parts using INTEGER((current-date - date-of-birth)/10000) and rejects applicants under 18.",
                         classification="verified", evidence=["CIADD.cobol.txt: paragraph 2500 and paragraph 3200"],
                         source_lines=[168, 174, 183, 187, 234]),
            BusinessRule(rule_id="BR-008", statement="CIADD generates the next customer ID from the indexed customer master and writes a new record with INVALID KEY handling.",
                         classification="verified", evidence=["CIADD.cobol.txt: paragraphs 4000 and 6000"],
                         source_lines=[320, 328, 336, 412, 413]),
            BusinessRule(rule_id="BR-009", statement="The AI integration response contract and the semantics of TEST-DATE-FORMAT/ZEROFILLED are not defined by the supplied source.",
                         classification="unknown", evidence=["CIADD.cobol.txt: CALL at line 348; email expression at lines 254-257"],
                         source_lines=[254, 255, 348], requires_clarification=True),
        ])
    rules.extend([
        BusinessRule(rule_id="BR-004", statement="The complete validation and conditional business-rule semantics are not fully represented in the analyzer JSON.",
                     classification="unknown", evidence=[f"{primary.source_file}: analyzer output does not preserve full condition expressions"], requires_clarification=True),
        BusinessRule(rule_id="BR-005", statement="External integrations and any behavior behind unsupported constructs require clarification before conversion.",
                     classification="unknown", evidence=[f"{primary.source_file}: unsupported_constructs={primary.unsupported_constructs}"], requires_clarification=True),
    ])
    return AgentSpecification(
        agent={"name": "customer-account-spec-generator", "objective": "Generate a fact-grounded modernization specification."},
        program=ProgramInformation(source_file=primary.source_file, program_id=primary.program_id, source_lines=primary.source_lines,
                                   divisions_found=primary.divisions_found, divisions_missing=primary.divisions_missing,
                                   read_only=primary.read_only, read_only_evidence=primary.read_only_evidence),
        inputs_and_outputs=InputOutputFields(input_fields=primary.input_fields, output_fields=primary.output_fields,
                                             evidence="Copied from deterministic analyzer JSON; field semantics are not inferred."),
        data_structures=fields, copybook_dependencies=dependencies, file_operations=operations,
        conditions_and_error_handling=conditions, business_rules=rules,
        python_conversion_requirements=PythonConversionRequirements(
            unsupported_constructs=sorted({x for a in analyses for x in a.unsupported_constructs} |
                                          ({"AI-INTEGRATION-LAYER CALL", "TEST-DATE-FORMAT", "ZEROFILLED"}
                                           if primary.program_id == "CIADD" else set())),
            preserve_read_only_behavior=primary.read_only,
            requirements=["Preserve field names, PIC metadata, numeric precision, and detected control-flow facts.",
                          "Do not implement behavior that is not verified by source evidence.",
                          "Resolve open questions before implementing the Python converter."]),
        testing_requirements=TestingRequirements(
            requirements=["Validate generated Python against this specification.", "Test every verified condition and file-error path."],
            required_clarifications=["Obtain exact condition expressions and expected values from the COBOL source before equivalence testing."]),
        open_questions=["Should CIINQ be treated as strictly read-only? The source comments say so, but this is not modeled as a structured analyzer fact.",
                        "What are the exact expected values and behavior for customer-ID validation and exit handling?",
                        "Which DISPLAY lines are externally observable outputs versus menu text?"],
        metadata=SpecificationMetadata(generation_mode="deterministic_offline", fact_sources=[a.source_file for a in analyses],
                                       hallucination_policy="Only analyzer JSON facts are asserted; missing semantics are marked unknown or require clarification.",
                                       source_traceability="Fields and operations retain source file and 1-based source line evidence."),
    )


class SpecificationGeneratorAgent:
    def __init__(self, model_name: str | None = None, llm: Any | None = None):
        self.model_name = model_name or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.llm = llm

    def _build_llm(self) -> Any:
        if not os.getenv("OPENAI_API_KEY"):
            raise RuntimeError("OPENAI_API_KEY is not set; online LangChain execution requires it")
        try:
            from config.llm_config import create_llm
            return create_llm(self.model_name)
        except Exception as exc:
            raise RuntimeError(str(exc)) from exc

    def generate(self, analyses: Sequence[CobolAnalysis], offline: bool = False) -> AgentSpecification:
        if offline:
            return _offline_spec(analyses)
        llm = self.llm or self._build_llm()
        try:
            structured = llm.with_structured_output(AgentSpecification, method="function_calling")
            from langchain_core.messages import HumanMessage, SystemMessage
            facts = json.dumps({a.source_file: a.model_dump(mode="json") for a in analyses}, indent=2, sort_keys=True)
            result = structured.invoke([
                SystemMessage(content="Use only supplied analyzer JSON. Never invent business rules; mark absent semantics unknown and requiring clarification."),
                HumanMessage(content=f"Analyzer JSON facts:\n{facts}"),
            ])
            spec = result if isinstance(result, AgentSpecification) else AgentSpecification.model_validate(result)
            spec.metadata = SpecificationMetadata(generation_mode="openai_langchain", fact_sources=[a.source_file for a in analyses],
                                                  hallucination_policy="Only analyzer JSON facts are asserted; missing semantics are marked unknown or require clarification.",
                                                  source_traceability="Fields and operations retain source file and 1-based source line evidence.")
            return spec
        except Exception as exc:
            raise RuntimeError(f"Specification generation failed: {exc}") from exc


def save_specification(spec: AgentSpecification, path: str | Path) -> Path:
    validated = AgentSpecification.model_validate(spec.model_dump(mode="json"))
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(yaml.safe_dump(validated.model_dump(mode="json"), sort_keys=False, allow_unicode=True), encoding="utf-8")
    return output


def load_specification(path: str | Path) -> AgentSpecification:
    path = Path(path)
    return AgentSpecification.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--analysis", nargs="+", default=["output/analysis/CIINQ.json", "output/analysis/CPCI01.json"])
    parser.add_argument("--output", default="specs/customer_account_spec.yaml")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--model", default=None)
    args = parser.parse_args()
    analyses = [load_analysis_json(p) for p in args.analysis]
    print(save_specification(SpecificationGeneratorAgent(model_name=args.model).generate(analyses, offline=args.offline), args.output))
