# Configuration examples

All `*.example.json` files are valid JSON design examples only. No configuration loader, operational contract, or production schema exists yet. Values do not execute or reconfigure installed software.

`models.example.json` records seven supplied benchmark candidates and unverified context settings. `agents.example.json` describes replaceable runtime and search choices. `pipeline.example.json` describes future stage boundaries and artifact names without research instructions.

Future local configuration belongs in ignored `config/*.local.json` files. Credentials must come from the process environment or an approved secret store; `TAVILY_API_KEY` is a variable name, never a value to commit. Do not copy `.crawler.local.toml` from another project. Never commit endpoints containing embedded credentials.

Future precedence, runtime capabilities, context accounting, cancellation semantics, and schema versions require explicit design in later phases. The examples deliberately supply no research geography, active model, runtime path, or execution timeout. Local batch budgets may eventually constrain individual operations; they must never cap the overall research effort.
