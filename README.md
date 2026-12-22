# Customer Account Modernization

This project is a COBOL-to-Python modernization proof of concept. Milestone 1 is a deterministic COBOL analyzer. Milestone 2 generates and validates a fact-grounded YAML specification. Milestone 3 converts verified behavior from that specification into readable Python. CIINQ and CIADD have executable conversions for verified behavior; unresolved source behavior remains explicit. The analyzer and original COBOL files are not replaced.

The project generates Python, not Java. There is no Java converter in the current implementation.

Online mode uses OpenAI GPT-4o-mini through LangChain; offline mode remains deterministic and requires no API key.

## Installation and configuration

```bash
python3 -m pip install -r requirements.txt
cp .env.example .env
export OPENAI_API_KEY="your-key"   # required only for online mode
```

`config/llm_config.py` reads `OPENAI_API_KEY` and `OPENAI_MODEL`. The CLI reads the retry limit from `MODERNIZATION_MAX_RETRIES`. API keys are never written to logs or source files.

The configuration code is intentionally small: `create_llm()` reads the API key with `os.getenv()`, raises a clear error when it is missing, and creates `ChatOpenAI` with model `gpt-4o-mini` and temperature `0`.

```bash
python3 -m agents.cobol_analyzer input/CIINQ.cobol.txt --output output/analysis/CIINQ.json
python3 -m agents.cobol_analyzer input/CPCI01.cobol.txt --output output/analysis/CPCI01.json
python3 -m agents.spec_generator --offline
python3 -m agents.python_converter
python3 -m agents.code_reviewer
python3 -m agents.testing_agent
pytest -q
```

## Run the LangGraph workflow

```bash
python3 main.py --input input/CIINQ.cobol.txt
python3 main.py --input input/CIINQ.cobol.txt --offline
```

The default is the offline deterministic mode. To invoke the five actual LangChain agents, install the requirements, set `OPENAI_API_KEY`, and run:

```bash
python3 main.py --input input/CIINQ.cobol.txt --agent-mode langchain
```

For a verbose online run with the maximum three repair attempts:

```bash
python3 main.py --input input/CIINQ.cobol.txt --agent-mode langchain --max-retries 3 --verbose
```

The five agent instances are created explicitly in `agents/langchain_agents.py` by `create_cobol_analyzer_agent`, `create_specification_generator_agent`, `create_python_converter_agent`, `create_code_reviewer_agent`, and `create_testing_validation_agent`. Each calls LangChain's `create_agent(model=..., tools=..., system_prompt=..., response_format=...)`. `workflow/graph.py` invokes those bundles when `agent_mode=langchain`; deterministic parsing, syntax checks, review checks, and pytest remain tools rather than LLM guesses.

```mermaid
flowchart TD
    S[Shared ModernizationState] --> A[Agent 1: COBOL Analyzer]
    A -->|analysis JSON facts| G[Agent 2: Specification Generator]
    G -->|validated YAML| C[Agent 3: Python Converter]
    C -->|generated Python| R[Agent 4: Code Reviewer]
    R -->|APPROVED or retry| T[Agent 5: Testing and Validation]
    T -->|PASSED or retry| F[Final validation]
    R -. rejected .-> C
    T -. failed .-> C
    A --- P[Deterministic COBOL parser tool]
    C --- Y[Deterministic code generator tool]
    R --- Q[Deterministic review tool]
    T --- X[Deterministic pytest tool]
```

Review and test failures route back to the converter only up to the configured retry limit. The graph uses a thread ID with an in-memory checkpoint saver for resumable state during the process.

Generated reports are written to `output/reports/`:

- `code_review_report.json`
- `test_results.json`
- `validation_report.md`

Missing business semantics are marked unknown or require clarification. The test suite mocks model responses and verifies that every agent invokes its deterministic tool; it does not make network calls.

Online LLM calls occur in the specification path (`SpecificationGeneratorAgent.generate`), the LangChain agent factories used by the converter/reviewer/testing nodes, and their typed `AgentBundle.invoke` boundary. If an API key, dependency, model call, or structured response fails, the workflow raises a clear error; it does not silently switch to offline mode.

CIADD conversion is available for verified rules. Its AI integration contract and nonstandard email-format expression remain explicit clarification requirements, so the generated module requires those inputs rather than guessing them.

## Beginner-friendly project map

```text
input/                  Original COBOL and copybook files
agents/
  cobol_analyzer.py     Deterministic COBOL parsing
  spec_generator.py     Pydantic YAML specification generation
  python_converter.py   Verified Python conversion and traceable outline fallback
  code_reviewer.py      Deterministic and LLM-assisted review
  testing_agent.py      Test planning and real pytest execution
  langchain_agents.py   Simple LangChain tools and create_agent() factories
config/
  llm_config.py         Small OpenAI ChatOpenAI configuration helper
prompts/                System prompts for the LLM agents
workflow/
  state.py              Shared values passed through LangGraph
  graph.py              Nodes, edges, retry routing, and checkpointing
output/                 Generated analysis, Python code, and reports
specs/                  Validated YAML specifications
tests/                  Automated unit and workflow tests
main.py                 Command-line entry point
```

The complete flow is: COBOL source → analyzer JSON → YAML specification → generated Python → review report → executed pytest results. No Java output is currently produced.
