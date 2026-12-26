# Proposed architecture

All components, diagrams, lifecycle operations, and interfaces below are **proposed**, not implemented. Phase 00 supplies namespace placeholders only.

## Principles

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

## Proposed components and responsibilities

| Component | Responsibility / intended location |
|---|---|
| Pipeline Orchestrator | Schedule stages, coordinate batches and recovery; `src/dw_agent/pipeline/` |
| Agent Runtime Adapter | Isolate Pi-specific sessions and capabilities; future OpenCode option; `agents/` |
| Model Configuration | Select explicitly configured candidates and verified context capabilities; `config/` |
| Research Prompt Registry | Version stage prompts and contracts; `prompts/` |
| Persistent Research State | Record stage progress and accepted artifact versions; `storage/` |
| Evidence Store | Preserve append-oriented evidence, original URLs, queries, provenance; `storage/` |
| Candidate Registry | Track candidate identity, aliases, URL resolution, and deduplication decisions; `storage/` |
| Geographic Coverage Tracking | Track dynamic scope, searched areas, and unresolved coverage gaps; `storage/` |
| Deterministic Validation | Check contracts, references, duplicates, URL structure, and geographic calculations where supported; `validation/` |
| Checkpoint and Recovery | Define consistent resumable boundaries and artifact integrity; `pipeline/` and `storage/` |
| Benchmark Framework | Isolated scenarios, references, measurements, and comparisons; `benchmarks/` |
| Structured Logging | Run/stage/batch identifiers, outcomes, errors, timing, and redaction; future cross-cutting facility |
| CLI | Accept configuration and explicit run/resume operations; `cli/` |

## Proposed system diagram

```mermaid
flowchart TD
  CLI[CLI - proposed] --> O[Pipeline Orchestrator]
  C[Model and Runtime Configuration] --> O
  P[Research Prompt Registry] --> O
  O --> A[Agent Runtime Adapter]
  A --> PI[Pi Coding Agent - initial]
  A --> OC[OpenCode - future]
  A --> M[Replaceable Model and Inference Backend]
  A --> S[Replaceable Search Provider / External Extension]
  O --> V[Deterministic Validation]
  O <--> R[Run State and Checkpoints]
  A --> E[Evidence Store]
  E --> V
  R --- CR[Candidate Registry]
  R --- G[Geographic Coverage]
  V --> F[Accepted Structured Outputs]
  O --> L[Structured Logs]
  B[Benchmark Framework] --> CLI
  F --> B
  L --> B
```

## Runtime abstraction and context isolation

The adapter will express session creation, capability discovery, configured model invocation, structured result handling, usage reporting, errors, and explicit termination/resume semantics without leaking vendor-specific state into domain artifacts. Exact interfaces are open. Pi 1.12.0 is the provisional first runtime; OpenCode remains an alternative. Search and inference backends must be replaceable independently. Reuse external pi-web-core 0.1.1 — DivingWorld Fixed without copying or editing its TypeScript source.

Each stage starts an independent agent session with explicit input, the applicable prompt, and only the relevant persisted evidence subset. Conversation history is not the system of record. Future context-aware batches and incremental checkpoints must account for tool responses, output reserve, retained history, and compaction overhead. Persist evidence before compaction; compaction must not become the sole evidence archive.

## Future research requests

| Request | Intended result |
|---|---|
| 1 — Dive Center Discovery | Discover centers in dynamic geography and their official URLs |
| 2 — Dive Center Verification | Verify centers, official sites, geographic relevance, and eligibility |
| 3 — Dive Spot Research | Extract source-backed spots, descriptions, technical data, flora, and fauna from approved sites |
| 4 — Targeted Dive Center Research | Detailed spot research for one specified center |

## Proposed Request 1 stages

