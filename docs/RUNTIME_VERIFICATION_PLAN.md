# Proposed runtime verification plan

**Plan only. No runtime audit, Pi/Ollama call, inference, extension inspection, live search, install or process interaction has been performed under this revision.** The current authorization ends after documentation/skeleton delivery. Every gate below requires explicit approval. Do not interrupt the reportedly running Muse baseline or modify shared runtime/model settings.

## G1 — Read-only runtime audit and offline capability check

After approval, inspect only the relevant installed version/help/extension metadata and approved credential-free configuration fields. Do not print secret-bearing files, broad environment dumps or unrelated project content. Avoid invocations that start inference or tools. If inspection itself would affect the running baseline, defer and report blocked. A baseline reported as running at handoff must not be assumed finished.

| Verification question | Required evidence / outcome |
|---|---|
| Actual runtime versions | Installed Pi and Ollama versions; compare with reported 1.12.0 and 0.40.25 without assuming either is current |
| Native subagents | Whether installed Pi/extensions provide delegation at all; exact documented local capability/API if present, or explicit absence/unknown |
| Context isolation | Parent/child message/session separation, independent fresh contexts, accessible task input/output files |
| Blocking and returns | Mechanism to pause parent generation, await one child and return a bounded compact manifest without transcripts |
| Model/tool selection | Explicit Muse model, thinking medium support/mapping, approved tool access and extension wiring |
| Context mapping | Effective contextWindow/maxTokens/reserveTokens/keepRecentTokens and actual backend request fields; distinguish declaration from observable mapping |
| Reported mismatch | Explain Pi 32.8K context/65.5K max-out versus reported Ollama 32,768 runtime context; otherwise mark unresolved |
| Compaction behavior | Actual threshold semantics, whether nominal 24,576 is applicable, and fallback behavior; no shared-setting changes |
| Evidence tool behavior | Verify/design raw capture, within-batch versus cross-call deduplication, snippet clipping, bounded/page/chunk fetch and four HTTP workers without assuming these exist |
| Hardware/runtime telemetry | Plan safe future RAM/VRAM/offload and session/request timing measurements; 19 GB file size proves no runtime footprint |

Deliver a read-only evidence report, capability matrix and recommendation. If native delegation is absent, propose agent-authored manifests passed to independent Pi sessions by a thin Python launcher. Do not install an extension or claim a particular API exists. Context mapping that cannot be established offline remains blocked until a separately approved synthetic request trace; never send inference to satisfy an offline-only gate.

## G2 — Two sequential synthetic Muse child sessions

Requires G1 review plus explicit approval for implementation and synthetic local inference. Use only Muse medium and isolated synthetic file artifacts; no web tools. First child saves synthetic output/continuation, then exits. Structural checks publish its checkpoint; only then can parent review and a second independent child start. Parent ownership of assignments and batches must be visible in saved task manifests.

Acceptance: separate contexts; compact manifests only; request traces prove zero overlapping inference generations; parent waits; safe file references; no shared global changes. Test malformed JSON, simulated failure/restart, oversized synthetic results, unresolved synthetic candidate, last-valid-checkpoint preservation and failed-log retention. Do not fabricate successful recovery results. Weight/cache reuse may be measured but is never assumed. Exact test code/runtime implementation is not part of this revision.

## G3 — STEP05 on recorded evidence

Requires approved G2 outcomes, versioned task prompts/contracts, supplied recorded evidence and explicit PoC approval. Operate on isolated copies authorized for the experiment. Keep live search/fetch tools disabled unless separately approved; where 05.02/05.03 need absent evidence, record blocked/unresolved rather than inventing results. Exercise five task boundaries and independent review, provenance, possible duplicates, unresolved queue and compact continuation. STEP05 must never emit final `response_1.json`.

## G4–G6 — Full Request 1, matched benchmark, optimization

Full Request 1 needs supplied SP01–SP10 definitions and explicit live-search authorization. Later compare against a completed, supplied monolithic Muse baseline with model/provider/settings/scenario controlled where possible. Optimize only after measurements and approval. The 29-center reference is non-authoritative. Keep Request 1 support separate from Request 2 full verification/exact distances. Follow [roadmap gates](ROADMAP.md) and [benchmark metrics](BENCHMARK.md).

## Blocking inputs and decisions

- Native installed delegation capability and actual model/thinking/context request mapping are unknown.
- Baseline completion, final JSON, duration, coverage and evidence retention remain unverified; raw baseline artifacts were not supplied.
- SP01–SP10 authoritative definitions and the actual reference dataset are absent.
- Runtime transport, artifact schemas, Windows atomic publication, retry identity, no-progress policy and compact-manifest budgets need approval/design.
- Raw capture, bounded fetch, cross-call deduplication and actual backend weight reuse must be verified, not assumed.
- No current permission to audit runtimes, invoke inference/live tools, install extensions or change shared configuration is implied by this plan.
