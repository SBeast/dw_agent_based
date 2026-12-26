# Initial architectural decisions

Status labels distinguish mandatory accepted requirements from provisional technical choices. All runtime implementation is deferred.

## ADR-001: Independent repository

Status: **Accepted design requirement**.

Decision: Own repository and package; no copying, migration or modification of dw_claude.

Consequences / open work: Independent evolution and reproducible comparison; shared material requires separate authorization.

## ADR-002: Agent-based research architecture

Status: **Accepted design requirement**.

Decision: Agent-led domain research with deterministic infrastructure and verification.

Consequences / open work: Runtime and tool bindings remain provisional, not implemented.

## ADR-003: Multi-step research execution

Status: **Accepted design requirement; stage contracts provisional**.

Decision: Request 1 has six proposed stages; requests 2–4 remain future scope.

Consequences / open work: Exact prompts, SP01–SP07 definitions and input/output contracts require approval.

## ADR-004: Context isolation

Status: **Accepted design requirement**.

Decision: Independent sessions and explicit artifact transfer between stages.

Consequences / open work: Batch sizes and compaction strategy require runtime measurement.

## ADR-005: Persistent research state

Status: **Accepted design requirement; storage details provisional**.

Decision: Preserve intermediate artifacts and evidence by run ID for recovery.

Consequences / open work: JSON/JSONL are initial choices; schemas and checkpoint transaction semantics remain open.

## ADR-006: Agent and model independence

Status: **Accepted design requirement; initial stack provisional**.

Decision: Keep agent, model, search provider and inference backend replaceable.

Consequences / open work: Pi 1.12.0, Ollama and Tavily are initial choices; OpenCode is a future option. No model winner selected.

## ADR-007: Reuse of optimized pi-web-core

Status: **Accepted reuse constraint; integration provisional**.

Decision: Use external pi-web-core 0.1.1 — DivingWorld Fixed without copying or changing TypeScript.

Consequences / open work: Location, compatibility and capabilities require independent verification in Phase 01.

## ADR-008: Deterministic validation

Status: **Accepted design requirement**.

Decision: Separate AI-generated decisions from programmatically verified facts and evidence review.

Consequences / open work: JSON Schema is intended; no production schema or validator is implemented.

## ADR-009: No artificial global research limits

Status: **Accepted design requirement**.

Decision: Never cap total queries, calls or total execution time artificially.

Consequences / open work: Use context-aware batches; treat 240 seconds as an evaluation target, not a forced timeout.

## ADR-010: Benchmark-driven optimization

Status: **Accepted design requirement; settings and targets provisional**.

Decision: Measure quality, context behavior, recovery, cost and timing before choosing optimizations or models.

Consequences / open work: The 29-center reference is incomplete and non-authoritative; no target is an achieved result.

## Revision note — Muse handoff v1.0

ADR-001–010 are preserved. ADR-008 now has an explicit scope clarification: deterministic execution validates structure and references, never business identity, geographic relevance or factual URL correctness. Earlier wording permitting hybrid Python business logic is superseded by ADR-012; no implementation existed. ADR-005's flat evidence example is refined into indexed append-only shards. ADR-006 still requires model independence: a Muse-only experiment does not select a production winner.

## ADR-011: Evidence-First URL Resolution

Status: **Accepted design requirement; execution unimplemented**.

Decision: Agents reuse supported evidence before searching unresolved candidates. Preserve original URLs, provenance and unresolved reasons. Shared domains are possible-duplicate indicators only. STEP05 returns a resolved registry/report; STEP06 alone creates the final response.

Consequences: Supported is not fully verified; detailed verification and exact distance checks belong to Request 2. SP09 definitions and acceptance policy remain open.

## ADR-012: Agent-Driven Logic

Status: **Accepted ownership requirement; supersedes hybrid Python business-logic interpretation**.

Decision: The main agent plans, decomposes, delegates and reviews. Children make bounded semantic research decisions through versioned prompts. Python loads/passes files, launches/waits, structurally validates, publishes checkpoints and logs operational outcomes only.

Consequences: Python must not generate queries, choose geography, classify sites, deduplicate businesses, select evidence semantically or alter research data. Structural correctness cannot establish factual accuracy. No implemented hybrid logic existed to remove.

## ADR-013: Atomic Tasks

Status: **Accepted decomposition principle; task/checkpoint contracts proposed**.

Decision: Request → Step → Agent Task → Agent Batch. STEP05 has 05.01 analysis, 05.02 initial unresolved search, 05.03 ambiguity resolution, 05.04 independent review and 05.05 finalization. Each task/batch saves before the next starts.

Consequences: Committed checkpoints isolate failed attempts. Separate review/finalization sessions are provisional; merge only if measurements justify the change. No task runner exists.

## ADR-014: Context-Aware Batches

Status: **Accepted batching principle; numerical settings provisional**.

Decision: Use fresh-context batches and agent-authored continuation, append-only raw evidence and bounded technical payloads. Apply the same persistence discipline to parent context. Auto-compaction is fallback.

Consequences: Proposed 32,768/8,192/8,192/4,096 token settings, 18–20K soft target and 4-query payload defaults require verification. Never truncate the only evidence copy or turn batch defaults into global research caps.

## ADR-015: Sequential Subagent Delegation with Muse

Status: **Proposed technical decision; implementation not approved**.

Decision: First PoC uses only `muse-glimmer-1.5:30b-dw-32k`, thinking `medium`, one active LLM generation at a time. Parent waits and receives compact manifests, not transcripts. Four Tavily HTTP workers remain a separate initial setting.

Consequences: Audit native Pi delegation later. If unavailable, propose independent Pi sessions via agent-authored manifests and a thin Python launcher. Do not assume API/extension availability, weight reuse or concurrent inference. Preserve the reportedly running baseline and shared settings. Measure overhead before adopting this design; no model winner claim is made.
