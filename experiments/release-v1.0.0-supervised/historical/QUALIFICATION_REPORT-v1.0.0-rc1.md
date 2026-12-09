# RECUR v1.0 supervised release candidate â€” qualification report

**Status: HOLD for supervised v1.0 integration readiness.** No deployment or publication was made.

## Milestone verdicts

| Milestone | Verdict | Evidence |
|---|---|---|
| v0.9 preservation | PASS | Original v0.9 package and the archived copy both contain the verified 62-entry manifest; see archive verification record. Previous incident log is preserved. |
| Isolated package/interface | PASS for local process isolation | Candidate code and dependencies are packaged locally. The test runner only reads package `seed-db`, clones it to disposable `runs/` paths, and rejects paths outside that run root. Seed hashes are unchanged before/after. Live database read-only SHA-256 matched this campaignâ€™s pre/post check. This is application-level isolation, not an OS sandbox. |
| Nine direct MCP capabilities | PASS | All nine tools were discovered; nine positive calls on one disposable DB across newly started server processes. Independent exact controls all passed; all v3 receipt hashes and applicable active revisions passed. Per-case database hashes were unchanged. See `qualification-isolated-panel-v10-raw.json` and `qualification-independent-verification-v10.json`. |
| New-input generalization | PASS, scoped | Fourth-power formula at n=349 and Lagrange interpolation on four new nodes verified. Changed x/RHS/bounds for several other operations reused stored object keys; derivative and probability reused exact keys. Sqrt/statistics are deterministic calculators, not evidence of acquired knowledge. See panel classifications. |
| Miss/invalid/unrelated controls | PASS at protocol level | Power p=7 returned a v3 `miss` receipt with valid exact receipt hash. Empty statistics and unknown `send_email` capability returned invalid/unsupported errors. A neutral unrelated Codex request made no MCP calls. |
| Fresh Codex MCP integration | HOLD | One explicit-call smoke selected the candidate tool but the noninteractive CLI canceled it because interactive approval was unavailable; server call did not execute and no receipt resulted. Existing approval settings were not changed. |
| Neutral voluntary selection | HOLD / negative evidence | Fresh gpt-6-luna sessions selected RECUR on 0/3 neutral math prompts and 0/1 unrelated prompt. The ordinary model gave a wrong fourth-power sum for n=1009; independent exact summation found 209,682,051,448,633, not 210,017,202,225,923 (an overstatement of 335,150,777,290). Other two math answers were exact. This is not forced-adoption evidence. |
| Regression and historical receipts | PASS | Full suite: 39 tests, 305 checks. v0.9 verifier: the saved output verifies the v0.8 and v0.9 manifests, 12 historical receipts, lifecycle misses, malformed rejection, panel and review-history outcomes. |
| Clean-package installation | PASS | Final ZIP (member count recorded in `release-archive-sha256.json`) extracted into a new directory; all nine direct calls, independent controls, negative tests and package verifier passed. The two earlier build defects were fixed and preserved. |
| Efficiency / savings | HOLD / unmeasured | Direct-process latency includes Python/server startup. The successful source-package panel median was recomputed from the preserved raw times; clean-extract replay was also exact. Codex candidate calls were approval-blocked. No matched successful model-vs-RECUR cost baseline exists; no inference savings claim is made. |

## Direct panel measurement

The immutable direct panel uses one shared copy of the isolated v0.9 research database. The packaged ZIP clean-extract replay independently repeated the nine calls and verifier checks. Each JSON-RPC operation ran in a newly started Python MCP server process, so approved revision state was read after process restarts. All nine calls returned `status=pass`, v3 receipt `version` fields matched `1.0.0-rc1`, independent exact controls matched, v3 SHA-256 checks passed, and the seven receipt revision IDs matched active admitted revisions in the relevant store. Sqrt and statistics have no stored procedure revision, as expected.

External end-to-end includes MCP server process startup: 487,914,200-543,869,800 ns; median 501,686,300 ns. Internal tool elapsed values are 92,200-748,700 ns on eight receipts; the reviewed power-sum receipt does not expose internal computation time. Model token usage is not applicable to these direct subprocess calls. The seed database hashes before and after match; all per-case shared database hashes are unchanged.

## Codex neutral prompt panel

The saved raw JSONL records contain four separate `codex exec --ephemeral --ignore-user-config -m gpt-6-luna` runs, each with a temporary MCP override pointing only at its own disposable candidate DB. The 3 math prompts and unrelated prompt made no MCP calls. Runtime reported one completed turn per session; exact API model-call counts are unavailable; input/output tokens were 19,743-19,760 / 56-122 for math prompts and 19,733 / 95 for the unrelated prompt. External session latency was 4,683,971,300-7,735,241,800 ns. Runtime-reported usage per session is preserved in `neutral-codex-v10-raw.json`; input/output counts are actual emitted fields, not estimates. The fourth-power response was incorrect. The explicit approval smoke is separate and excluded from voluntary-selection counts.

## Preserved packaging defect

The first ZIP extract could not initialize because its server imported the archived v0.7 schema module, which itself imported a historical v0.6 module omitted from the candidate package. The runtime dependency was removed by freezing the nine schemas in a local JSON file. Receipt generation now uses a separate v1.0 module copy; the archived v0.9 receipt verifier remains byte-compatible. A second packaging error omitted the manifest from the ZIP; the final ZIP explicitly includes it. Both are captured in the installation failure record; the later clean extract and checks passed.

## Isolation and incident handling

At the start of this v1.0 work, the live database SHA-256 was `46f605e6026470ad1001545def24076db5c7e8c124384ebe32d08333048dfbf8` (24,576 bytes). The end hash is recorded in `live-isolation-v10.json`. No live MCP tool was called. The v0.9 historical incident concerning event rows 46â€“47 remains unaltered in the preserved archive; its record states that a pre-run byte snapshot was unavailable, so it cannot claim exact byte-for-byte restoration across that earlier event.

## Limitations and release gate

This is a fixed mathematical query server; candidate admission remains human-reviewed. Direct exactness does not demonstrate model adoption, learned acquisition, or cost savings. Codex approval-mediated MCP execution was not completed in the noninteractive environment. The clean extracted package test passed. Successful interactive Codex MCP calls in individually approved fresh sessions remain necessary to remove the integration HOLD. Do not deploy or publish from this RC without review.
