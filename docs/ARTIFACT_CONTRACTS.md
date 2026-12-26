# Proposed artifact contracts — documentation only

**Not production schemas, executable prompts, validated research data or implemented storage/checkpoint behavior.** This document describes intended fields and invariants for later approval. Exact JSON Schema, field names, status enums, hashing and transactional representation remain open. Examples use synthetic IDs only.

## Ownership and reference boundary

The main agent selects semantic work and relevant evidence through explicit IDs and relative artifact references. Python passes those files/records mechanically, validates structure/reference existence and reports structural errors; it never chooses research relevance or edits research facts. Child output is staged and structurally accepted before checkpoint publication. Semantic acceptance belongs to the main agent or designated independent review child.

Request 1 root: `runs/<run_id>/request_1/`. Paths in manifests are relative to that root, not the process working directory. Future validation must reject absolute paths, `..` escape, symlink/reparse escape and references into another run; exact Windows path and containment handling requires implementation tests.

## Proposed artifact inventory

| Artifact | Agent-authored content / structural requirements |
|---|---|
| `input.json` | Original request, dynamic country/city/radius, run ID and configuration references |
| `geography.json` | Agent-selected scope/settlements and supporting evidence references; no hardcoded production geography |
| `candidates.json` | Stable candidate IDs, supplied names/aliases, source/URL proposals, evidence links, status and unresolved reasons |
| `unresolved_queue.json` | Candidate IDs needing action, reasons, existing evidence references and agent-authored next actions |
| `coverage.json` | Agent-assessed searched areas/patterns, gaps and evidence references |
| `candidates_resolved.json` | STEP05 final registry, preserving unresolved candidates and original evidence; supported is not fully verified |
| `resolution_report.json` | Resolution outcomes, unsupported/conflicting cases, possible duplicates and explicit unresolved reasons |
| `review.json` | Independent agent semantic review, evidence consistency findings and justified return-to-05.03 decisions |
| `evidence/index.json` | Compact index of stable evidence IDs to append-only shard references; no replacement for raw evidence |
| `evidence/<step>/<task>/<batch>.jsonl` | Original source URL, query when applicable, observed raw content/result, provenance, time and stable evidence ID |
| `continuation.json` | Agent-authored processed/remaining IDs, next action, task/batch IDs and artifact references |
| `state.json` | Run/request/task/batch/attempt status and last committed checkpoint reference; not inferred from conversation history |
| `checkpoints/<task>/<batch>/<attempt>/` | Staged-then-committed artifact snapshot/reference set, structural validation outcome and commit metadata (representation open) |
| `logs/` | Operational status/time/errors and failed attempt logs; not full child transcripts returned to parent |
| `response_1.json` | Final Request 1 output, produced only by STEP06 |

Future responses 2–4 belong to their respective requests and remain undesigned. The initial flat `evidence.jsonl` concept is superseded for Request 1 by shards and an index; existing history is not migrated or rewritten by this change.

## Proposed agent-authored task manifest

Intended fields: run/request/task/batch/attempt IDs, versioned prompt reference, agent-authored assignment, explicit input artifact paths and selected record IDs, expected output paths, allowed tool capabilities, and continuation reference. The manifest must not contain credentials or private model reasoning. A future validator checks structure and references; it does not author the assignment or decide which candidates matter. Exact envelope and task transport are pending the Pi capability audit.

## Proposed continuation example

Synthetic illustration from the supplied handoff; this is not a runtime-ready contract:

```json
{
  "task_id": "STEP05.02",
  "batch_id": "B001",
  "status": "in_progress",
  "processed_candidates": ["DC001"],
  "next_batch_candidates": ["DC002"],
  "action": "continue_with_fresh_context",
  "artifacts": ["candidates.json", "unresolved_queue.json"]
}
```

Agent-selected record IDs must exist in the referenced registry. Missing IDs/paths are structural errors, not an instruction for Python to guess replacements. A completed batch can still have an in-progress task and unresolved candidates; statuses must distinguish these scopes.

## Proposed compact completion manifest

Return only run/task/batch/attempt identity, execution status, structurally committed checkpoint reference, artifact paths, small counts, unresolved count/reasons summary and next-action/continuation reference. Exact size budget is a future verified local contract. Do not return full transcripts, private reasoning or raw web payloads. Structural errors return a compact error envelope with failed-attempt/log references and leave the prior checkpoint unchanged. Main-agent semantic review happens only after the child has stopped generating.

## Proposed checkpoint invariants

1. Keep raw evidence append-only. A compact index references full shards; bounded excerpts may be returned only after the raw copy is safely persisted. Never silently clip the only evidence copy.
2. Isolate attempts. Stage complete outputs without overwriting the last committed checkpoint. Validate JSON/future schemas, IDs, allowed paths and referenced artifact existence before publication.
3. Publish a consistent checkpoint atomically, exposing either the previous accepted state or a complete new state. Exact Windows filesystem transaction/pointer strategy, flush durability and integrity representation remain to be designed and tested.
4. Preserve failed attempt logs and observed evidence. Define retry/idempotency and shard identity so retries do not silently overwrite evidence or duplicate committed references.
5. Restart from the last committed checkpoint and its agent-authored continuation. A new parent/child context consumes only agent-selected relevant artifacts, not reconstructed full history.
6. Structural validity is not semantic/factual correctness. Independent review can preserve unresolved cases or request further agent work. Repeated no-progress failures produce an explicit blocked state rather than a false completion claim; no artificial global time/query/call cap is introduced.

## Future acceptance cases (not implemented)

Test safe paths and reparse escapes, malformed JSON, missing artifact/ID references, failure before/during publication, recovery after commit, preserved failed logs/raw evidence, oversized raw-result persistence with bounded context output, unresolved candidate continuation, independent parent/child contexts, compact returns and non-overlapping inference requests. Production schemas and checkpoint logic remain explicitly out of current scope.
