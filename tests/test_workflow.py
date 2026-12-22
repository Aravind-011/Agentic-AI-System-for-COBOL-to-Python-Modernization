from pathlib import Path
import shutil

from workflow.graph import _after_review, _after_testing, build_graph, run_workflow

ROOT = Path(__file__).parents[1]


def test_graph_runs_ciinq_end_to_end(tmp_path):
    # Copy the small project artifacts needed by the graph into an isolated project root.
    for directory in ("input", "output", "specs"):
        source = ROOT / directory
        target = tmp_path / directory
        target.mkdir(parents=True)
        if directory == "input":
            for path in source.glob("*.txt"):
                (target / path.name).write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        elif directory == "output":
            (target / "analysis").mkdir()
            for path in (ROOT / "output" / "analysis").glob("*.json"):
                (target / "analysis" / path.name).write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        else:
            (target / "customer_account_spec.yaml").write_text((ROOT / "specs/customer_account_spec.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "agents").mkdir()
    for path in (ROOT / "agents").glob("*.py"):
        (tmp_path / "agents" / path.name).write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "tests").mkdir()
    for path in (ROOT / "tests").glob("*.py"):
        (tmp_path / "tests" / path.name).write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    for package in ("config", "prompts", "workflow"):
        shutil.copytree(ROOT / package, tmp_path / package)
    result = run_workflow("input/CIINQ.cobol.txt", tmp_path, thread_id="test-thread")
    assert result["current_stage"] == "completed"
    assert result["validation_status"] == "COMPLETED"
    assert result["review_results"]["status"] == "APPROVED"
    assert (tmp_path / "output/reports/code_review_report.json").exists()


def test_review_routing_is_bounded():
    graph = build_graph()
    assert graph is not None


def test_review_and_testing_routing_stops_after_three_attempts():
    assert _after_review({"review_results": {"status": "REJECTED"}, "retry_count": 2, "max_retries": 3}) == "revise"
    assert _after_review({"review_results": {"status": "REJECTED"}, "retry_count": 3, "max_retries": 3}) == "final"
    assert _after_testing({"test_results": {"status": "FAILED"}, "retry_count": 2, "max_retries": 3}) == "revise"
    assert _after_testing({"test_results": {"status": "FAILED"}, "retry_count": 3, "max_retries": 3}) == "final"
