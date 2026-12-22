from pathlib import Path
import yaml
from agents.spec_generator import AgentSpecification, SpecificationGeneratorAgent, load_analysis_json, load_specification, save_specification

ROOT = Path(__file__).parents[1]

def analyses():
    return [load_analysis_json(ROOT / "output/analysis/CIINQ.json"), load_analysis_json(ROOT / "output/analysis/CPCI01.json")]

def test_existing_analysis_reports_load():
    result = analyses()
    assert result[0].program_id == "CIINQ"
    assert any(f.name == "CM-CUSTOMER-ID" for f in result[1].fields)

def test_offline_spec_has_required_sections_and_unknowns():
    spec = SpecificationGeneratorAgent().generate(analyses(), offline=True)
    assert isinstance(spec, AgentSpecification)
    assert spec.program.program_id == "CIINQ"
    assert any(f.name == "CM-CUSTOMER-ID" and f.pic_clause == "9(10)" for f in spec.data_structures)
    assert any(d.name == "CPCI01" for d in spec.copybook_dependencies)
    assert any(r.classification == "unknown" and r.requires_clarification for r in spec.business_rules)
    assert spec.program.read_only is True
    assert spec.python_conversion_requirements.preserve_read_only_behavior is True
    assert any(r.rule_id == "BR-003" and r.classification == "verified" for r in spec.business_rules)
    assert any(r.rule_id == "BR-004" and r.classification == "unknown" for r in spec.business_rules)

def test_save_and_reload_yaml(tmp_path):
    path = save_specification(SpecificationGeneratorAgent().generate(analyses(), offline=True), tmp_path / "spec.yaml")
    raw = yaml.safe_load(path.read_text())
    assert raw["program"]["program_id"] == "CIINQ"
    assert load_specification(path).program.program_id == "CIINQ"

def test_online_path_requires_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    try:
        SpecificationGeneratorAgent().generate(analyses())
    except RuntimeError as exc:
        assert "OPENAI_API_KEY is not set" in str(exc)
    else:
        raise AssertionError("Expected missing API key")

def test_langchain_structured_output_path():
    expected = SpecificationGeneratorAgent().generate(analyses(), offline=True)
    class Structured:
        def invoke(self, messages):
            assert "Analyzer JSON facts" in messages[1].content
            return expected
    class FakeLLM:
        def with_structured_output(self, schema, method=None):
            assert schema is AgentSpecification
            return Structured()
    result = SpecificationGeneratorAgent(llm=FakeLLM()).generate(analyses())
    assert result.metadata.generation_mode == "openai_langchain"


def test_ciadd_spec_preserves_mutable_operations_and_unknowns():
    from agents.spec_generator import _offline_spec
    ciadd = load_analysis_json(ROOT / "output/analysis/CIADD.json")
    cpci01 = load_analysis_json(ROOT / "output/analysis/CPCI01.json")
    spec = _offline_spec([ciadd, cpci01])
    assert spec.program.program_id == "CIADD"
    assert spec.program.read_only is False
    assert any(operation.operation == "WRITE" and operation.source_line == 412 for operation in spec.file_operations)
    assert any(rule.classification == "unknown" and rule.requires_clarification for rule in spec.business_rules)
