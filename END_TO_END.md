# End-to-End Workflow: Customer Account Modernization

## Overview

This document describes the complete pipeline for modernizing COBOL applications to Python, with integrated code review and testing. The workflow processes COBOL source files through five logical stages:

1. **Analyzer** — Deterministic COBOL parsing (Milestone 1)
2. **Specification Generator** — Fact-grounded specification creation (Milestone 2)
3. **Python Converter** — Verified component generation (Milestone 3)
4. **Code Reviewer** — Automated code quality and security review
5. **Testing Agent** — Validation and test generation

Generated reports are written to `output/reports/` with optional LangGraph orchestration via `main.py`.

---

## Architecture

```
INPUT: COBOL Source Files
    │
    ├─ input/CIINQ.cobol.txt (Customer Inquiry)
    └─ input/CPCI01.cobol.txt (Customer Account Detail)
         │
         ▼
╔════════════════════════════════════════════════════════════╗
║                STAGE 1: COBOL ANALYZER                     ║
║            agents/cobol_analyzer.py                        ║
║                                                            ║
║  Deterministic extraction:                                 ║
║  • Divisions and program metadata                          ║
║  • Fields with PIC clauses and hierarchy                   ║
║  • 88-level conditions                                     ║
║  • Paragraphs and statement counts                         ║
║  • File operations (OPEN, READ, WRITE, etc.)               ║
║  • Copybook dependencies                                   ║
║  • Error handling patterns                                 ║
╚════════════════════════════════════════════════════════════╝
         │
         ▼
   output/analysis/
    │
    ├─ CIINQ.json
    └─ CPCI01.json
         │
         ▼
╔════════════════════════════════════════════════════════════╗
║          STAGE 2: SPECIFICATION GENERATOR                  ║
║            agents/spec_generator.py                        ║
║                                                            ║
║  Fact-grounded specification:                              ║
║  • Program information and metadata                        ║
║  • Data structures with PIC metadata                       ║
║  • File operations with evidence                           ║
║  • Business rules (verified/inferred/unknown)              ║
║  • Python conversion requirements                          ║
║  • Testing requirements and open questions                 ║
║  • Read-only behavior verification                         ║
║                                                            ║
║  Modes:                                                    ║
║  • --offline: Deterministic, no LLM (default)              ║
║  • (with OPENAI_API_KEY): LangChain ChatOpenAI inference   ║
╚════════════════════════════════════════════════════════════╝
         │
         ▼
   specs/
    │
    └─ customer_account_spec.yaml
         │
         ▼
╔════════════════════════════════════════════════════════════╗
║          STAGE 3: PYTHON CONVERTER                         ║
║            agents/python_converter.py                      ║
║                                                            ║
║  Validated generation (CIINQ only):                        ║
║  • Validates read-only behavior                            ║
║  • Generates Pydantic models from fields                   ║
║  • Generates repository boundary layer                     ║
║  • Generates inquiry service with error handling           ║
║  • Preserves COBOL semantics (names, precision, etc.)      ║
║  • Embeds source line numbers for traceability             ║
╚════════════════════════════════════════════════════════════╝
         │
         ▼
   app/
    │
    ├─ models/customer_models.py
    ├─ repositories/customer_repository.py
    └─ services/inquiry_service.py
         │
         ▼
╔════════════════════════════════════════════════════════════╗
║           STAGE 4: CODE REVIEWER                           ║
║            agents/code_reviewer.py                         ║
║                                                            ║
║  Automated review:                                         ║
║  • Pydantic model validation                               ║
║  • Type checking and imports                               ║
║  • Security and best practices                             ║
║  • COBOL semantics preservation                            ║
║  • Documentation completeness                              ║
║                                                            ║
║  Decision: APPROVE or ROUTE TO CONVERTER (retry)           ║
╚════════════════════════════════════════════════════════════╝
         │
         ├─ APPROVE ──────────────────┐
         │                            │
         └─ ISSUES ────────┐           │
              (retry)      │           │
                           ▼           │
╔════════════════════════════════════════════════════════════╗
║           STAGE 5: TESTING AGENT                           ║
║            agents/testing_agent.py                         ║
║                                                            ║
║  Test generation and validation:                           ║
║  • Unit tests for models and repository                    ║
║  • Integration tests for inquiry service                   ║
║  • INVALID KEY handling verification                       ║
║  • COBOL state machine preservation                        ║
║  • Decimal precision validation                            ║
║  • Field name compatibility checks                         ║
╚════════════════════════════════════════════════════════════╝
         │
         ▼
   output/reports/
    │
    ├─ code_review_report.json
    ├─ test_results.json
    └─ validation_report.md
         │
         ▼
   pytest execution
         │
         ▼
   MODERNIZATION COMPLETE
```

