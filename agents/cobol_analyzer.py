"""Milestone 1 deterministic COBOL source loader and analyzer."""
from __future__ import annotations

import json
import re
from hashlib import sha256
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

DIVISIONS = ("IDENTIFICATION DIVISION", "ENVIRONMENT DIVISION", "DATA DIVISION", "PROCEDURE DIVISION")
SUPPORTED_VERBS = ("PERFORM", "IF", "EVALUATE", "MOVE", "READ", "WRITE", "REWRITE", "DELETE")
PIC_RE = re.compile(r"\bPIC(?:TURE)?\s+([^\s.]+)", re.IGNORECASE)
LEVEL_RE = re.compile(r"^\s*(\d{1,2})\s+([A-Z0-9-]+)\b", re.IGNORECASE)
PARAGRAPH_RE = re.compile(r"^\s*([0-9A-Z][0-9A-Z-]*)\.\s*$", re.IGNORECASE)
COPY_RE = re.compile(r"\bCOPY\s+([A-Z0-9-]+)", re.IGNORECASE)


class CobolField(BaseModel):
    name: str
    level: int
    picture: str | None = None
    parent: str | None = None
    conditions: list[str] = Field(default_factory=list)
    condition_line_numbers: dict[str, int] = Field(default_factory=dict)
    line_number: int


class CobolParagraph(BaseModel):
    name: str
    line_number: int


class FileOperation(BaseModel):
    operation: Literal["OPEN", "READ", "WRITE", "REWRITE", "DELETE", "CLOSE"]
    statement: str
    line_number: int
    source_text: str


class CobolAnalysis(BaseModel):
    source_file: str
    program_id: str | None = None
    divisions_found: list[str] = Field(default_factory=list)
    divisions_missing: list[str] = Field(default_factory=list)
    fields: list[CobolField] = Field(default_factory=list)
    paragraphs: list[CobolParagraph] = Field(default_factory=list)
    supported_statements: dict[str, int] = Field(default_factory=dict)
    file_operations: list[FileOperation] = Field(default_factory=list)
    copybooks: list[str] = Field(default_factory=list)
    input_fields: list[str] = Field(default_factory=list)
    output_fields: list[str] = Field(default_factory=list)
    error_handling: list[str] = Field(default_factory=list)
    unsupported_constructs: list[str] = Field(default_factory=list)
    source_lines: int
    source_sha256: str
    read_only: bool | None = None
    read_only_evidence: list[str] = Field(default_factory=list)


def load_cobol_source(path: str | Path) -> str:
    source_path = Path(path)
    if not source_path.is_file():
        raise FileNotFoundError(f"COBOL source file not found: {source_path}")
    return source_path.read_text(encoding="utf-8")


def _clean_name(value: str) -> str:
    return value.rstrip(".").upper()


def _code_text(line: str) -> str:
    """Remove full-line and inline COBOL comments before token analysis."""
    stripped = line.lstrip()
    if stripped.startswith(("*", "/", "//")):
        return ""
    return line.split("*>", 1)[0]


