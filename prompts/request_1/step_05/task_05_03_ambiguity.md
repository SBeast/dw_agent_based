# STEP05.03 — proposed atomic task

**PLACEHOLDER — NOT AN EXECUTABLE RESEARCH PROMPT**

Implementation status: not implemented; future prompt wording and execution require approval.

Intended agent responsibility: Resolve ambiguous/conflicting cases through adaptive/local-language search and targeted fetch. Skip when queue is empty. Preserve unsupported cases.

Proposed output artifacts: candidates.json; evidence shards; unresolved_queue.json.

Context boundary: independent sequential child task/batch; only agent-selected relevant input records/evidence. Save staged artifacts and continuation before structural validation and checkpoint publication. Return a compact manifest, never transcripts, private reasoning or raw web payloads. Parent waits; one active LLM generation. Preserve unresolved reasons and original source URLs. Batches do not impose global research limits.

See [proposed contracts](../../../docs/ARTIFACT_CONTRACTS.md). No task logic, schema or checkpoint implementation exists.
