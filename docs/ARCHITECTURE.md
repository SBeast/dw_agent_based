# Proposed architecture — sequential agent-owned research

**Documentation/skeleton design only. No runtime, launcher, subagent, schema, checkpoint or research implementation is approved or delivered.** This revision refines Phase 00 using the user-supplied Muse handoff v1.0 (2026-12-26). Reported observations are not independently verified measurements.

## Principles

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

## Ownership and superseded interpretation

The main agent owns research planning, decomposition, delegation, semantic decisions and review. A child owns one bounded task or batch and persists its output before completing. Future research decisions live in versioned prompts, not Python business logic.

Python is a domain-independent file and execution layer only: load prompts; check/pass files; launch/wait for sessions; validate JSON, future schemas and manifest references; enforce safe paths; stage writes; publish checkpoints; record status/time/errors; relay structural errors. It must not classify websites, generate queries, deduplicate businesses, choose geographic scope, select evidence semantically, or alter research data. It can copy bytes unchanged and verify structural references without deciding what evidence is relevant.

**Superseded design interpretation:** earlier orchestration/validation wording that could assign planning, business deduplication, geographic calculations or semantic evidence selection to Python is replaced by this ownership boundary (ADR-012). No implemented hybrid business logic existed to remove. Programmatic structural checks do not prove factual correctness. Request 2 owns detailed business verification and exact distance checks; its future method is open and must respect this boundary.

## Proposed components

| Component | Responsibility and owner |
|---|---|
| Pipeline Orchestrator | Main agent plans/decomposes/reviews; thin `pipeline/` execution layer follows agent-authored manifests |
| Agent Runtime Adapter | Domain-independent session launch/wait, capability mapping, isolation and compact return transport; `agents/` |
| Model Configuration | Explicit experimental settings; Muse-only first PoC, replaceable model/backend; `config/` |
| Research Prompt Registry | Versioned agent-owned research decisions, roles, tasks and batch contracts; `prompts/` |
| Persistent Research State | Agent-authored progress and continuation records, structurally stored by execution layer; `storage/` |
| Evidence Store | Append-only raw observations, original URLs, queries, provenance; compact indexes reference shards |
| Candidate Registry | Agent-authored identities, aliases, URL decisions, possible duplicates and unresolved reasons |
| Geographic Coverage Tracking | Agent-selected dynamic scope, gaps and semantic coverage decisions |
| Deterministic Validation | JSON/schema, safe paths, artifact existence, stable/reference IDs and checkpoint structure only; `validation/` |
| Checkpoint and Recovery | Structurally publish complete attempts; restart from last committed checkpoint without semantic rewriting |
| Benchmark Framework | Isolated scenarios and measurements; later evidence adjudication follows approved evaluation policy |
| Structured Logging | Status, timing, errors and run/task/batch/attempt IDs; redact secrets; no parent transcript dump |
| CLI | Future input/configuration and launch/resume entry points; no command implemented |

## Proposed system diagram

```mermaid
flowchart TD
  U[Request and configuration] --> P[Python launcher - domain independent]
  P --> M[Main agent - plans and reviews]
  PR[Versioned role and task prompts] --> M
  M --> T[Agent-authored task manifest]
  T --> P
  P --> C[One isolated child session - Muse medium]
  C --> E[Append-only raw evidence shards]
  C --> S[Staged candidate and continuation artifacts]
  E --> V[Python structural checks]
  S --> V
  V --> K[Committed checkpoint and compact manifest]
  K --> M
  M --> N[Next task or fresh parent session]
  N --> T
  C --> W[Search tool - four HTTP workers proposed]
  W --> E
  R[Runtime adapter - native capability unknown] --- P
  I[Ollama and replaceable inference backend] --- C
  I --- M
  B[Benchmark measurements] --- P
  Note[One active LLM generation - parent waits] --- M
  Note --- C
```

## Sequential runtime abstraction

Use one active LLM generation at a time. Parent delegation must block or pause generation until the child finishes; all completion/review generation happens afterward. Each child has independent messages and task/batch context. Loaded model weights may be reused only if the backend supports it; neither reuse nor parallel inference is assumed. Four Tavily HTTP workers are the initial proposed search-tool concurrency and do not imply concurrent LLM sessions.

Pi 1.12.0 and installed extensions must later be audited for native delegation, isolated sessions, tool access, model selection, blocking behavior and compact returns. These capabilities are unknown. If native support is unavailable, independent Pi sessions consume agent-authored task manifests via a thin Python launcher; Python must not invent the research workflow. No extension install is approved. OpenCode and other models/providers remain future replaceable alternatives.

Initial PoC proposal: `muse-glimmer-1.5:30b-dw-32k`, thinking `medium`. Muse is the strongest candidate reported so far, not a proven benchmark winner. Preserve the existing reportedly running Muse baseline, shared settings, `dw_claude` and external optimized pi-web-core unchanged.

## Hierarchy and Request 1

Request → Step → Agent Task → Agent Batch. A task is a semantic unit; a batch is the smallest fresh-context execution unit. Small tasks have one batch. The main agent authors more batches when remaining work or context capacity requires them. Each batch saves results, passes structural checks and publishes a checkpoint before the next begins. No artificial global cap on time, queries or tool calls is allowed.

| Step | Child role | Expected proposed artifacts |
|---|---|---|
| STEP01 | Geographic scope | `geography.json` |
| STEP02 | Initial discovery, SP01–SP07 | `candidates.json`, evidence shards |
| STEP03 | Directory extraction | updated candidates, evidence shards |
| STEP04 | Coverage gaps, SP08 and SP10 as needed | `coverage.json`, candidates, evidence |
| STEP05 | Official URL resolution, SP09 | `candidates_resolved.json`, `resolution_report.json`, evidence |
| STEP06 | Consolidation and final output | `response_1.json` only here |

