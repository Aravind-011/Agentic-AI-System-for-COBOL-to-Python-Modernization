"""Behavior tests for the executable CIINQ conversion."""

import importlib.util
from decimal import Decimal
from pathlib import Path

import pytest

from agents.python_converter import generate_python_code

ROOT = Path(__file__).parents[1]


def _module(tmp_path):
    generate_python_code(ROOT / "specs/customer_account_spec.yaml", tmp_path)
    path = tmp_path / "CIINQ_converted.py"
    module_spec = importlib.util.spec_from_file_location("ciinq_converted", path)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def _record(risk_score=20):
    return {
        "CM-CUSTOMER-ID": 123,
        "CM-FIRST-NAME": "Jane",
        "CM-LAST-NAME": "Smith",
        "CM-ADDR1-LINE1": "1 Main Street",
        "CM-STATUS": "A",
        "CM-AI-RISK-SCORE": risk_score,
    }


def _account_data():
    return {
        "account_balance": "1000.00",
        "last_transaction_date": 20261221,
        "last_transaction_amount": "25.50",
        "total_transactions": 12,
    }


def test_ciinq_reads_customer_and_executes_ai_evaluate_and_menu(tmp_path):
    module = _module(tmp_path)
    master_file = module.CustomerMasterFile({123: _record(20)})
    result = module.inquire_customer(123, master_file, choices=("1", "2", "X"), account_data=_account_data())
    assert result["status"] == "FOUND"
    assert result["file_status"] == "00"
    assert result["insights"]["customer_segment"] == "Premium"
    assert result["insights"]["lifetime_value"] == Decimal("150000.00")
    assert result["menu_results"][0]["action"] == "BASIC"
    assert result["menu_results"][1]["action"] == "AI_INSIGHTS"
    assert result["display"]["DISP-STATUS"] == "ACTIVE"
    assert master_file.closed is True


def test_ciinq_evaluate_selects_standard_and_emerging_branches(tmp_path):
    module = _module(tmp_path)
    for risk, segment in ((30, "Standard"), (70, "Emerging")):
        result = module.inquire_customer(risk, module.CustomerMasterFile({risk: _record(risk)}),
                                         account_data=_account_data())
        assert result["insights"]["customer_segment"] == segment


def test_ciinq_preserves_invalid_key_status_23(tmp_path):
    module = _module(tmp_path)
    master_file = module.CustomerMasterFile({})
    result = module.inquire_customer(123, master_file, account_data=_account_data())
    assert result["status"] == "NOT_FOUND"
    assert result["file_status"] == "23"
    assert master_file.closed is True


def test_ciinq_preserves_abort_and_open_error_paths(tmp_path):
    module = _module(tmp_path)
    aborted = module.inquire_customer(0, module.CustomerMasterFile({123: _record()}))
    assert aborted["status"] == "ABORTED"
    opened = module.inquire_customer(123, module.CustomerMasterFile({123: _record()}, open_status="41"))
    assert opened["status"] == "OPEN_ERROR"


def test_ciinq_does_not_guess_random_account_values(tmp_path):
    module = _module(tmp_path)
    with pytest.raises(module.UnsupportedCobolRuleError, match="RANDOM"):
        module.inquire_customer(123, module.CustomerMasterFile({123: _record()}))
