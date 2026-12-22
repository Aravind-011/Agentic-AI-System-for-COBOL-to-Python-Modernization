from pathlib import Path

import pytest

from agents.python_converter import generate_python_code

ROOT = Path(__file__).parents[1]


def test_converter_generates_one_python_outline(tmp_path):
    paths = generate_python_code(ROOT / "specs/customer_account_spec.yaml", tmp_path)
    names = {path.name for path in paths}
    assert names == {"CIINQ_converted.py"}


def test_generated_outline_preserves_cobol_metadata(tmp_path):
    generate_python_code(ROOT / "specs/customer_account_spec.yaml", tmp_path)
    source = (tmp_path / "CIINQ_converted.py").read_text(encoding="utf-8")
    assert "CM-CUSTOMER-ID" in source
    assert "9(10)" in source
    assert "COBOL_FIELDS" in source


def test_generated_outline_keeps_unimplemented_behavior_explicit(tmp_path):
    generate_python_code(ROOT / "specs/customer_account_spec.yaml", tmp_path)
    source = (tmp_path / "CIINQ_converted.py").read_text(encoding="utf-8")
    assert "NotImplementedError" in source
    assert "customer_models" not in source
