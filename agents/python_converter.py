"""Generate one readable Python outline from a validated COBOL specification."""
from __future__ import annotations

import argparse
import ast
import re
from pathlib import Path

from agents.spec_generator import AgentSpecification, load_specification


def _python_name(cobol_name: str, used: set[str]) -> str:
    """Turn a COBOL name into a readable, unique Python identifier."""
    candidate = re.sub(r"[^A-Z0-9_]", "_", cobol_name.upper()) or "FIELD"
    if candidate[0].isdigit():
        candidate = f"FIELD_{candidate}"
    result = candidate
    number = 2
    while result in used:
        result = f"{candidate}_{number}"
        number += 1
    used.add(result)
    return result


def validate_spec_for_conversion(spec: AgentSpecification) -> None:
    """Require only the basic program identity needed for source generation."""
    if not spec.program.program_id:
        raise ValueError("The specification must contain a COBOL program ID")
    if not spec.program.source_file:
        raise ValueError("The specification must contain the COBOL source file")


def render_converted_program(spec: AgentSpecification) -> str:
    """Render a readable Python outline without creating models or services."""
    used: set[str] = set()
    lines = [
        f'"""Readable Python outline generated from COBOL program {spec.program.program_id}.',
        "",
        "This file records COBOL structure and metadata in Python form.",
        "It is intentionally not a complete executable implementation.",
        '"""',
        "",
        f"PROGRAM_NAME = {spec.program.program_id!r}",
        f"COBOL_SOURCE_FILE = {spec.program.source_file!r}",
        "",
        "# COBOL fields and their original PIC clauses.",
        "COBOL_FIELDS = {",
    ]
    for field in spec.data_structures:
        lines.append(
            f"    {field.name!r}: {{'python_name': {_python_name(field.name, used)!r}, "
            f"'pic_clause': {field.pic_clause!r}, 'level': {field.level}, "
            f"'source_line': {field.source_line}}},"
        )
    lines.extend(["}", "", "# COBOL copybook dependencies.", f"COPYBOOKS = { [item.name for item in spec.copybook_dependencies]!r}", ""])

    lines.append("def run_program() -> None:")
    lines.append(f"    \"\"\"Python outline for COBOL program {spec.program.program_id}.\"\"\"")
    for operation in spec.file_operations:
        lines.append(f"    # COBOL {operation.operation} at source line {operation.source_line}: {operation.statement}")
    lines.append("    # Paragraph details remain available in the analyzer JSON used to create this specification.")
    lines.append("    raise NotImplementedError(")
    lines.append("        'Detailed business behavior must be implemented only after source rules are verified.'")
    lines.append("    )")
    lines.append("")
    return "\n".join(lines)


def generate_python_code(spec_path: str | Path, output_dir: str | Path = "output/python") -> list[Path]:
    """Generate one Python source file from the validated YAML specification."""
    spec = load_specification(spec_path)
    validate_spec_for_conversion(spec)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    # Remove only the old generated application files from this converter.
    old_files = {"__init__.py", "customer_models.py", "customer_repository.py", "customer_inquiry_service.py"}
    for old_file in old_files:
        path = destination / old_file
        if path.exists():
            path.unlink()

    output = destination / f"{spec.program.program_id}_converted.py"
    output.write_text(render_converted_program(spec), encoding="utf-8")
    return [output]


class PythonConverterAgent:
    """Converter facade supporting deterministic and real LangChain execution."""

    def generate(self, spec_path: str | Path, output_dir: str | Path = "output/python", online: bool = False) -> list[Path]:
        if not online:
            return generate_python_code(spec_path, output_dir)
        from agents.langchain_agents import ConverterInput, create_python_converter_agent

        result = create_python_converter_agent().invoke(
            ConverterInput(specification_path=str(spec_path), output_dir=str(output_dir)))
        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        paths: list[Path] = []
        for generated in result.files:
            path = destination / Path(generated.path).name
            path.write_text(generated.content, encoding="utf-8")
            if path.suffix == ".py":
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            paths.append(path)
        if not paths:
            raise RuntimeError("Online Python Converter Agent returned no files")
        return paths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a readable Python outline from COBOL")
    parser.add_argument("--spec", default="specs/customer_account_spec.yaml")
    parser.add_argument("--output", default="output/python")
    parser.add_argument("--online", action="store_true", help="Use the OpenAI LangChain converter agent")
    args = parser.parse_args()
    for generated in PythonConverterAgent().generate(args.spec, args.output, online=args.online):
        print(generated)
