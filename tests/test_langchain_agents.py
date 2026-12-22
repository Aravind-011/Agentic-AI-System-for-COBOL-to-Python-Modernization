import json
from pathlib import Path

from langchain.agents import create_agent
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from agents.code_reviewer import CodeReviewReport
from agents.cobol_analyzer import CobolAnalysis
from agents.langchain_agents import (
    AgentInvocationError,
    ConverterAgentOutput,
    GeneratedFile,
    TestingAgentOutput as AgentTestPlan,
    create_all_agents,
)
from agents.spec_generator import AgentSpecification, load_specification


ROOT = Path(__file__).parents[1]


def _response_for(name, tool_result):
    if name == "cobol_analyzer":
        return CobolAnalysis.model_validate_json(tool_result)
    if name == "specification_generator":
        return load_specification(ROOT / "specs/customer_account_spec.yaml")
    if name == "python_converter":
        return ConverterAgentOutput(
            generated_files=[],
            files=[GeneratedFile(path="customer_models.py", content="# mocked LLM output\n")],
        )
    if name == "code_reviewer":
        return CodeReviewReport(status="APPROVED", specification="customer_account_spec.yaml",
                                reviewed_files=[], findings=[], summary="mocked review")
    return AgentTestPlan(test_cases=[])


class MockAgent:
    def __init__(self, name, tools):
        self.name = name
        self.tools = tools
        self.invocations = 0
        self.tool_invocations = 0

    def invoke(self, request):
        self.invocations += 1
        payload = json.loads(request["messages"][0]["content"])
        if self.name == "cobol_analyzer":
            result = self.tools[0].invoke({"source_path": str(ROOT / "input/CIINQ.cobol.txt")})
        elif self.name == "specification_generator":
            result = self.tools[0].invoke({"analysis_paths": [str(ROOT / "output/analysis/CIINQ.json")]})
        elif self.name == "python_converter":
            result = self.tools[0].invoke({
                "specification_path": str(ROOT / "specs/customer_account_spec.yaml"),
                "output_dir": str(ROOT / "output/python"),
            })
        elif self.name == "code_reviewer":
            result = self.tools[0].invoke({
                "specification_path": str(ROOT / "specs/customer_account_spec.yaml"),
                "generated_dir": str(ROOT / "output/python"),
            })
        else:
            result = self.tools[0].invoke({
                "project_root": str(ROOT),
                "specification_path": str(ROOT / "specs/customer_account_spec.yaml"),
            })
        self.tool_invocations += 1
        return {"structured_response": _response_for(self.name, result)}


def test_all_factories_use_create_agent_and_have_distinct_prompts():
    created = []

    def factory(*, model, tools, system_prompt, response_format):
        assert model is not None
        assert tools
        assert system_prompt
        assert response_format is not None
        name = next(key for key, value in __import__("agents.langchain_agents", fromlist=["SYSTEM_PROMPTS"]).SYSTEM_PROMPTS.items()
                    if value == system_prompt)
        mock = MockAgent(name, tools)
        created.append(mock)
        return mock

    agents = create_all_agents(model_factory=lambda name: object(), create_agent_fn=factory)

    assert set(agents) == {"cobol_analyzer", "specification_generator", "python_converter", "code_reviewer", "testing_validation"}
    assert len({agent.system_prompt for agent in agents.values()}) == 5
    assert len(created) == 5


def test_each_agent_invokes_model_and_deterministic_tool():
    agents = create_all_agents(model_factory=lambda name: object(), create_agent_fn=lambda **kwargs: MockAgent(
        next(key for key, value in __import__("agents.langchain_agents", fromlist=["SYSTEM_PROMPTS"]).SYSTEM_PROMPTS.items()
             if value == kwargs["system_prompt"]), kwargs["tools"]))

    payloads = {
        "cobol_analyzer": {"source_path": "input/CIINQ.cobol.txt"},
        "specification_generator": {"analysis_paths": ["output/analysis/CIINQ.json"]},
        "python_converter": {"specification_path": "specs/customer_account_spec.yaml"},
        "code_reviewer": {"specification_path": "specs/customer_account_spec.yaml"},
        "testing_validation": {"specification_path": "specs/customer_account_spec.yaml"},
    }
    for name, bundle in agents.items():
        result = bundle.invoke(payloads[name])
        assert result is not None
        assert bundle.agent.invocations == 1
        assert bundle.agent.tool_invocations == 1


def test_agent_invocation_errors_are_wrapped():
    class Broken:
        def invoke(self, _request):
            raise ValueError("model unavailable")

    bundle = create_all_agents(model_factory=lambda name: object(), create_agent_fn=lambda **kwargs: Broken())["cobol_analyzer"]
    try:
        bundle.invoke({"source_path": "missing.cobol"})
    except AgentInvocationError as exc:
        assert "cobol_analyzer invocation failed" in str(exc)
    else:
        raise AssertionError("expected AgentInvocationError")


def test_current_langchain_create_agent_api_instantiates_real_harness():
    bundle = create_all_agents(
        model_factory=lambda _name: FakeListChatModel(responses=["{}"]),
        create_agent_fn=create_agent,
    )
    assert all(type(bundle_item.agent).__name__ == "CompiledStateGraph" for bundle_item in bundle.values())