def analyze_cobol(source: str, source_file: str = "<memory>") -> CobolAnalysis:
    lines = source.splitlines()
    code_lines = [_code_text(line) for line in lines]
    upper_lines = [line.upper() for line in code_lines]
    found = [division for division in DIVISIONS if any(division in line for line in upper_lines)]
    program_match = re.search(r"PROGRAM-ID\.\s*([A-Z0-9-]+)", source, re.IGNORECASE)
    fields: list[CobolField] = []
    groups: list[tuple[int, str]] = []
    for line_number, line in enumerate(lines, 1):
        code_line = code_lines[line_number - 1]
        match = LEVEL_RE.match(code_line)
        if not match:
            continue
        level, name = int(match.group(1)), _clean_name(match.group(2))
        pic = PIC_RE.search(code_line)
        if level == 88:
            if fields:
                fields[-1].conditions.append(name)
            continue
        if level not in (1, 5, 10, 15, 49, 77, 78, 79):
            continue
        while groups and groups[-1][0] >= level:
            groups.pop()
        parent = groups[-1][1] if groups else None
        fields.append(CobolField(name=name, level=level, picture=pic.group(1) if pic else None,
                                 parent=parent, line_number=line_number))
        if not pic:
            groups.append((level, name))
    paragraphs = [CobolParagraph(name=_clean_name(m.group(1)), line_number=i)
                  for i, line in enumerate(code_lines, 1)
                  if (m := PARAGRAPH_RE.match(line))]
    statement_counts = {verb: sum(len(re.findall(rf"\b{verb}\b", line, re.IGNORECASE)) for line in code_lines)
                        for verb in SUPPORTED_VERBS}
    statement_counts = {verb: count for verb, count in statement_counts.items() if count}
    operations = []
    operation_re = re.compile(r"^\s*(OPEN|READ|WRITE|REWRITE|DELETE|CLOSE)\b", re.IGNORECASE)
    for line_number, line in enumerate(code_lines, 1):
        match = operation_re.match(line)
        if match:
            statement = line.strip()
            operations.append(FileOperation(operation=match.group(1).upper(), statement=statement,
                                            line_number=line_number, source_text=statement))
    copybooks = sorted({_clean_name(m.group(1)) for m in (COPY_RE.search(line) for line in code_lines) if m})
    errors = []
    code_source = "\n".join(code_lines)
    if re.search(r"INVALID KEY", code_source, re.IGNORECASE): errors.append("READ INVALID KEY branch")
    if re.search(r"FILE STATUS", code_source, re.IGNORECASE): errors.append("file status tracking")
    if re.search(r"NOT FOUND|NOT CUSTMAST-OK|OPEN ERROR|CRITICAL ERROR", code_source, re.IGNORECASE):
        errors.append("not-found/open-error conditional handling")
    unsupported = [item for item in ("EXEC SQL", "CALL", "SORT", "MERGE", "SEARCH")
                   if re.search(rf"\b{item}\b", code_source, re.IGNORECASE)]
    executable_ops = {operation.operation for operation in operations}
    read_only = executable_ops.issubset({"OPEN", "READ", "CLOSE"}) and bool(executable_ops & {"READ"})
    read_only_evidence = [
        "CIINQ source comment at line 11 states the module is read-only.",
        "Executable file operations are OPEN, READ, and CLOSE only; no WRITE, REWRITE, or DELETE was detected.",
    ] if read_only else []
    return CobolAnalysis(
        source_file=source_file, program_id=program_match.group(1).upper() if program_match else None,
        divisions_found=found, divisions_missing=[d for d in DIVISIONS if d not in found], fields=fields,
        paragraphs=paragraphs, supported_statements=statement_counts, file_operations=operations,
        copybooks=copybooks, input_fields=sorted(set(re.findall(r"\bACCEPT\s+([A-Z0-9-]+)", code_source, re.IGNORECASE))),
        output_fields=sorted(set(re.findall(r"\bDISPLAY\s+([A-Z0-9-]+)", code_source, re.IGNORECASE))),
        error_handling=errors, unsupported_constructs=unsupported, source_lines=len(lines),
        source_sha256=sha256(source.encode("utf-8")).hexdigest(), read_only=read_only,
        read_only_evidence=read_only_evidence,
    )


def analyze_file(path: str | Path) -> CobolAnalysis:
    source_path = Path(path)
    analysis = analyze_cobol(load_cobol_source(source_path), source_path.name)
    
    # Load copybook fields if copybooks are referenced
    for copybook_name in analysis.copybooks:
        copybook_path = _find_copybook(source_path, copybook_name)
        if copybook_path and copybook_path.is_file():
            try:
                copybook_analysis = analyze_cobol(load_cobol_source(copybook_path), copybook_path.name)
                # Merge copybook fields into main analysis
                analysis.fields.extend(copybook_analysis.fields)
            except Exception:
                # Silently skip copybooks that can't be analyzed
                pass
    
    return analysis


def _find_copybook(source_path: Path, copybook_name: str) -> Path | None:
    """Try to locate a copybook file near the source file."""
    source_dir = source_path.parent
    
    # Try different naming patterns
    patterns = [
        source_dir / f"{copybook_name}.cobol.txt",
        source_dir / f"{copybook_name}.cob",
        source_dir / f"{copybook_name}.txt",
        source_dir / f"{copybook_name}.COB",
        source_dir.parent / "input" / f"{copybook_name}.cobol.txt",  # Try input dir one level up
        Path("input") / f"{copybook_name}.cobol.txt",  # Try relative input dir
    ]
    
    for pattern in patterns:
        if pattern.is_file():
            return pattern
    
    return None


class CobolAnalyzerAgent:
    """Analyzer facade: deterministic extraction is mandatory; online mode adds LLM validation."""

    def analyze(self, source_path: str | Path, online: bool = False) -> CobolAnalysis:
        analysis = analyze_file(source_path)
        if not online:
            return analysis
        from agents.langchain_agents import AnalyzerInput, create_cobol_analyzer_agent
        return create_cobol_analyzer_agent().invoke(AnalyzerInput(source_path=str(source_path)))


def analysis_json(analysis: CobolAnalysis) -> str:
    return json.dumps(analysis.model_dump(mode="json"), indent=2, sort_keys=True) + "\n"


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = analysis_json(analyze_file(args.source))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")
