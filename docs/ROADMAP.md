# Development roadmap v2.0

Phase 00 and a documentation/skeleton-only Muse revision are delivered; no runtime audit or implementation is included. Every subsequent phase requires explicit user approval; dependencies do not grant approval. No later-phase implementation is bundled with initialization.

## Phase 00 — Project Initialization & Architecture

- Status: **Completed and closed**. INIT01–INIT11 are complete; Phase 01 is not started.
- Objective: Independent architectural foundation and documented skeleton.
- Expected deliverables: Repository, placeholders, examples, smoke tests.
- Dependencies: Task authorization.
- Acceptance criteria: Required files and offline checks pass; no research implementation.

## Phase 01 — Runtime Configuration

- Objective: Verify local runtime, extension and model configuration without architectural coupling.
- Expected deliverables: Documented runtime capabilities, context verification and secure local configuration procedure.
- Dependencies: Phase 00 and explicit Phase 01 approval.
- Acceptance criteria: Actual Muse settings verified first; other candidates deferred; credentials stay local; no unsupported production claims.

## Phase 02 — Multi-Step Prompt Engineering

- Objective: Define isolated research stage contracts and prompts.
- Expected deliverables: Approved STEP01–STEP06 prompts, SP01–SP10 definitions, artifact contract proposals.
- Dependencies: Phase 01 and explicit approval.
- Acceptance criteria: Prompts transfer structured evidence, use dynamic geography and meet verified context budgets.

## Phase 03 — Manual PoC

- Objective: Manually exercise staged research before orchestration.
- Expected deliverables: Traceable manual runs, persisted artifacts, failure and recovery observations.
- Dependencies: Phase 02 and explicit approval for live work.
- Acceptance criteria: End-to-end manual Request 1 with evidence provenance and documented unresolved cases.

## Phase 04 — Model Benchmark

- Objective: First compare sequential versus completed monolithic Muse runs; consider other candidates only under separate later authorization.
- Expected deliverables: Versioned scenarios/reference protocol, model results, context and URL accuracy reports.
- Dependencies: Phase 03; supplied reference data; explicit approval.
- Acceptance criteria: Comparable runs with verified settings, transparent missing results and no premature winner.

## Phase 05 — Pipeline Orchestrator

- Objective: Automate approved stage boundaries.
- Expected deliverables: Runtime abstraction, orchestration, storage, checkpoints, validators, CLI and tests.
- Dependencies: Phase 04 and explicit implementation approval.
- Acceptance criteria: Automated runs and interruption/recovery tests preserve evidence and consistent state.

## Phase 06 — Research Optimization

- Objective: Improve measured performance without losing evidence.
- Expected deliverables: Context-aware batching, incremental checkpoints and measured optimization reports.
- Dependencies: Phase 05 and benchmark baseline; explicit approval.
- Acceptance criteria: Before/after measurements include quality, API cost, timing and compaction; no global research caps.

## Phase 07 — Full Research Pipeline

- Objective: Support all four research requests.
- Expected deliverables: Request 2–4 workflows, validated outputs and regression coverage.
- Dependencies: Phase 06 and approved request contracts; explicit approval.
- Acceptance criteria: All requests demonstrate supported evidence, recovery and structured outputs.

## Phase 08 — Architecture Comparison

- Objective: Compare the independent architectures fairly.
- Expected deliverables: Reproducible comparison report against separately supplied baseline results.
- Dependencies: Phase 07; authorized baseline measurements; explicit approval.
- Acceptance criteria: Matched scenarios/configurations and transparent quality/cost tradeoffs without changing dw_claude.

## Muse-specific approval gates within the roadmap

These gates refine the original phases without authorizing runtime work. The architecture revision is complete at the documentation level only. Every future gate requires explicit approval; earlier phase numbering does not waive it. The original multi-model benchmark plan is deferred, not deleted.

G2–G4 are isolated experimental scaffolding within the PoC track, not delivery of the production Phase 05 orchestrator. Any minimal experimental launcher/checkpoint tooling needs its own explicit gate approval; reusable production infrastructure remains a later deliverable. This distinction resolves the original roadmap's benchmark-before-production-orchestration dependency.

| Gate | Objective / deliverables | Dependency | Acceptance criteria |
|---|---|---|---|
| G1 — Read-only audit | Runtime/configuration evidence and offline native-delegation capability report | Approval; preserve running Muse baseline | Installed version/capabilities and mapping recorded; no inference, installs, shared-setting changes or fabricated API claims |
| G2 — Synthetic sequential sessions | Two Muse medium child sessions with synthetic file artifacts and compact manifests | Approved G1 findings and explicit G2 approval | Independent contexts; parent waits; zero concurrent generations; no raw transcript return; safe structural checks and restart/failure demonstrations |
| G3 — Recorded STEP05 PoC | Atomic tasks on isolated supplied recorded evidence | G2; approved versioned prompts/contracts; authorized evidence and PoC scope | 05.01–05.05 preserve provenance and unresolved reasons; no unintended live calls; STEP06 output not generated by STEP05 |
| G4 — Full Request 1 PoC | Approved six-stage live multi-step run | G3; supplied search-pattern definitions; explicit live-search approval | Dynamic geography, relevant-context batches, append-only evidence and structurally committed artifacts; unresolved cases explicit |
| G5 — Matched Muse benchmark | Compare completed monolithic baseline with sequential architecture | G4; supplied complete baseline and reference; benchmark approval | Hold model/provider/settings/scenario constant where possible; report wall time, quality, context, tools, RAM/VRAM, recovery and overhead |
| G6 — Measured optimization | Optimize after reviewing G5 | G5 and explicit approval | Measured quality/cost/latency tradeoffs; no global research caps or unapproved model/extension changes |

G2 must include simulated failure/restart, malformed JSON, oversized results, unresolved candidates, compact-parent-output inspection and request traces proving no overlapping inference. The current change does not implement these tests or launch any session. See [runtime verification plan](RUNTIME_VERIFICATION_PLAN.md).
