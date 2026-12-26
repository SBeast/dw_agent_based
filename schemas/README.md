# Planned schemas

No production JSON Schema or schema validator is implemented in Phase 00. Future schemas will describe stage inputs/outputs, candidates, evidence, coverage, state, and final responses. Define versioning, required provenance, explicit unresolved states, and compatibility/migration policy before implementation.

Schema validity alone cannot establish that a website is official or a factual claim is supported. Deterministic checks and evidence review must remain distinct from agent judgments. JSON parsing in skeleton tests validates only example syntax.

## Proposed contracts reference

See [artifact contracts](../docs/ARTIFACT_CONTRACTS.md) for a documentation-only inventory, agent-authored continuation example, compact completion boundary and checkpoint invariants. No `.schema.json` files or production validators are supplied. Structural validation is limited to domain-independent syntax/references/paths; semantic decisions and evidence selection belong to agents.
