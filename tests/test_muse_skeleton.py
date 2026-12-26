"""Documentation/example consistency checks, not runtime or PoC tests."""
from pathlib import Path
import ast
import json
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]

def example(name):
    return json.loads((ROOT / "config" / f"{name}.example.json").read_text(encoding="utf-8"))

def test_task_manifest_references_cover_five_reserved_tasks():
    pipeline = example("pipeline")
    stages = pipeline["requests"][0]["stages"]
    assert [stage["id"] for stage in stages] == [f"STEP{i:02d}" for i in range(1, 7)]
    tasks = stages[4]["tasks"]
    assert [task["id"] for task in tasks] == [f"STEP05.{i:02d}" for i in range(1, 6)]
    for task in tasks:
        path = (ROOT / task["placeholder"]).resolve()
        assert path.is_relative_to(ROOT / "prompts/request_1/step_05")
        assert path.is_file()
        assert task["id"] in path.read_text(encoding="utf-8")
    for stage in stages:
        assert (ROOT / stage["placeholder"]).is_file()

def test_http_workers_are_separate_from_llm_concurrency():
    agents = example("agents")
    pipeline = example("pipeline")
    assert agents["delegation"]["native_support"] == "unknown"
    for delegation in (agents["delegation"], pipeline["delegation"]):
        assert delegation["max_active_llm_generations"] == 1
        assert delegation["parent_waits"] is True
    assert agents["search"]["proposed_http_workers"] == 4
    assert pipeline["semantic_owner"] == "agent"
    assert pipeline["global_research_limits"] is None

def test_muse_experiment_does_not_select_production_winner():
    muse = example("muse_poc")
    assert muse["model"] == "muse-glimmer-1.5:30b-dw-32k"
    assert muse["thinking"] == "medium"
    assert muse["benchmark_winner"] is False
    assert muse["implemented"] is False
    assert muse["runtime_verification_required"] is True
    assert muse["global_research_limits"] is None
    assert example("models")["selected_model"] is None

def test_proposed_artifacts_use_shards_and_preserve_final_output_boundary():
    pipeline = example("pipeline")
    assert pipeline["run_directory_pattern"] == "runs/{run_id}/request_1"
    assert "evidence/index.json" in pipeline["planned_artifacts"]
    assert "evidence/{step}/{task}/{batch}.jsonl" in pipeline["planned_artifacts"]
    assert "response_1.json" in pipeline["planned_artifacts"]
    assert "evidence.jsonl" not in pipeline["planned_artifacts"]

@pytest.mark.parametrize("name", ["ARTIFACT_CONTRACTS.md", "RUNTIME_VERIFICATION_PLAN.md"])
def test_new_design_documents_exist(name):
    assert (ROOT / "docs" / name).is_file()

def test_package_remains_docstring_only():
    for path in (ROOT / "src").rglob("*.py"):
        body = ast.parse(path.read_text(encoding="utf-8")).body
        assert all(isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
                   and isinstance(node.value.value, str) for node in body)

def test_relative_document_links_resolve():
    for path in ROOT.rglob("*.md"):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if not target.startswith(("http:", "https:", "#")):
                assert (path.parent / target.split("#")[0]).exists(), f"{path}: {target}"
