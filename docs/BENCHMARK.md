# Proposed benchmark protocol

No benchmark has been executed in this project. All numerical targets below are future evaluation targets, not achieved results or hard limits.

## Objectives and isolated scenario

Measure whether isolated, persistent research stages improve completeness, URL accuracy, context reliability, recovery, latency, and cost relative to a code-driven baseline. Keep quality visible when optimizing speed.

Initial benchmark only: **Maspalomas, Spain; 50 km straight-line radius**. This scenario belongs in benchmark fixtures, never production logic or research prompts. No executable fixture is created in Phase 00. The existing external reference is reported to contain **29 discovered dive centers**. It has not been supplied, copied, or inspected. It is not complete or authoritative ground truth. New supported centers outside the reference are valid discoveries, not automatic false positives.

## Candidate models (user-supplied names, availability unverified)

| ID | Model |
|---|---|
| M01 | `nemotron-3-nano:4b-dw-32k` |
| M02 | `qwen3.5:9b-dw-32k` |
| M03 | `muse-glimmer-1.5:30b-dw-32k` |
| M04 | `mimo-v2.6:9b-dw-32k` |
| M05 | `gpt-oss:20b-dw-32k` |
| M06 | `nemotron-3.5-bolt:e4b-dw-32k` |
| M07 | `qwen4:35b-opencode-32k` |

No winning model is selected before benchmark completion. Missing/unavailable models must be reported rather than silently substituted.

## Proposed context settings and verification

| Setting | Proposed tokens |
|---|---:|
| Context window | 32768 |
| Maximum output | 8192 |
| Compaction reserve | 8192 |
| Recent-history retention | 4096 |

These are unverified benchmark settings, not production settings. Independently verify every model's actual runtime/backend limits, tokenizer accounting, effective output allowance, retained history, tool response contribution, and compaction trigger. Do not assume reserves and retention are disjoint or simply additive: verify runtime semantics and determine the actual safe input budget empirically. Record configuration mismatches as results. Do not modify global agent settings or existing model definitions as part of Phase 00.

## Required metrics and future targets

| Metric | Measurement / future target |
|---|---|
| End-to-end Request 1 time | Wall-clock from accepted input to validated output, including compaction and recovery; target <=240 seconds |
| Reference dataset coverage | Distinct matched reference identities / 29 for the frozen supplied reference, with documented identity matching; target >=90% (at least 27 of 29) |
| Discovery completeness | Count supported new centers separately; report geographic and pattern coverage gaps |
| Valid JSON output | Parse and future schema validation pass rate across completed runs; target 100%; record failed runs separately |
| Official website URL accuracy | Evidence-backed official URLs / resolved claimed official URLs; retain unknowns and conflicting evidence separately |
| Unsupported or fabricated URLs | Count unsupported claims and fabricated URLs separately; target 0 |
| Context overflow | Record overflow events and affected operations; target 0 |
| Context utilization and compaction | Peak/typical input and output tokens, tool tokens when observable, compaction count/time, retained evidence integrity |
| Search API consumption | Queries, fetches, tool calls, errors, retries and available provider usage/cost per run/stage |
| Checkpoint recovery | Controlled interruptions, successful resume, artifact integrity, evidence preservation and duplicate side effects; target successful recovery |
| Reproducibility | Repeated comparable runs with recorded inputs, versions, settings and variability; target reproducible execution |

Reaching 240 seconds must not interrupt unfinished work. No artificial total-time, query, or call limits are permitted. Report actual elapsed time and failure status honestly.

## Official URL evaluation and reference handling

Retain the original source URL, query, evidence excerpt or observation, collection time, and candidate identity. Distinguish reachable URLs, plausible URLs, and evidence-supported official sites. Define redirect, alias, ownership, and conflicting-domain policies before scoring. URL syntax or HTTP success alone does not establish official status. Independently adjudicate ambiguous cases and report the policy, evidence, exclusions and unknown denominator counts.

Freeze a versioned, provenance-backed reference when supplied; review duplicates, outdated websites, and geographic relevance. Report reference coverage alongside supported novel discoveries and false/unsupported claims. Do not fabricate the 29 entries from the count. Human adjudication and straight-line geographic methodology require agreement before measured runs.

## Reproducibility and baseline comparison

