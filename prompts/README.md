# Future prompt registry

**Phase 00: documentation placeholders only.** No file here is an executable research prompt or an instruction template for an agent runtime. Registry loading, prompt versions, output contracts, and batching remain unimplemented.

Request 1 discovers dive centers and official website URLs within dynamically determined geography. Its six proposed stages are described in `request_1/` and `docs/ARCHITECTURE.md`. Mandatory SP01–SP07 pattern definitions must be obtained and approved in Phase 02; they are not supplied in Phase 00.

Request 2 verifies candidates, official websites, geographic relevance, and eligibility. Request 3 extracts dive spots from approved center websites, including source URLs, descriptions, technical characteristics, flora, and fauna. Request 4 performs detailed dive spot research for an individually specified center. Requests 2–4 have empty reserved directories only.

Each future stage supports its own agent session; transfer structured artifacts between sessions. Large stages should support context-aware batches, relevant evidence subsets, and incremental checkpoints without global research caps.

## Sequential task/batch revision

The proposed hierarchy is Request → Step → Agent Task → Agent Batch. `request_1/step_05/` contains five additional inert placeholders, 05.01–05.05. Each may eventually have fresh-context batches and agent-authored continuation; no executable role/task prompt is supplied now. Parent planning and semantic decisions remain in future versioned prompts, never Python business logic.

STEP04 references SP08/SP10 and STEP05 references SP09; authoritative SP01–SP10 definitions are still missing. Request 1 produces supported discoveries and URLs, while detailed verification/exact distances belong to Request 2. Main agent waits for sequential child completion and receives compact manifests only. See [architecture](../docs/ARCHITECTURE.md) and [artifact contracts](../docs/ARTIFACT_CONTRACTS.md).
