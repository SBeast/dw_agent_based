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
12. Phase 00 permits only skeleton, docs, inert examples, metadata, placeholders, and offline smoke tests. Do not implement research, adapters, schemas, storage, checkpoints, or a CLI in this phase.
13. Do not run live Tavily searches, download models, install/update agent runtimes or global npm packages, or publish/push this repository without explicit authorization.
