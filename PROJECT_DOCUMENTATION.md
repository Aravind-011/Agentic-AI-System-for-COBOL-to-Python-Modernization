# Customer Account Modernization Project Documentation

## Status

- Milestone 1: deterministic COBOL source loading and analysis — complete.
- Milestone 2: Pydantic specification generation and YAML output — complete.
- Python conversion, LangGraph orchestration, and CIINQ review/testing — complete for the verified POC path.
- CIADD conversion and database integration — deferred.

## Milestone 1

`agents/cobol_analyzer.py` reads `CIINQ.cobol.txt` and `CPCI01.cobol.txt` without an LLM. It extracts divisions, fields, PIC clauses, 88-level conditions, paragraphs, statements, file operations, copybooks, I/O references, and error-handling patterns into Pydantic models. The JSON reports are saved under `output/analysis/`.

## Milestone 2

`agents/spec_generator.py` consumes only those JSON reports. It produces an `AgentSpecification` containing program information, fields, PIC clauses, dependencies, operations, conditions, business rules, conversion requirements, and testing requirements. Online generation uses LangChain and `ChatOpenAI` structured output. `--offline` creates a conservative fact-only specification for local work without an API key.

Business rules are classified as `verified`, `inferred`, or `unknown`. Missing semantics are placed in `open_questions` and are not silently invented.

## Structure

```text
agents/cobol_analyzer.py       Milestone 1 analyzer
agents/spec_generator.py       Milestone 2 specification agent
input/                         Original COBOL sources
output/analysis/               Analyzer JSON reports
specs/                         Generated YAML specification
tests/                         Pytest coverage for both milestones
```
