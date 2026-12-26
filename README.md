# DivingWorld Agent-Based Research Pipeline

Project: `dw_agent_based`. Current phase: **Phase 00 — Project Initialization**.

This independent project will research dive centers and dive spots through multiple agent sessions and persisted evidence. The objective is maintainable, testable, configurable, recoverable research that can be benchmarked across runtimes and models.

`dw_claude` follows a primarily code-driven research architecture. This alternative proposes stateful, isolated agent stages with deterministic validation at their boundaries. No files, code, configuration, or datasets have been copied from that project. This repository has no dependency on its checkout.

## Implementation status

Only the directory skeleton, design documentation, inert configuration examples, package metadata, and offline smoke tests exist. No research runtime, CLI command, production schema, storage, checkpoint system, model selection, or search integration is implemented. No benchmarks have been run and no performance targets have been achieved or verified.

## Mandatory principles

- Agent, model, search provider, and inference backend independence.
- Separation of concerns; isolated contexts for research stages.
- Persistent intermediate state and checkpoint-based execution and recovery.
- Evidence-based research; preserve original source URLs and provenance.
- Dynamically determine geography; no hardcoded research countries, regions, cities, or business names in production logic or prompts.
- Deterministic validation wherever practical; explicitly distinguish AI-generated decisions from programmatically verified facts.
- Prevent unsupported or fabricated results; unresolved claims remain unresolved.
- Reproducible benchmarks and configuration-driven execution.
- Secure credential management.
- No artificial global limits on total queries, tool calls, or research execution time. A performance target is not a forced timeout.
- Context-aware batching keeps individual operations within safe context budgets.
- No silent loss of research evidence.

## Intended technology stack

| Component | Initial choice / status |
|---|---|
| OS / shell | Windows / Windows PowerShell 5.1 |
| Language / tests | Python >=3.11 / pytest |
| Primary agent | Pi Coding Agent 1.12.0, integration planned |
| Alternative agent | OpenCode, future option |
| Inference | Ollama, replaceable |
| Search | Tavily, replaceable |
| Search extension | External pi-web-core 0.1.1 — DivingWorld Fixed |
| State / validation | JSON and JSONL / JSON Schema, planned |
| Version control | Local Git, default branch `main` |

These are intended technologies, not verified installations. The optimized extension is an external dependency: do not copy or modify its TypeScript source. No runtime or global settings are installed or changed by this skeleton.

## Repository structure

```text
dw_agent_based/
  README.md, AGENTS.md, .gitignore, pyproject.toml
  config/            # Inert examples and configuration guidance
  prompts/           # Responsibility placeholders; requests 1–4
  schemas/           # Documentation only; no production schemas
  src/dw_agent/      # Importable package and empty component namespaces
  benchmarks/       # Protocol, reference, scenarios, generated results
  runs/              # Future run-isolated artifacts
  tests/             # Offline skeleton smoke tests
  docs/              # Architecture, roadmap, ADRs, benchmark, status
```

## Getting started (skeleton only)

From Windows PowerShell 5.1, with Python >=3.11 installed:

```powershell
Set-Location E:\proj\dw_agent_based
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e '.[test]'
.\.venv\Scripts\python.exe -m pytest -q
```

Installation may require package-index access. Activation and changes to execution policy are unnecessary. If the Python launcher is unavailable, use your installed Python executable's full path. This creates only a local development environment; there is no research command to run.

Read [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md), [decisions](docs/DECISIONS.md), [benchmark protocol](docs/BENCHMARK.md), [status](docs/PROJECT_STATUS.md), and [development rules](AGENTS.md). Phase 01 requires explicit user approval.
