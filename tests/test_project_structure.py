"""Offline skeleton contract checks; no research or runtime integrations."""
from pathlib import Path
import importlib
import json
import tomllib

import pytest

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md", "AGENTS.md", ".gitignore", "pyproject.toml",
    "config/README.md", "config/models.example.json", "config/agents.example.json",
    "config/pipeline.example.json", "prompts/README.md", "schemas/README.md",
    "benchmarks/README.md", "docs/ARCHITECTURE.md", "docs/ROADMAP.md",
    "docs/DECISIONS.md", "docs/BENCHMARK.md", "docs/PROJECT_STATUS.md",
    "prompts/request_1/step_01_geography.md", "prompts/request_1/step_02_discovery.md",
    "prompts/request_1/step_03_directories.md", "prompts/request_1/step_04_coverage.md",
    "prompts/request_1/step_05_url_resolution.md", "prompts/request_1/step_06_consolidation.md",
    "src/dw_agent/__init__.py", "src/dw_agent/agents/__init__.py",
    "src/dw_agent/pipeline/__init__.py", "src/dw_agent/storage/__init__.py",
    "src/dw_agent/validation/__init__.py", "src/dw_agent/cli/__init__.py",
    "tests/test_project_structure.py",
]
REQUIRED_DIRECTORIES = [
    "prompts/request_2", "prompts/request_3", "prompts/request_4",
    "benchmarks/reference", "benchmarks/scenarios", "benchmarks/results", "runs",
]

@pytest.mark.parametrize("relative", REQUIRED_FILES)
def test_required_file(relative):
    assert (ROOT / relative).is_file()
    assert (ROOT / relative).stat().st_size > 0

@pytest.mark.parametrize("relative", REQUIRED_DIRECTORIES)
def test_reserved_directory(relative):
    assert (ROOT / relative).is_dir()
    assert (ROOT / relative / ".gitkeep").is_file()

@pytest.mark.parametrize("name", ["models", "agents", "pipeline", "muse_poc"])
def test_example_json_is_object(name):
    data = json.loads((ROOT / "config" / f"{name}.example.json").read_text(encoding="utf-8"))
    assert isinstance(data, dict)

def test_package_metadata():
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert data["project"]["name"] == "dw-agent-based"
    assert data["project"]["requires-python"] == ">=3.11"
    assert data["project"]["dependencies"] == []
    assert data["build-system"]["build-backend"] == "setuptools.build_meta"
    assert "scripts" not in data["project"]

@pytest.mark.parametrize("module", ["dw_agent", "dw_agent.agents", "dw_agent.pipeline",
                                    "dw_agent.storage", "dw_agent.validation", "dw_agent.cli"])
def test_package_import(module):
    imported = importlib.import_module(module)
    assert Path(imported.__file__).resolve().is_relative_to(ROOT / "src")

def test_prompt_files_are_placeholders():
    paths = sorted((ROOT / "prompts/request_1").rglob("*.md"))
    assert len(paths) == 11
    for path in paths:
        text = path.read_text(encoding="utf-8")
        assert "PLACEHOLDER — NOT AN EXECUTABLE RESEARCH PROMPT" in text
        assert "not implemented" in text

def test_no_winning_model_or_production_configuration():
    data = json.loads((ROOT / "config/models.example.json").read_text(encoding="utf-8"))
    assert data["selected_model"] is None
    assert data["verification_required_per_model"] is True
    assert len(data["candidates"]) == 7
    assert len({candidate["id"] for candidate in data["candidates"]}) == 7
