# DivingWorld Agent-Based Research Pipeline

Project: `dw_agent_based`. Current status: **Phase 00 — Project Initialization & Architecture completed and closed**. Roadmap: **v2.0**. Phase 01 is not started; runtime implementation is not approved.

This independent project will research dive centers and dive spots through an agent-owned plan, isolated sequential child sessions, and persisted evidence. The objective is maintainable, testable, configurable, recoverable research that can be benchmarked across runtimes and models.

`dw_claude` follows a primarily code-driven research architecture. This alternative proposes stateful, isolated agent tasks and batches with structural validation at their boundaries. No files, code, configuration, or datasets have been copied from that project. This repository has no dependency on its checkout.

## Implementation status

Only the directory skeleton, design documentation, inert configuration examples, package metadata, and offline smoke tests exist. No research runtime, CLI command, production schema, storage, checkpoint system, model selection, or search integration is implemented. No benchmarks have been run and no performance targets have been achieved or verified.

## Mandatory principles

- Agent, model, search provider, and inference backend independence.
- Separation of concerns; isolated contexts for research stages.
- Persistent intermediate state and checkpoint-based execution and recovery.
- Evidence-based research; preserve original source URLs and provenance.
- Dynamically determine geography; no hardcoded research countries, regions, cities, or business names in production logic or prompts.
- Domain-independent structural validation wherever practical; agents own semantic decisions, with factual support assessed separately from structural validity.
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

Read [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md), [decisions](docs/DECISIONS.md), [benchmark protocol](docs/BENCHMARK.md), [status](docs/PROJECT_STATUS.md), and [development rules](AGENTS.md). Runtime audit and every implementation/PoC gate require explicit user approval.

## Sequential Muse proposal

The first proposed PoC uses only `muse-glimmer-1.5:30b-dw-32k`, thinking `medium`. This is an experiment focus, not a benchmark winner. Earlier candidate models remain documented; no additional model is selected or downloaded.

The main agent owns planning, task decomposition, delegation, semantic decisions and review. A child handles one bounded task/batch, saves artifacts, and returns a compact completion manifest. Only one LLM generation may be active at a time; the parent waits. Model-weight reuse is possible only if verified. Four Tavily HTTP workers are a separate proposed tool setting, not four inference sessions.

Python is a domain-independent execution/file layer: load agent-authored manifests and prompts, launch/wait for sessions, validate structure and safe artifact references, stage writes and publish checkpoints. It must not choose geography, generate queries, classify websites, deduplicate businesses, select evidence semantically, or rewrite research data. Agent decisions reside in future versioned prompts.

The hierarchy is Request → Step → Agent Task → Agent Batch. STEP05 now has five inert task placeholders. Raw evidence stays outside the parent context; the parent receives artifact references and compact status, never full child transcripts, private reasoning or raw web payloads. Parent sessions also need persisted checkpoints and fresh contexts when necessary.

Native Pi subagent support is **unknown**. A later approved audit must verify it; the fallback is independent Pi sessions driven by an agent-authored task manifest and a thin Python launcher. No extension installation is authorized.

See [proposed artifact contracts](docs/ARTIFACT_CONTRACTS.md), [future runtime verification plan](docs/RUNTIME_VERIFICATION_PLAN.md), and [revision validation](docs/VALIDATION_MUSE.md). None is a working runtime or production schema.
