# Mandatory development rules

1. Read `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, and `docs/PROJECT_STATUS.md` before implementation.
2. Implement only the explicitly requested phase. Do not start the next phase without explicit user approval.
3. Do not modify unrelated components, `dw_claude`, optimized pi-web-core source, global agent configuration, model definitions, or PowerShell execution policy.
4. Do not silently introduce architectural changes. Record proposed changes and their status in `docs/DECISIONS.md`.
5. Never hardcode research geography or business names into production logic or prompts. Benchmark fixtures must remain separate.
6. Never expose or commit credentials, local configuration, `.crawler.local.toml`, or secrets. Use environment-based credential references in future integrations.
7. Never introduce artificial global limits on research queries, tool calls, or total time. Use context-aware batches and explicit recovery instead. KPIs are evaluation targets.
8. Add tests for implemented functionality. Validate changes before reporting completion.
9. Update project documentation after implementation; distinguish completed functionality, proposed designs, and measured results.
10. Perform self-review after each implementation stage. Report unresolved issues and blockers.
11. Preserve evidence and original source URLs. Do not invent missing URLs or discard evidence silently.
12. Phase 00 and its currently authorized Muse revision permit only skeleton, docs, inert examples, metadata, placeholders, proposed artifact contracts, and offline smoke tests. Do not implement research, adapters, schemas, storage, checkpoints, or a CLI in this phase.
13. Do not run live Tavily searches, download models, install/update agent runtimes or global npm packages, or publish/push this repository without explicit authorization.

## Agent-owned research and sequential delegation

14. The main research agent owns planning, decomposition, delegation, semantic decisions and review. Children own bounded research assignments in independent contexts. Record research decisions in versioned prompts when implementation is approved.
15. Python must remain a domain-independent execution/file layer: prompt loading, file passing, launch/wait, JSON/schema and manifest-reference checks, safe paths, checkpoint publication, status/time/error logging, and structural error relay. Do not add business deduplication, query generation, geography selection, website classification, semantic evidence selection or research-data rewriting to Python.
16. Keep one active LLM generation at a time; the parent waits while a child works. Four Tavily HTTP workers do not authorize parallel inference. Do not assume loaded-weight/cache reuse.
17. First proposed PoC: only `muse-glimmer-1.5:30b-dw-32k`, thinking `medium`; no additional model selection/download and no winner claim. Do not interrupt the reportedly running Muse baseline or change shared Pi/Ollama configuration.
18. Return compact completion manifests and artifact references to the parent. Never return full child transcripts, private reasoning or raw web payloads. Parent contexts need checkpointing and periodic fresh sessions too.
19. Preserve append-only raw evidence, original URLs, stable IDs and failed-attempt logs. Structural validation is not factual verification. Unresolved candidates must retain reasons; shared domains alone do not prove duplicate businesses.
20. Verify native Pi delegation only in a separately approved audit. If absent, propose independent Pi sessions under an agent-authored task manifest; never assume an extension/API exists or install one without approval.
21. Current scope excludes runtime inspection, inference, synthetic delegation tests and PoC implementation. See `docs/RUNTIME_VERIFICATION_PLAN.md` for gated future work. Stop after documentation/skeleton validation and report blockers before seeking approval for the next gate.