---

## Running the Workflow

### Quick Start: Command-Line Pipeline

Run the five stages sequentially:

```bash
# Stage 1: Analyze COBOL sources
python3 -m agents.cobol_analyzer input/CIINQ.cobol.txt --output output/analysis/CIINQ.json
python3 -m agents.cobol_analyzer input/CPCI01.cobol.txt --output output/analysis/CPCI01.json

# Stage 2: Generate specification (offline mode)
python3 -m agents.spec_generator --offline

# Stage 3: Convert to Python (validates spec for CIINQ)
python3 -m agents.python_converter

# Stage 4: Code review
python3 -m agents.code_reviewer

# Stage 5: Test and validate
python3 -m agents.testing_agent

# Run pytest
pytest -q
```

### Advanced: LangGraph Orchestration

Use `main.py` to run the workflow with orchestration, retry logic, and resumable checkpoints:

```bash
# Run with LangGraph
python3 main.py --input input/CIINQ.cobol.txt

# Options:
# --input: Path to COBOL source file (default: input/CIINQ.cobol.txt)
# --max-retries: Max converter retries on reviewer feedback (default: 3)
# --verbose: Verbose output logging
```

**What LangGraph does:**
- Manages workflow state across five stages
- Routes reviewer feedback back to converter (up to max-retries)
- Uses thread ID with in-memory checkpoint saver for resumable state
- Writes final reports to `output/reports/`
- Handles errors gracefully with retry logic

---

## Stage 1: Deterministic COBOL Analysis

### Input
- `input/CIINQ.cobol.txt` — Customer inquiry program
- `input/CPCI01.cobol.txt` — Customer account detail program

### Command
```bash
python3 -m agents.cobol_analyzer input/CIINQ.cobol.txt --output output/analysis/CIINQ.json
python3 -m agents.cobol_analyzer input/CPCI01.cobol.txt --output output/analysis/CPCI01.json
```

### What Gets Extracted

**Program Metadata**
- PROGRAM-ID: `CIINQ`, `CPCI01`
- Divisions found/missing
- Source line count

**Data Structures**
- Fields with levels (1, 5, 10, 15, 49, 77, 78, 79)
- PIC clauses for type information
- Parent-child field hierarchy
- 88-level conditions (named status values)

**Program Logic**
- Paragraphs and line numbers
- Statement counts (PERFORM, IF, EVALUATE, MOVE, READ, WRITE)
- File operations (OPEN, READ, WRITE, CLOSE, REWRITE, DELETE)
- Input/output references (ACCEPT, DISPLAY)

**Dependencies & Patterns**
- Copybook dependencies (COPY statements)
- Error handling patterns (INVALID KEY, FILE STATUS, NOT FOUND)
- Unsupported constructs (EXEC SQL, CALL, SORT, MERGE, SEARCH)

### Output
JSON analysis in `output/analysis/CIINQ.json`:

```json
{
  "source_file": "CIINQ.cobol.txt",
  "program_id": "CIINQ",
  "divisions_found": [
    "IDENTIFICATION DIVISION",
    "DATA DIVISION",
    "PROCEDURE DIVISION"
  ],
  "fields": [
    {
      "name": "ACCT-NUMBER",
      "level": 5,
      "picture": "9(10)",
      "parent": "CUST-RECORD",
      "line_number": 42
    }
  ],
  "file_operations": [
    {
      "operation": "READ",
      "statement": "READ CUST-FILE INTO CUST-RECORD",
      "line_number": 105
    }
  ],
  "copybooks": ["CUSTMAST"],
  "error_handling": ["READ INVALID KEY branch"],
  "source_lines": 342
}
```

