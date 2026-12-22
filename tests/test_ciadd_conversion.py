"""Tests for the executable behavior generated from CIADD."""

import importlib.util
from pathlib import Path

import pytest

from agents.python_converter import generate_python_code

ROOT = Path(__file__).parents[1]


def _module(tmp_path):
    generate_python_code(ROOT / "specs/CIADD_spec.yaml", tmp_path)
    path = tmp_path / "CIADD_converted.py"
    spec = importlib.util.spec_from_file_location("ciadd_converted", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _input(module, **overrides):
    values = {
        "SCR-LAST-NAME": "Smith",
        "SCR-FIRST-NAME": "Jane",
        "SCR-MIDDLE-INITIAL": "Q",
        "SCR-DATE-OF-BIRTH": "1990-01-01",
        "SCR-TAX-ID": "123456789",
        "SCR-PHONE-NUMBER": "123-456-7890",
        "SCR-EMAIL-ADDRESS": "jane@example.com",
        "SCR-EMPLOYMENT-STATUS": "F",
        "SCR-ANNUAL-INCOME": 50000,
        "SCR-NUMBER-DEPENDENTS": 2,
        "SCR-PREFERRED-CONTACT": "EMAIL",
        "SCR-ADDR1-LINE1": "1 Main Street",
        "SCR-ADDR1-LINE2": "",
        "SCR-ADDR1-CITY": "New York",
        "SCR-ADDR1-STATE": "NY",
        "SCR-ADDR1-ZIP": "10001",
    }
    values.update(overrides)
    return module.CustomerInput(**values)


def test_ciadd_validates_and_writes_a_customer(tmp_path):
    module = _module(tmp_path)
    master_file = module.CustomerMasterFile({100: {"CM-CUSTOMER-ID": 100}})
    result = module.create_customer(
        _input(module), master_file, 20261221,
        ai_response={"wellbeing_metric": 10, "personalization": "STANDARD", "fraud_detected": False},
        email_validator=lambda email: "@" in email,
    )
    assert result["status"] == "WRITTEN"
    assert result["customer_id"] == 101
    assert result["record"]["CM-AGE"] == 36
    assert master_file.records[101]["CM-LAST-NAME"] == "Smith"
    assert master_file.closed is True


def test_ciadd_preserves_invalid_key_write_handling(tmp_path):
    module = _module(tmp_path)
    master_file = module.CustomerMasterFile({100: {"CM-CUSTOMER-ID": 100}, 101: {"CM-CUSTOMER-ID": 101}})
    master_file.last_customer_id = lambda: 100  # deterministic collision fixture
    with pytest.raises(module.DuplicateCustomerIdError):
        module.create_customer(
            _input(module), master_file, 20261221,
            ai_response={"wellbeing_metric": 10, "personalization": "STANDARD", "fraud_detected": False},
            email_validator=lambda email: True,
        )
    assert master_file.file_status == "22"


def test_ciadd_does_not_guess_external_ai_or_email_rules(tmp_path):
    module = _module(tmp_path)
    master_file = module.CustomerMasterFile({100: {"CM-CUSTOMER-ID": 100}})
    with pytest.raises(module.UnsupportedCobolRuleError, match="email validation"):
        module.create_customer(_input(module), master_file, 20261221)
