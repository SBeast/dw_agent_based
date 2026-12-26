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