---

## Stage 2: Fact-Grounded Specification Generator

### Input
JSON analysis from Stage 1:
- `output/analysis/CIINQ.json`
- `output/analysis/CPCI01.json`

### Command
```bash
# Offline mode (deterministic, no LLM)
python3 -m agents.spec_generator --offline

# Online mode (with LangChain and OpenAI)
export OPENAI_API_KEY="sk-..."
python3 -m agents.spec_generator
```

### Output
YAML specification in `specs/customer_account_spec.yaml`:

```yaml
schema_version: "1.0"
agent:
  name: "Agent Specification Generator"
  generation_mode: "deterministic_offline"

program:
  source_file: "CIINQ.cobol.txt"
  program_id: "CIINQ"
  source_lines: 342
  read_only: true
  divisions_found:
    - "IDENTIFICATION DIVISION"
    - "DATA DIVISION"
    - "PROCEDURE DIVISION"

data_structures:
  - name: "ACCT-NUMBER"
    level: 5
    parent: "CUST-RECORD"
    pic_clause: "9(10)"
    source_line: 42

file_operations:
  - operation: "OPEN"
    statement: "OPEN INPUT CUST-FILE."
    source_line: 95
  - operation: "READ"
    statement: "READ CUST-FILE INTO CUST-RECORD"
    source_line: 105

business_rules:
  - rule_id: "BR-001"
    statement: "Account number is numeric 10 digits"
    classification: "verified"
    source_lines: [42]

python_conversion_requirements:
  target_language: "Python 3.11+"
  preserve_cobol_field_names: true
  preserve_pic_clauses_as_metadata: true
  preserve_numeric_precision: true
  unsupported_constructs: []
```

---

## Stage 3: Python Converter

### Prerequisites
- Specification must be for `CIINQ` program
- `read_only: true` must be verified in specification
- Only `OPEN`, `READ`, `CLOSE` operations (no write/delete)

### Command
```bash
python3 -m agents.python_converter --spec specs/customer_account_spec.yaml --output app/
```

### Output: Generated Python Components

#### 1. Customer Models (`app/models/customer_models.py`)
```python
"""Generated from CPCI01.cobol.txt; do not hand-edit generated behavior."""
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class CustomerRecord(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra='allow')
    
    ACCT_NUMBER: int | None = Field(
        default=None,
        alias="ACCT-NUMBER",
        json_schema_extra={
            'pic_clause': '9(10)',
            'cobol_level': 5,
            'source_line': 42
        }
    )
    
    def cobol_values(self) -> dict[str, object]:
        return self.model_dump(by_alias=True, exclude_none=True)
```

**Key Features:**
- Pydantic V2 models with validation
- PIC clause metadata preserved in JSON schema
- COBOL field names accessible via `alias`
- Python names (underscores) for attribute access
- `cobol_values()` method for COBOL-compatible output

#### 2. Repository (`app/repositories/customer_repository.py`)
```python
class CustomerMasterRepository:
    """Small in-memory adapter used by tests and local development."""
    
    def __init__(self, records: Mapping[str, CustomerRecord] | None = None):
        self._records = dict(records or {})
        self.is_open = False

    def open(self) -> None:
        self.is_open = True

    def read(self, customer_id: str) -> CustomerRecord | None:
        if not self.is_open:
            raise RuntimeError("Customer master file is not open")
        return self._records.get(customer_id)

    def close(self) -> None:
        self.is_open = False
```

**Key Features:**
- Mirrors COBOL state machine (OPEN → READ → CLOSE)
- Raises exception if file not open
- Returns `None` on keyed READ miss (INVALID KEY equivalent)

