from pathlib import Path

import pytest

from agents.python_converter import generate_python_code

ROOT = Path(__file__).parents[1]


def test_converter_generates_one_executable_python_file(tmp_path):
    paths = generate_python_code(ROOT / "specs/customer_account_spec.yaml", tmp_path)
    names = {path.name for path in paths}
    assert names == {"CIINQ_converted.py"}


def test_generated_program_preserves_cobol_metadata(tmp_path):
    generate_python_code(ROOT / "specs/customer_account_spec.yaml", tmp_path)
    source = (tmp_path / "CIINQ_converted.py").read_text(encoding="utf-8")
    assert "CM-CUSTOMER-ID" in source
    assert "9(10)" in source
    assert "COBOL_FIELDS" in source


def test_ciinq_generated_program_implements_verified_behavior(tmp_path):
    generate_python_code(ROOT / "specs/customer_account_spec.yaml", tmp_path)
    source = (tmp_path / "CIINQ_converted.py").read_text(encoding="utf-8")
    assert "def inquire_customer" in source
    assert "def process_ai_insights" in source
    assert "NotImplementedError" not in source
    assert "customer_models" not in source
