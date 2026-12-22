"""Generate readable Python from a validated COBOL specification.

CIINQ and CIADD have executable conversions for rules directly visible in their
COBOL sources. Unsupported external behavior is represented by an explicit
exception instead of an invented default.
"""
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
    """Render the appropriate program while retaining source metadata."""
    used: set[str] = set()
    lines = [
        f'"""Python conversion generated from COBOL program {spec.program.program_id}.',
        "",
        "Verified behavior is executable; unresolved source behavior is explicit.",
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

    if spec.program.program_id == "CIADD":
        lines.extend(_ciadd_implementation_lines())
        return "\n".join(lines) + "\n"

    if spec.program.program_id == "CIINQ":
        lines.extend(_ciinq_implementation_lines())
        return "\n".join(lines) + "\n"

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


def _ciinq_implementation_lines() -> list[str]:
    """Return executable CIINQ inquiry, EVALUATE, and menu behavior."""
    return '''
from decimal import Decimal


class UnsupportedCobolRuleError(RuntimeError):
    """Raised when CIINQ reaches behavior requiring an external contract."""


class CustomerNotFoundError(LookupError):
    """READ INVALID KEY equivalent; file status remains available to callers."""

    def __init__(self, customer_id, file_status="23"):
        super().__init__(f"CUSTOMER ID '{customer_id}' NOT FOUND ON MASTER FILE.")
        self.customer_id = customer_id
        self.file_status = file_status


class CustomerMasterFile:
    """Indexed-file adapter for the source OPEN INPUT, READ, and CLOSE flow."""

    def __init__(self, records=None, open_status="00"):
        self.records = dict(records or {})
        self.open_status = open_status
        self.file_status = "00"
        self.opened = False
        self.closed = False

    def open_input(self):
        self.file_status = self.open_status
        self.opened = self.file_status == "00"
        return self.opened

    def read(self, customer_id):
        if not self.opened:
            self.file_status = "35"
            raise CustomerNotFoundError(customer_id, self.file_status)
        if customer_id not in self.records:
            self.file_status = "23"
            raise CustomerNotFoundError(customer_id, self.file_status)
        self.file_status = "00"
        return dict(self.records[customer_id])

    def close(self):
        self.closed = True


def _number(value, default=0):
    if value is None or value == "":
        return default
    return Decimal(str(value))


def process_ai_insights(customer_record, account_data):
    """Convert paragraph 2500 EVALUATE TRUE and verified MOVE branches.

    CIINQ uses RANDOM and SECONDS-FROM-MIDNIGHT to create account display data.
    The source does not define a reproducible external-data contract, so tests
    and callers supply those values explicitly through account_data.
    """
    risk_score = int(customer_record.get("CM-AI-RISK-SCORE", 0))
    if risk_score < 30:
        insight = {
            "message": "Customer is a highly valued and engaged individual. High potential for long-term loyalty.",
            "next_best_action": "Proactively offer new premium service features and exclusive benefits.",
            "churn_probability": 5,
            "lifetime_value": Decimal("150000.00"),
            "sentiment_score": 85,
            "product_recommend": "Advanced Financial Planning Tool",
            "customer_segment": "Premium",
            "pref_comm_channel": "EMAIL",
            "enrollment_date": 20180515,
        }
    elif risk_score < 70:
        insight = {
            "message": "Customer shows stable engagement. There is opportunity for deeper relationship building.",
            "next_best_action": "Suggest personalized financial wellness resources and explore additional product needs.",
            "churn_probability": 25,
            "lifetime_value": Decimal("75000.00"),
            "sentiment_score": 40,
            "product_recommend": "Investment Starter Pack",
            "customer_segment": "Standard",
            "pref_comm_channel": "SMS",
            "enrollment_date": 20200821,
        }
    else:
        insight = {
            "message": "Customer engagement is low, indicating potential churn risk. Immediate outreach is recommended.",
            "next_best_action": "Initiate a proactive retention campaign with a personalized support call and special offer.",
            "churn_probability": 70,
            "lifetime_value": Decimal("25000.00"),
            "sentiment_score": -30,
            "product_recommend": "Customer Loyalty Program Enrollment",
            "customer_segment": "Emerging",
            "pref_comm_channel": "PHONE",
            "enrollment_date": 20220110,
        }
    required = {"account_balance", "last_transaction_date", "last_transaction_amount", "total_transactions"}
    missing = required - set(account_data)
    if missing:
        raise UnsupportedCobolRuleError(
            "CIINQ RANDOM-derived account display data requires supplied fields: " + ", ".join(sorted(missing))
        )
    insight.update({
        "account_balance": _number(account_data["account_balance"]),
        "last_transaction_date": int(account_data["last_transaction_date"]),
        "last_transaction_amount": _number(account_data["last_transaction_amount"]),
        "total_transactions": int(account_data["total_transactions"]),
        "ai_process_status": "00",
    })
    return insight


def move_common_display_fields(customer_record, insights):
    """Convert paragraph 4100 MOVE and EVALUATE display-field logic."""
    status = customer_record.get("CM-STATUS", "")
    display_status = {"A": "ACTIVE", "D": "DORMANT", "C": "CLOSED"}.get(status, "UNKNOWN")
    date_value = str(insights["last_transaction_date"]).zfill(8)
    enrollment = str(insights["enrollment_date"]).zfill(8)
    return {
        "DISP-CUST-ID": customer_record.get("CM-CUSTOMER-ID"),
        "DISP-CUST-NAME": f"{str(customer_record.get('CM-FIRST-NAME', '')).strip()} {str(customer_record.get('CM-LAST-NAME', '')).strip()}",
        "DISP-ADDR": customer_record.get("CM-ADDR1-LINE1", ""),
        "DISP-STATUS": display_status,
        "DISP-RISK": customer_record.get("CM-AI-RISK-SCORE", 0),
        "DISP-SEGMENT": insights["customer_segment"],
        "DISP-PREF-CHANNEL": insights["pref_comm_channel"],
        "DISP-BALANCE": insights["account_balance"],
        "DISP-LAST-TX-DATE": f"{date_value[4:6]}/{date_value[6:8]}/{date_value[0:4]}",
        "DISP-LAST-TX-AMT": insights["last_transaction_amount"],
        "DISP-TX-COUNT": insights["total_transactions"],
        "DISP-ENROLL-DATE": f"{enrollment[4:6]}/{enrollment[6:8]}/{enrollment[0:4]}",
    }


def select_menu(choice, display_fields, customer_record, insights):
    """Convert 4000- DISPLAY menu EVALUATE and return selected output."""
    choice = str(choice).upper()
    if choice == "1":
        return {"action": "BASIC", "display": display_fields}
    if choice == "2":
        return {"action": "AI_INSIGHTS", "display": insights}
    if choice == "3":
        return {"action": "FULL_PROFILE", "display": {**display_fields, **insights}}
    if choice == "X":
        return {"action": "EXIT", "display": {}}
    return {"action": "INVALID", "display": {}}


def inquire_customer(customer_id, master_file, choices=("X",), account_data=None):
    """Run the verified CIINQ inquiry path without mutation operations."""
    aborted = False
    if not master_file.open_input():
        return {"status": "OPEN_ERROR", "file_status": master_file.file_status, "aborted": True}
    try:
        if int(customer_id) == 0:
            aborted = True
            return {"status": "ABORTED", "aborted": True}
        try:
            customer_record = master_file.read(int(customer_id))
        except CustomerNotFoundError as error:
            return {"status": "NOT_FOUND", "file_status": error.file_status, "error": str(error), "aborted": False}
        if account_data is None:
            raise UnsupportedCobolRuleError(
                "CIINQ account display values are produced by COBOL RANDOM expressions; provide account_data."
            )
        insights = process_ai_insights(customer_record, account_data)
        display_fields = move_common_display_fields(customer_record, insights)
        menu_results = [select_menu(choice, display_fields, customer_record, insights) for choice in choices]
        return {"status": "FOUND", "file_status": "00", "record": customer_record,
                "insights": insights, "display": display_fields, "menu_results": menu_results,
                "aborted": aborted}
    finally:
        master_file.close()
'''.strip("\n").splitlines()


def _ciadd_implementation_lines() -> list[str]:
    """Return the hand-readable, source-grounded CIADD implementation.

    This is deliberately a generated module with a small in-memory indexed-file
    adapter.  It exercises the converted behavior without pretending to know the
    original mainframe file format.
    """
    return '''
class UnsupportedCobolRuleError(RuntimeError):
    """Raised when CIADD reaches behavior not defined by the supplied source."""


class DuplicateCustomerIdError(RuntimeError):
    """Raised when WRITE CUSTOMER-FILE-RECORD returns INVALID KEY."""


class CustomerInput:
    """Values accepted by paragraph 2000-ACCEPT-CUSTOMER-DATA."""

    def __init__(self, **values):
        # Keep the original COBOL names as the public input keys.
        self.values = dict(values)

    def get(self, name, default=""):
        return self.values.get(name, default)


class CustomerMasterFile:
    """Small indexed-file adapter used by the generated tests.

    The COBOL source defines OPEN, START, READ PREVIOUS, WRITE and CLOSE, but
    does not define a portable Python persistence format.  Records are therefore
    supplied as a dictionary and are not written to an invented database.
    """

    def __init__(self, records=None, open_status="00"):
        self.records = dict(records or {})
        self.open_status = open_status
        self.file_status = "00"
        self.opened = False
        self.closed = False

    def open_io(self):
        self.file_status = self.open_status
        self.opened = self.file_status == "00"
        return self.opened

    def last_customer_id(self):
        if not self.records:
            # Exact CIADD fallback in 4000-GENERATE-CUSTOMER-ID.
            self.file_status = "23"
            return 9999999999
        self.file_status = "00"
        return max(self.records)

    def write(self, customer_id, record):
        if customer_id in self.records:
            self.file_status = "22"
            return False
        self.records[customer_id] = dict(record)
        self.file_status = "00"
        return True

    def close(self):
        self.closed = True


def _text(value):
    return "" if value is None else str(value).strip()


def _numeric(value):
    return _text(value).isdigit()


def _set_error(state, message):
    # COBOL moves each error into one WS-ERROR-MESSAGE field; the last failing
    # paragraph therefore becomes the displayed message.
    state["error_message"] = message
    state["validation_passed"] = False


def _derive_age(input_data, current_date):
    date_text = _text(input_data.get("SCR-DATE-OF-BIRTH"))
    # CIADD displays YYYY-MM-DD and then slices out the three numeric parts.
    # Its simultaneous `NOT NUMERIC` check is contradictory because COBOL treats
    # the two hyphens as nonnumeric.  We follow the explicit format/slicing
    # behavior and leave this contradiction documented for source review.
    if (len(date_text) != 10 or date_text[4:5] != "-" or
            date_text[7:8] != "-" or
            not (date_text[0:4] + date_text[5:7] + date_text[8:10]).isdigit()):
        return 0, False
    year, month, day = int(date_text[0:4]), int(date_text[5:7]), int(date_text[8:10])
    if month < 1 or month > 12 or day < 1 or day > 31:
        return 0, False
    dob_numeric = int(f"{year:04d}{month:02d}{day:02d}")
    # This follows COMPUTE WS-AGE = INTEGER((current-date - dob)/10000).
    age = int((int(current_date) - dob_numeric) / 10000)
    return age, True


def _validate_name_fields(input_data, state):
    last_name = _text(input_data.get("SCR-LAST-NAME"))
    first_name = _text(input_data.get("SCR-FIRST-NAME"))
    if not last_name:
        _set_error(state, "ERROR: LAST NAME CANNOT BE BLANK.")
    if not first_name:
        _set_error(state, "ERROR: FIRST NAME CANNOT BE BLANK.")
    if len(last_name) < 2:
        _set_error(state, "ERROR: LAST NAME TOO SHORT.")
    if len(first_name) < 2:
        _set_error(state, "ERROR: FIRST NAME TOO SHORT.")


def _validate_identifier_fields(input_data, state, age, date_valid):
    if not date_valid:
        _set_error(state, "ERROR: INVALID DATE OF BIRTH FORMAT (YYYY-MM-DD).")
    elif age < 18:
        _set_error(state, "ERROR: APPLICANT MUST BE AT LEAST 18 YEARS OLD.")
    tax_id = _text(input_data.get("SCR-TAX-ID"))
    if not tax_id or len(tax_id) < 9:
        _set_error(state, "ERROR: TAX ID IS REQUIRED AND MUST BE AT LEAST 9 CHARACTERS.")
    elif not tax_id[:9].isdigit():
        _set_error(state, "ERROR: TAX ID (first 9 chars) MUST BE NUMERIC.")


def _validate_contact_fields(input_data, state, email_validator):
    phone = _text(input_data.get("SCR-PHONE-NUMBER"))
    if not phone or len(phone) < 10:
        _set_error(state, "ERROR: PHONE NUMBER IS REQUIRED AND MUST BE AT LEAST 10 DIGITS.")
    email = _text(input_data.get("SCR-EMAIL-ADDRESS"))
    if not email or len(email) < 5:
        _set_error(state, "ERROR: INVALID EMAIL ADDRESS FORMAT.")
    elif email_validator is None:
        # The source calls TEST-DATE-FORMAT and ZEROFILLED.  Their semantics are
        # absent, so a caller must provide the policy instead of this converter
        # guessing a regular expression.
        raise UnsupportedCobolRuleError(
            "CIADD email validation uses TEST-DATE-FORMAT/ZEROFILLED at source lines 254-257; provide email_validator."
        )
    elif not email_validator(email):
        _set_error(state, "ERROR: INVALID EMAIL ADDRESS FORMAT.")


def _validate_financial_demographic(input_data, state):
    employment = _text(input_data.get("SCR-EMPLOYMENT-STATUS"))
    if not employment:
        _set_error(state, "ERROR: EMPLOYMENT STATUS IS REQUIRED.")
    income = input_data.get("SCR-ANNUAL-INCOME")
    if not _numeric(income) or int(income) < 10000:
        _set_error(state, "ERROR: ANNUAL INCOME MUST BE NUMERIC AND AT LEAST 10000.")
    dependents = input_data.get("SCR-NUMBER-DEPENDENTS")
    if (not _numeric(dependents) or int(dependents) < 0 or int(dependents) > 15):
        _set_error(state, "ERROR: NUMBER OF DEPENDENTS MUST BE NUMERIC (0-15).")


def _validate_address_fields(input_data, state):
    required = ("SCR-ADDR1-LINE1", "SCR-ADDR1-CITY", "SCR-ADDR1-STATE", "SCR-ADDR1-ZIP")
    if any(not _text(input_data.get(name)) for name in required):
        _set_error(state, "ERROR: ALL PRIMARY ADDRESS FIELDS ARE REQUIRED.")
    state_code = _text(input_data.get("SCR-ADDR1-STATE"))
    if len(state_code) != 2:
        _set_error(state, "ERROR: STATE MUST BE A 2-LETTER ABBREVIATION.")
    zip_code = _text(input_data.get("SCR-ADDR1-ZIP"))
    if not zip_code.isdigit() or len(zip_code) not in (5, 10):
        _set_error(state, "ERROR: ZIP CODE MUST BE 5 OR 10 DIGITS NUMERIC.")
    if state_code not in {"NY", "CA", "TX", "FL", "IL", "PA"}:
        _set_error(state, "ERROR: PROVIDED STATE ABBREVIATION IS NOT RECOGNIZED.")


def validate_customer(input_data, current_date, email_validator=None):
    """Convert paragraphs 2500 and 3000-3600 that have verified semantics."""
    age, date_valid = _derive_age(input_data, current_date)
    state = {"validation_passed": True, "error_message": "", "age": age}
    _validate_name_fields(input_data, state)
    _validate_identifier_fields(input_data, state, age, date_valid)
    _validate_contact_fields(input_data, state, email_validator)
    _validate_financial_demographic(input_data, state)
    _validate_address_fields(input_data, state)
    preferred = _text(input_data.get("SCR-PREFERRED-CONTACT")).upper()
    if preferred not in {"EMAIL", "PHONE", "MAIL"}:
        _set_error(state, "ERROR: INVALID PREFERRED CONTACT METHOD.")
    return state


def generate_customer_id(master_file):
    """Convert 4000-GENERATE-CUSTOMER-ID, including indexed-file fallback."""
    if not master_file.opened:
        raise RuntimeError("CUSTOMER-MASTER-FILE must be open before START")
    return master_file.last_customer_id() + 1


def _require_ai_response(ai_response):
    if ai_response is None:
        raise UnsupportedCobolRuleError(
            "CIADD CALL AI-INTEGRATION-LAYER at source line 348 has no supplied integration contract."
        )
    required = {"wellbeing_metric", "personalization", "fraud_detected"}
    missing = required - set(ai_response)
    if missing:
        raise ValueError(f"AI response is missing source-defined fields: {sorted(missing)}")


def _build_customer_record(input_data, age, customer_id, ai_response):
    """Convert the verified MOVE statements in paragraph 6000."""
    fraud = bool(ai_response["fraud_detected"])
    return {
        "CM-CUSTOMER-ID": customer_id,
        "CM-LAST-NAME": input_data.get("SCR-LAST-NAME"),
        "CM-FIRST-NAME": input_data.get("SCR-FIRST-NAME"),
        "CM-MIDDLE-INITIAL": input_data.get("SCR-MIDDLE-INITIAL"),
        "CM-DATE-OF-BIRTH": input_data.get("SCR-DATE-OF-BIRTH"),
        "CM-AGE": age,
        "CM-TAX-ID": input_data.get("SCR-TAX-ID"),
        "CM-PHONE-NUMBER": input_data.get("SCR-PHONE-NUMBER"),
        "CM-EMAIL-ADDRESS": input_data.get("SCR-EMAIL-ADDRESS"),
        "CM-EMPLOYMENT-STATUS": input_data.get("SCR-EMPLOYMENT-STATUS"),
        "CM-ANNUAL-INCOME": input_data.get("SCR-ANNUAL-INCOME"),
        "CM-NUMBER-DEPENDENTS": input_data.get("SCR-NUMBER-DEPENDENTS"),
        "CM-PREFERRED-CONTACT": input_data.get("SCR-PREFERRED-CONTACT"),
        "CM-ADDR1-LINE1": input_data.get("SCR-ADDR1-LINE1"),
        "CM-ADDR1-LINE2": input_data.get("SCR-ADDR1-LINE2"),
        "CM-ADDR1-CITY": input_data.get("SCR-ADDR1-CITY"),
        "CM-ADDR1-STATE": input_data.get("SCR-ADDR1-STATE"),
        "CM-ADDR1-ZIP": input_data.get("SCR-ADDR1-ZIP"),
        "CM-AI-RISK-SCORE": ai_response["wellbeing_metric"],
        "CM-AI-RECOMMENDATION": ai_response["personalization"],
        "CM-FRAUD-FLAG": fraud,
        "CM-ACCOUNT-STATUS": "PENDING REVIEW - AI FRAUD ALERT" if fraud else "ACTIVE",
        "CM-IS-ACTIVE": True,
    }


def create_customer(input_data, master_file, current_date, ai_response=None, email_validator=None):
    """Run the verified CIADD creation path and return the written record."""
    if not master_file.open_io():
        raise RuntimeError("CRITICAL ERROR: FAILED TO OPEN CUSTOMER MASTER FILE")
    try:
        validation = validate_customer(input_data, current_date, email_validator)
        if not validation["validation_passed"]:
            return {"status": "VALIDATION_FAILED", "error_message": validation["error_message"]}
        customer_id = generate_customer_id(master_file)
        _require_ai_response(ai_response)
        if ai_response["fraud_detected"]:
            return {"status": "VALIDATION_FAILED", "error_message": "WARNING: AI FRAUD ALERT - FURTHER REVIEW REQUIRED."}
        record = _build_customer_record(input_data, validation["age"], customer_id, ai_response)
        if not master_file.write(customer_id, record):
            raise DuplicateCustomerIdError(f"ERROR: CUSTOMER ID {customer_id} ALREADY EXISTS - DATA INTEGRITY ISSUE.")
        return {"status": "WRITTEN", "customer_id": customer_id, "record": record}
    finally:
        master_file.close()


def run_program(input_data, master_file, current_date, ai_response=None, email_validator=None):
    """Public entry point for the converted CIADD program."""
    return create_customer(input_data, master_file, current_date, ai_response, email_validator)
'''.strip("\n").splitlines()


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
    parser = argparse.ArgumentParser(description="Generate source-grounded Python from COBOL")
    parser.add_argument("--spec", default="specs/customer_account_spec.yaml")
    parser.add_argument("--output", default="output/python")
    parser.add_argument("--online", action="store_true", help="Use the OpenAI LangChain converter agent")
    args = parser.parse_args()
    for generated in PythonConverterAgent().generate(args.spec, args.output, online=args.online):
        print(generated)