#### 3. Inquiry Service (`app/services/inquiry_service.py`)
```python
class CustomerNotFoundError(LookupError):
    """Raised when keyed READ returns INVALID KEY (status 23)."""
    
    def __init__(self, customer_id: str):
        self.customer_id = customer_id
        self.file_status = "23"


@dataclass
class CustomerInquiryService:
    repository: object

    def inquire(self, customer_id: str) -> CustomerRecord:
        """
        Perform the verified CIINQ keyed READ.
        
        Preserves COBOL semantics:
        - OPEN INPUT CUST-FILE
        - READ CUST-FILE INVALID KEY (status 23)
        - CLOSE CUST-FILE
        """
        self.repository.open()
        try:
            record = self.repository.read(customer_id)
            if record is None:
                raise CustomerNotFoundError(customer_id)
            return record
        finally:
            self.repository.close()
```

**Key Features:**
- Preserves COBOL line numbers for traceability
- Implements INVALID KEY handling (status 23)
- Guarantees CLOSE even on exception (try/finally)
- Generated docstring explains COBOL correspondence

---

## Stage 4: Code Reviewer

### Input
Generated Python components from Stage 3

### Command
```bash
python3 -m agents.code_reviewer
```

### Review Checks
- ✅ Pydantic model structure and field validation
- ✅ Type checking and import statements
- ✅ Security best practices (no hardcoded secrets, etc.)
- ✅ COBOL semantics preservation (names, precision, behavior)
- ✅ Documentation completeness (docstrings, comments)
- ✅ Exception handling and error messages

### Output

**Decision:**
- **APPROVE** — Component meets quality standards, proceed to testing
- **REQUEST CHANGES** — Route feedback back to converter (up to max-retries)

**Output:** `output/reports/code_review_report.json`

```json
{
  "status": "APPROVE",
  "components_reviewed": [
    "CustomerRecord",
    "CustomerMasterRepository",
    "CustomerInquiryService"
  ],
  "findings": [],
  "timestamp": "2026-12-20T10:30:00Z"
}
```

---

## Stage 5: Testing Agent

### Input
Approved components and specification

### Command
```bash
python3 -m agents.testing_agent
```

### Test Generation
- **Unit tests** — Model validation, repository operations
- **Integration tests** — End-to-end inquiry workflow
- **Error handling** — INVALID KEY scenarios
- **State machine** — OPEN/READ/CLOSE sequences
- **Type validation** — Decimal precision, field types

### Output

**Test Results:** `output/reports/test_results.json`

```json
{
  "total_tests": 12,
  "passed": 12,
  "failed": 0,
  "skipped": 0,
  "coverage": 95.2,
  "timestamp": "2026-12-20T10:35:00Z"
}
```

**Validation Report:** `output/reports/validation_report.md`

```markdown
# CIINQ Modernization Validation Report

## Status: ✅ PASSED

### Component Summary
- CustomerRecord: 3 tests passed
- CustomerMasterRepository: 4 tests passed
- CustomerInquiryService: 5 tests passed

### Coverage: 95.2%

### Key Validations
✅ INVALID KEY handling (status 23)
✅ COBOL state machine preserved
✅ Field names compatible (alias support)
✅ Decimal precision maintained
✅ Exception handling complete
✅ Documentation comprehensive

### Traceability
- 10 COBOL source lines mapped
- 8 business rules verified
- 0 open questions
- 100% path coverage
```

---

## Running Pytest

After all stages complete, run pytest:

```bash
# Run all tests
pytest -q

# Run with coverage
pytest --cov=app --cov-report=html tests/

# Run specific test file
pytest -v tests/test_inquiry_component.py

# Run specific test
pytest -v tests/test_inquiry_component.py::test_invalid_key_handling
```

---

## Workflow Retry Logic (LangGraph)

If code review finds issues, the workflow routes back to the converter:

```
Converter → Code Reviewer
                │
                ├─ APPROVE → Testing Agent → Reports
                │
                └─ ISSUES → Converter (retry 1 of 3)
                               │
                               ├─ APPROVE → Testing Agent → Reports
                               │
                               └─ ISSUES → Converter (retry 2 of 3)
                                              │
                                              ├─ APPROVE → Testing Agent → Reports
                                              │
                                              └─ ISSUES → Converter (retry 3 of 3)
                                                             │
                                                             └─ Max retries exceeded (FAIL)
```

