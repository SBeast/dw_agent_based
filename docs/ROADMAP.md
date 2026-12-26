# Development roadmap

Only Phase 00 is delivered. Every subsequent phase requires explicit user approval; dependencies do not grant approval. No later-phase implementation is bundled with initialization.

## Phase 00 — Project Initialization

- Objective: Independent documented skeleton.
- Expected deliverables: Repository, placeholders, examples, smoke tests.
- Dependencies: Task authorization.
- Acceptance criteria: Required files and offline checks pass; no research implementation.

## Phase 01 — Runtime Configuration

- Objective: Verify local runtime, extension and model configuration without architectural coupling.
- Expected deliverables: Documented runtime capabilities, context verification and secure local configuration procedure.
- Dependencies: Phase 00 and explicit Phase 01 approval.
- Acceptance criteria: Per-model actual settings verified; credentials stay local; no unsupported production claims.

## Phase 02 — Multi-Step Prompt Engineering

- Objective: Define isolated research stage contracts and prompts.
- Expected deliverables: Approved STEP01–STEP06 prompts, SP01–SP07 definitions, artifact contract proposals.
- Dependencies: Phase 01 and explicit approval.
- Acceptance criteria: Prompts transfer structured evidence, use dynamic geography and meet verified context budgets.

## Phase 03 — Manual PoC

- Objective: Manually exercise staged research before orchestration.
- Expected deliverables: Traceable manual runs, persisted artifacts, failure and recovery observations.
- Dependencies: Phase 02 and explicit approval for live work.
- Acceptance criteria: End-to-end manual Request 1 with evidence provenance and documented unresolved cases.

## Phase 04 — Model Benchmark

- Objective: Evaluate all candidates with reproducible measurements.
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
