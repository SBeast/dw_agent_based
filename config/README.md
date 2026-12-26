# Configuration examples

All `*.example.json` files are valid JSON design examples only. No configuration loader, operational contract, or production schema exists yet. Values do not execute or reconfigure installed software.

`models.example.json` records seven supplied benchmark candidates and unverified context settings. `agents.example.json` describes replaceable runtime and search choices. `pipeline.example.json` describes future stage boundaries and artifact names without research instructions.

Future local configuration belongs in ignored `config/*.local.json` files. Credentials must come from the process environment or an approved secret store; `TAVILY_API_KEY` is a variable name, never a value to commit. Do not copy `.crawler.local.toml` from another project. Never commit endpoints containing embedded credentials.

Future precedence, runtime capabilities, context accounting, cancellation semantics, and schema versions require explicit design in later phases. The examples deliberately supply no research geography, active model, runtime path, or execution timeout. Local batch budgets may eventually constrain individual operations; they must never cap the overall research effort.

## Muse experiment examples

`muse_poc.example.json` records the proposed Muse-only medium-thinking experiment, soft working target, conditional compaction threshold and expandable tool-batch defaults. It does not activate a model, modify global runtime settings or select a benchmark winner. `models.example.json` retains all historical candidates and no production selection.

`agents.example.json` separates one active LLM generation from four proposed Tavily HTTP workers. Native Pi delegation is unknown; fallback is proposed only. `pipeline.example.json` describes agent-owned tasks/batches and Request 1 sharded evidence under `runs/{run_id}/request_1`; output names for other requests remain separate. The task manifest, not Python domain logic, controls future semantic work. These examples are not a loader, runtime API or implemented schema.
