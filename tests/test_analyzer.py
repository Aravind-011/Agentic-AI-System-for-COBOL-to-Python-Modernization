from pathlib import Path
import pytest
from agents.cobol_analyzer import analyze_file, analyze_cobol, load_cobol_source

ROOT = Path(__file__).parents[1]

def test_loader_preserves_cobol_source():
    source = load_cobol_source(ROOT / "input" / "CIINQ.cobol.txt")
    assert "PROGRAM-ID. CIINQ." in source
    assert source.endswith("\n")

def test_ciinq_analysis_extracts_real_structure():
    analysis = analyze_file(ROOT / "input" / "CIINQ.cobol.txt")
    assert analysis.program_id == "CIINQ"
    assert analysis.divisions_missing == []
    assert "CPCI01" in analysis.copybooks
    assert {"1000-INITIALIZATION", "3000-READ-CUSTOMER-RECORD", "4000-DISPLAY-MENU-AND-DETAILS"}.issubset({p.name for p in analysis.paragraphs})
    assert analysis.supported_statements["READ"] >= 1
    assert any(o.operation == "OPEN" for o in analysis.file_operations)
    assert "READ INVALID KEY branch" in analysis.error_handling
    assert analysis.read_only is True
    assert [(op.operation, op.line_number) for op in analysis.file_operations] == [
        ("OPEN", 148), ("READ", 236), ("CLOSE", 343)
    ]
    assert all(op.source_text == op.statement for op in analysis.file_operations)

def test_cpci01_analysis_extracts_pic_fields_and_conditions():
    analysis = analyze_file(ROOT / "input" / "CPCI01.cobol.txt")
    fields = {field.name: field for field in analysis.fields}
    assert fields["CM-CUSTOMER-ID"].picture == "9(10)"
    assert "IS-ACTIVE" in fields["CM-STATUS"].conditions
    assert fields["CM-AI-RISK-SCORE"].picture == "9(03)"
    assert analysis.file_operations == []

def test_missing_source_raises_clear_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="COBOL source file not found"):
        load_cobol_source(tmp_path / "missing.cobol.txt")

def test_missing_divisions_are_reported():
    result = analyze_cobol(" IDENTIFICATION DIVISION.\n PROGRAM-ID. DEMO.\n", "demo.cobol")
    assert result.program_id == "DEMO"
    assert "DATA DIVISION" in result.divisions_missing


def test_ciadd_detects_actual_mutable_operations_without_comment_false_positives():
    analysis = analyze_file(ROOT / "input" / "CIADD.cobol.txt")
    assert analysis.program_id == "CIADD"
    assert [(op.operation, op.line_number) for op in analysis.file_operations] == [
        ("OPEN", 135), ("READ", 328), ("WRITE", 412), ("CLOSE", 464)
    ]
    assert analysis.read_only is False
    assert "CALL" in analysis.unsupported_constructs