| Stage | Responsibility |
|---|---|
| STEP01 — Geographic Scope | Dynamically determine regions, neighboring cities, and coastal settlements from the input country, city, and straight-line search radius. |
| STEP02 — Initial Discovery | Collect initial candidates using mandatory SP01–SP07 search patterns. Their authoritative definitions have not been supplied; obtain them in Phase 02 rather than inventing them. |
| STEP03 — Directory Extraction | Extract candidate names, website URLs, geography, and source evidence from relevant directories. |
| STEP04 — Geographic Coverage | Identify geographic gaps and perform additional targeted searches, including local-language searches when necessary. |
| STEP05 — Official URL Resolution | Resolve missing, ambiguous, or conflicting official URLs with source evidence; preserve unresolved cases explicitly. |
| STEP06 — Consolidation and Final Output | Deduplicate candidates, exclude clearly irrelevant records, validate output structure, and produce response_1.json. |

STEP01 uses input country, city, and straight-line radius; coverage is discovered dynamically. SP01–SP07 are required future patterns but their definitions are missing and must not be invented. No prompts or stages are executable yet.

## Proposed persistent artifacts

All future artifacts are isolated under `runs/{run_id}/`. Exact schemas and filesystem layout beyond this boundary are undecided.

| Artifact | Intended contents |
|---|---|
| `input.json` | Original request, geographic inputs, configuration and reproducibility references |
| `geography.json` | Dynamic regions, settlements, radius interpretation, and supporting evidence |
| `candidates.json` | Candidate identities, aliases, proposed/verified URLs, status and evidence references |
| `evidence.jsonl` | Original source URLs, search queries, collected evidence, timestamps, provenance and identifiers |
| `coverage.json` | Areas/patterns searched, gaps, unresolved work and evidence references |
| `state.json` | Run/stage/batch progress, accepted artifact versions, recovery position |
| `response_1.json` | Consolidated discovery response |
| `response_2.json` | Verification response |
| `response_3.json` | Dive spot research response |
| `response_4.json` | Targeted center response |

Preserve original URLs even when retaining a separately normalized comparison URL. Do not infer a website hostname from a business name. Store AI proposals separately from deterministic validation findings and evidence-backed acceptance decisions. Persist source observations and provenance, not private model chain-of-thought. URL syntax checks do not prove official ownership; evidence and an explicit verification policy are required.

## Proposed lifecycle and evidence flow

Future lifecycle: pending → running → output persisted → validation → checkpoint accepted → completed. Failure or interruption leaves explicit failed/interrupted status and the last accepted checkpoint. Exact enums and transition contracts remain open.

```mermaid
sequenceDiagram
  participant O as Orchestrator (proposed)
  participant R as Run Store (proposed)
  participant A as Isolated Agent Session (proposed)
  participant V as Validator (proposed)
  O->>R: Read accepted state and relevant evidence
  O->>A: Start stage/batch with bounded context
  A->>R: Persist observations, original URLs, provenance
  A-->>O: Return structured proposals and evidence references
  O->>V: Validate artifacts and supported facts
  V-->>O: Findings and unresolved claims
  O->>R: Accept consistent checkpoint or record failure
  Note over O,R: Resume from last accepted checkpoint after interruption
  O->>A: New independent session for next stage/batch
```

## Proposed recovery and validation

Future checkpoint design must address consistent commits across evidence and state, interrupted writes, stable evidence identifiers, idempotency, duplicate tool observations, retry policy, and version compatibility. Resume uses accepted persisted artifacts rather than reconstructed conversation history. Never silently truncate evidence; failures and unresolved records remain visible. Successful recovery must be demonstrated by interruption tests in later phases.

Agents propose scope, relevance, candidate links, and evidence interpretations. Deterministic code will verify schemas, identifiers, artifact integrity, allowed transitions, and measurable constraints where practical. Ambiguity stays explicit and can require further evidence or human review. Deterministic success cannot alone certify factual correctness.

No overall query/tool/time cap is allowed. Performance targets are measured outcomes; individual operations may need safe context budgets and observable cancellation/failure behavior. These policies require later approval and implementation.