Derive geography dynamically from country, city and straight-line radius. Do not assume all directory entries are in scope. Request 1 discovers candidates and evidence-supported official URLs; supported does not mean fully verified. Request 2 handles detailed verification, eligibility and exact distance checks. Requests 3/4 remain future general/targeted dive-spot research, including descriptions, technical characteristics, source URLs, flora and fauna. SP01–SP10 authoritative definitions are not supplied: preserve their assigned roles without inventing search patterns.

## STEP05 atomic tasks

| Task | Agent responsibility | Output / transition |
|---|---|---|
| 05.01 | Analyze candidates; normalize/classify URLs; reuse evidence; identify possible duplicates; create unresolved queue; no search | `candidates.json`, `unresolved_queue.json` |
| 05.02 | Initial SP09 searches only for unresolved candidates; analyze and save after each batch | candidates, evidence shards, updated queue |
| 05.03 | Adaptive search, local language and targeted fetch for ambiguous/conflicting cases; skip when queue empty | candidates, evidence shards, updated queue |
| 05.04 | Independent semantic review, evidence consistency and duplicate review | `review.json`, candidates, queue; agent may justify a return to 05.03 |
| 05.05 | Finalize registry/report without additional search | `candidates_resolved.json`, `resolution_report.json` |

Each task/batch receives only relevant records selected by the agent via explicit file/ID references. Reuse supported URLs without needless new searches. Preserve unresolved candidates and reasons; do not invent URLs. A shared domain suggests a possible duplicate but does not prove business identity. STEP06 alone produces the final `response_1.json`. A separate finalization session is provisional; merge 05.04/05.05 only if measured overhead justifies it.

## Context and tool payload strategy (unverified)

Proposed experimental values: contextWindow 32,768; maxTokens 8,192; reserveTokens 8,192; keepRecentTokens 4,096. A nominal threshold of 24,576 applies only if the installed implementation actually uses context minus reserve. Verify every value and actual request mapping before changes. A soft working target of 18–20K estimated tokens leaves room for tool output and finalization; it is not a new model limit. Auto-compaction remains an enabled fallback, not the primary mechanism, subject to future capability verification without changing shared settings.

Initial targeted batches: 4 queries × 3–5 results × 500–750 snippet characters. These are adjustable batch defaults, not global research limits. Expand when evidence is insufficient. Prefer full raw evidence saved outside model context and bounded excerpts returned to the model. The reported extension patch clips snippets and deduplicates within a batch; persistent raw capture, cross-call deduplication and bounded fetch have not been verified. Technical tooling must persist the only raw copy before clipping; it may enforce payload budgets without semantic decisions. A single oversized fetch can overflow a fresh context: future page/chunk reads and technical output budgets must be designed. Missing capabilities are blockers, not claims of implementation.

The main agent receives compact artifact/status manifests, never full child transcripts, private reasoning or raw web payloads. Parent context also requires checkpoints and periodic fresh sessions carrying relevant persisted state and references. Compaction is never the only evidence archive.

## Proposed run layout and contracts

```text
runs/<run_id>/request_1/
  input.json
  geography.json
  candidates.json
  unresolved_queue.json
  coverage.json
  candidates_resolved.json
  resolution_report.json
  review.json
  evidence/index.json
  evidence/<step>/<task>/<batch>.jsonl
  continuation.json
  checkpoints/<task>/<batch>/<attempt>/
  logs/
  state.json
  response_1.json
```

These are proposed names only; no generated run directories or research records are created. The earlier flat `evidence.jsonl` remains a historical Phase 00 concept, superseded for Request 1 by indexed shards. Future `response_2.json`, `response_3.json` and `response_4.json` remain associated with their respective requests. Stable IDs, original URLs, queries and provenance connect candidates, evidence, indexes and manifests. See [proposed contracts](ARTIFACT_CONTRACTS.md).

## Proposed sequential lifecycle

```mermaid
sequenceDiagram
  participant P as Python execution layer
  participant M as Main agent
  participant C as Isolated child session
  participant F as Staging and raw evidence
  participant V as Structural validator
  participant K as Committed checkpoint
  P->>M: Load accepted state and relevant references
  M-->>P: Agent-authored bounded task manifest
  Note over M,C: Main agent generation pauses while child runs
  P->>C: Launch one child with independent context
  C->>F: Save raw evidence, results and continuation
  C-->>P: Compact completion manifest
  P->>V: Check JSON, safe paths and artifact references
  alt structural success
    V-->>P: Structural acceptance only
    P->>K: Atomically publish complete attempt
    P->>M: Compact status and committed artifact references
    M-->>P: Semantic review and next task/batch
  else structural failure or interrupted attempt
    V-->>P: Structural errors
    P->>F: Preserve failed logs and staged attempt
    P->>M: Compact error status; prior checkpoint remains valid
  end
```

## Recovery and completion

The future execution layer stages writes and publishes a committed checkpoint atomically only after structural checks. Partial attempts cannot replace the last valid state. On restart read the last committed checkpoint; preserve failed logs and append-only evidence, and resolve retry/replay identity structurally. Agent-authored semantic decisions govern whether to continue, review or declare blocked. Repeated attempts that cannot progress must yield an explicit blocked/error state; never silently claim completion. Exact on-disk transaction semantics and enums remain proposals.

Future tests must cover simulated failure/restart, malformed JSON, oversized results, unresolved candidates, no raw transcript leakage and zero concurrent inference requests. No such behavior has been implemented or tested now. See [gated runtime verification plan](RUNTIME_VERIFICATION_PLAN.md) and [benchmark protocol](BENCHMARK.md).
