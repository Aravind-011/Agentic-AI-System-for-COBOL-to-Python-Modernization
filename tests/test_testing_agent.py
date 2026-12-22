from pathlib import Path

from agents.testing_agent import generate_test_cases, run_python_tests
from agents.spec_generator import load_specification

ROOT = Path(__file__).parents[1]


def test_testing_agent_generates_evidence_based_cases():
    cases = generate_test_cases(load_specification(ROOT / "specs/customer_account_spec.yaml"))
    assert {case.name for case in cases} >= {"valid_customer_lookup", "customer_not_found", "open_read_close_lifecycle"}
    assert any("23" in case.expected for case in cases)
    assert all(case.source_evidence for case in cases)


def test_testing_agent_runs_python_validation_without_claiming_equivalence():
    results = run_python_tests(ROOT, load_specification(ROOT / "specs/customer_account_spec.yaml"))
    assert results.status == "PASSED"
    if not results.cobol_runtime_available:
        assert results.differential_validation == "UNAVAILABLE"
        assert "no equivalence claim" in results.differential_note.lower()