Record run ID, source revision, OS/shell/Python, runtime/extension/backend versions, model identity and digest when available, verified context settings, prompt/config hashes, input, reference version, provider settings, timestamps, seeds where supported, evidence artifacts and validation policy. Redact secrets. Record unavailable metrics explicitly. Repeat runs and report variability; changing web content and model nondeterminism limit exact replay.

Compare baseline and optimized variants on matched inputs, references, quality criteria, model/runtime settings and repeat policy. Label architecture and optimization changes. Use separately authorized baseline measurements without modifying dw_claude or reading its local secrets. Include quality, latency, cost, recovery and context tradeoffs, not just speed. Search access and live experiments require later authorization.

## Known issues motivating the design

Previous experiments reported excessive context accumulation, runtime/backend window mismatches, expensive compaction, potential evidence loss, incomplete runs, fabricated website URLs, weaker instruction following in smaller models, absent persistent state and unreliable checkpoint recovery. These are historical observations from the task, not new measurements or verified findings in this repository.

## Muse-only sequential delegation experiment (proposed)

First experiment focus: `muse-glimmer-1.5:30b-dw-32k`, thinking `medium`. The seven historical candidate names above are retained for future work; no additional models are selected or downloaded now. Muse is the strongest candidate reported so far, not a proven winner. Compare sequential architecture with the **completed Muse monolithic baseline first**, holding model/provider/settings/scenario constant where possible; the later code-driven architecture comparison remains a separate objective.

### Supplied observations — not independently verified

The handoff v1.0 (2026-12-26) reports 21/21 search queries in three calls and one web fetch; Pi utilization reached 107.3% and research subsequently resumed. Final JSON, elapsed time, completeness and evidence retention are not verified. The baseline was reportedly still running at handoff; do not interrupt it or modify shared settings. These observations are not results generated by this repository.

Ollama reportedly showed 32,768 runtime context while stopping; Pi listed 32.8K context and 65.5K max-out. The declared output limit conflicts with the intended 32K budget; verify actual request mapping before drawing conclusions. A utilization percentage alone cannot establish backend capacity, evidence retention or successful completion.

Reported environment: Intel i5-12450H, 64 GB RAM, RTX 4060 Laptop with 8 GB VRAM, Windows PowerShell 5.1, Pi 1.12.0 and Ollama 0.40.25. Muse's reported model file is approximately 19 GB. Measure process/runtime memory and offload; do not infer them from file size. Installed versions/hardware were not audited in this documentation revision.

### Experiment controls and extra measurements

- Record thinking `medium`, verified request mapping and all effective context/output/compaction values for parent and children. Proposed settings remain 32,768/8,192/8,192/4,096; nominal 24,576 compaction threshold is conditional on actual implementation. Soft 18–20K working target is experimental.
- Begin with 4 queries × 3–5 results × 500–750 snippet characters per batch and four Tavily HTTP workers; expand when evidence requires it. These are batch/tool settings, never total research limits.
- Record startup, parent coordination, inference, tool, checkpoint and compaction time within end-to-end wall time; do not omit sequential delegation overhead. Sequential work can take longer; measure whether lower context costs offset it.
- Measure queries/results, fetches, token/context peaks per session, compaction count/time, RAM/VRAM and offload where observable, candidate/URL accuracy, reference matches, unresolved records and checkpoint recovery. Report missing metrics explicitly.
- Trace session identities and inference request intervals: zero overlapping LLM generations; parent waits while child runs. Four HTTP workers do not imply four model generations. Report whether weight reuse actually occurs.
- Inspect parent returns for compact manifests only; no full child transcripts, private reasoning or raw web payloads. Compare persisted raw evidence and shard references before/after compaction or restart.
- Demonstrate failure/restart, malformed JSON, oversized tool results and unresolved candidates without corrupting the last committed state or claiming silent completion. These future tests have not run.

Targets remain Request 1 <=240 seconds, >=90% reference matches, 100% valid JSON, zero unsupported/fabricated URLs, zero context overflow and successful reproducible recovery. The 29-center reference remains non-authoritative. These are future goals, never forced cutoffs or achieved metrics. Request 1 URL support must be scored separately from Request 2 full verification and exact distance checks.

Future execution gates and blockers are in [the runtime verification plan](RUNTIME_VERIFICATION_PLAN.md). No runtime inspection, live search, model download or baseline interruption is authorized by this protocol.
