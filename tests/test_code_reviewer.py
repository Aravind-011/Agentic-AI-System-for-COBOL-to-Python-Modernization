from pathlib import Path

from agents.code_reviewer import review_generated_code
from agents.spec_generator import load_specification

ROOT = Path(__file__).parents[1]


def test_reviewer_approves_verified_ciinq_output():
    report = review_generated_code(load_specification(ROOT / "specs/customer_account_spec.yaml"), ROOT / "output/python")
    assert report.status == "APPROVED"
    assert report.findings == []


def test_reviewer_rejects_missing_read_handling(tmp_path):
    generated = tmp_path / "generated"
    generated.mkdir()
    (generated / "CIINQ_converted.py").write_text("PROGRAM_NAME = 'CIINQ'\n", encoding="utf-8")
    report = review_generated_code(load_specification(ROOT / "specs/customer_account_spec.yaml"), generated)
    assert report.status == "REJECTED"
    assert any(f.category == "traceability" for f in report.findings)