---

## Troubleshooting

### Analyzer finds no fields
```bash
# Verify COBOL source is valid
file input/CIINQ.cobol.txt

# Check for encoding issues
head -20 input/CIINQ.cobol.txt

# Run analyzer with verbose output
python3 -m agents.cobol_analyzer input/CIINQ.cobol.txt 2>&1 | head -50
```

### Specification validation fails
```bash
# Inspect spec content
python3 -c "
import yaml
with open('specs/customer_account_spec.yaml') as f:
    spec = yaml.safe_load(f)
    print('Program ID:', spec.get('program', {}).get('program_id'))
    print('Read-only:', spec.get('program', {}).get('read_only'))
"
```

### Python converter rejects spec
```bash
# Understand validation failures
python3 << 'EOF'
from agents.spec_generator import load_specification
from agents.python_converter import validate_spec_for_conversion

spec = load_specification('specs/customer_account_spec.yaml')
try:
    validate_spec_for_conversion(spec)
    print("✓ Spec valid for conversion")
except ValueError as e:
    print(f"✗ Error: {e}")
EOF
```

### Code review fails
```bash
# Check generated code syntax
python3 -m py_compile app/models/customer_models.py
python3 -m py_compile app/repositories/customer_repository.py
python3 -m py_compile app/services/inquiry_service.py

# Run linting
pylint app/models/customer_models.py
```

### Tests fail
```bash
# Run pytest with verbose output
pytest -vv tests/test_inquiry_component.py

# Debug with pdb
pytest -vv tests/test_inquiry_component.py::test_invalid_key_handling --pdb
```

---

## Key Design Principles

### 1. Deterministic Analysis
- **No external dependencies** — Pure COBOL parsing
- **Repeatable results** — Same input always produces same output
- **Facts only** — Never infers or guesses
- **JSON for composability** — Downstream tools consume and transform

### 2. Fact-Grounded Specification
- **Offline mode** — Conservative, verifiable from source alone
- **Online mode** — LLM inference with explicit evidence
- **Never silent hallucination** — Unknown patterns marked for review
- **Classification clarity** — Every rule labeled verified/inferred/unknown
- **Read-only verification** — Required for conversion

### 3. Verified Python Generation
- **Strict validation** — Rejects unsafe conversions
- **Traceability** — COBOL line numbers preserved in code
- **Semantic fidelity** — Python mirrors COBOL behavior
- **Production-ready** — Pydantic, error handling, state management
- **Composable** — Models, repository, service independently testable

### 4. Automated Code Review
- **Quality gates** — Enforces standards before testing
- **Security checks** — Detects common vulnerabilities
- **Semantic verification** — Ensures COBOL semantics preserved
- **Retry logic** — Routes feedback to converter for improvement

### 5. Comprehensive Testing
- **Unit + Integration** — Full coverage of components
- **State machine validation** — OPEN/READ/CLOSE verified
- **Error handling** — INVALID KEY and exceptions tested
- **Traceability** — COBOL source lines mapped to tests

---

## Project Status

✅ **Milestone 1** — Deterministic COBOL analyzer (complete)
✅ **Milestone 2** — Fact-grounded specification generator (complete)
✅ **Milestone 3** — Verified Python converter for CIINQ (complete)
✅ **Code Review** — Automated quality gates (complete)
✅ **Testing & Validation** — Comprehensive test generation (complete)
✅ **LangGraph Orchestration** — Workflow with retry logic (complete)

⏱️ **Deferred** — CPCI01 conversion (requires separate mutable operation validation)
⏱️ **Deferred** — Database integration and persistence
⏱️ **Deferred** — CIADD dialect support

---

## References

- [Project Documentation](PROJECT_DOCUMENTATION.md)
- [README](README.md)
- [Pydantic Models](agents/cobol_analyzer.py)
- [Spec Generator](agents/spec_generator.py)
- [Python Converter](agents/python_converter.py)
- [Code Reviewer](agents/code_reviewer.py)
- [Testing Agent](agents/testing_agent.py)
- [Main Workflow](main.py)
- [Test Suite](tests/)
