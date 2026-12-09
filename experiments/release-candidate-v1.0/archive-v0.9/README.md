# RECUR v0.9.0-rc1 — supervised v1.0 qualification candidate

This isolated candidate qualifies the existing nine-tool architecture and introduces canonical exact-value receipt serialization (`recur.math.v3`). It does not add a mathematical domain. The database is a branch from v0.8, and its approved interpolation and fourth-power records are preserved. Live RECUR, Perci, production databases, authorization controls, deployment and publication remain unchanged.

## Milestone status

| Milestone | Status | Evidence / limitation |
|---|---|---|
| v0.8 archive integrity | PASS | `verification-v08.json` package manifest: 36 files, zero mismatches before v0.9 work. |
| Canonical receipt schema | PASS (implementation tests) | Integer result strings, reduced rationals, versioned v3 hashes; legacy v2 verification remains supported without rewriting bytes. |
| Python and JavaScript round trip | PASS (local tests) | `326603923317252010`, `9007199254740993`, a 39-digit integer, and reduced fractions; Node verifies a v3 SHA-256 and parses the >2^53 power result with BigInt. |
| Missing procedure certificates | PASS (proposal verification) | Five candidates independently checked using standalone `Fraction` arithmetic. |
| Human review / admission | PASS | User explicitly approved all five proposals for isolated v0.9 only. Five admission receipts and v3 wrappers are preserved in `five-candidate-admission-receipts.json`. |
| Nine-tool positive mixed-domain qualification | PASS | Frozen nine-case panel passed in a restarted process with independent exact controls, 9/9 v3 hashes, and 7/7 active revisions for stored procedures. Separate fresh process repeated all nine passes. |
| Fresh Codex sessions | PASS with one retained contamination | One new GPT-6 Luna session completed all nine calls but routed p4 to live `recur_math`; that thread is contaminated and retained. A separate fresh session called the isolated p4 tool, and a second fresh session passed 9/9 isolated v3 calls on varied unseen values. |
| Voluntary selection | HOLD for v0.9 adoption | In three neutral math sessions, no v0.9 MCP tool was selected; one prompt used legacy live RECUR and all three used Perci. The unrelated prompt made no tool calls. |
| Historical regressions and replays | PASS | 39 repository tests / 305 checks; v0.4–v0.8 replay logs pass in `historical-replays-v0.9.log`. |
| Latency / model inference usage | HOLD / unavailable | External MCP process-plus-batch and Codex thread/tool-marker times are recorded. Token counts and a matched cost baseline are unavailable, so no savings claim is made. |
| Live DB preservation | HOLD | The contaminated live p4 query and neutral legacy selection inserted event rows 46–47. Their exact receipts are preserved, and only those two rows were removed; formula rows and earlier events are verified unchanged. No pre-run DB file snapshot exists, so byte-for-byte restoration cannot be confirmed. |
| Supervised v1.0 readiness | HOLD | Functional isolated qualification passes, but voluntary candidate selection is not observed and live DB file-level preservation is unprovable after the recorded side effect. Review the incident evidence before any deployment/publication. |

## Exact wire and receipts

`exact_receipts_v09.py` uses canonical decimal strings for exact integers and reduced `p/q` strings for non-integral rational values. Transport IDs and timing metadata remain numeric. Receipt hashes use sorted-key compact UTF-8 JSON. `verify_receipt` accepts legacy `recur.math.v2` receipts using their historical canonical bytes and verifies v3 receipts without converting or rewriting the input.

## Candidate review gate

Five records lacked approved entries in the branched v0.8 stores: polynomial factorization `x^2-1`, a 2x2 rational inverse, one derivative, one rational integral, and one finite distribution moment certificate. `independent_candidate_checks.py` verifies the identities without importing RECUR library code. `pending-reviewed-candidates.json` is preserved as the pre-admission proposal artifact; explicit approval, certificate recheck and the five admission receipts are recorded in `human-review-and-admission-verification.json` and `five-candidate-admission-receipts.json`. The one-shot admission helper refuses to run again after those receipts exist.

## Reproduction

Run the full suite with `python -B -m unittest discover -v`, the standalone proposal checks with `python -B experiments/release-candidate-v0.9/independent_candidate_checks.py`, and the post-admission panel verifier with `python -B experiments/release-candidate-v0.9/verify_mixed_panel_v09.py`. The MCP server `math_mcp_research_v09.py` requires an existing isolated `research-db` directory; never point it at the live database. Historical regressions/replays pass. The v0.9 package is functionally qualified for review, while supervised v1.0 readiness remains HOLD for the explicitly documented routing and preservation limitations.

## Local supervised installation instructions

These commands register only the isolated research candidate for a local Codex session. Use the explicit v0.9 database path; do not point it at `%LOCALAPPDATA%\RECUR\math.db`. This is a temporary registration for review, not production deployment:

```powershell
codex mcp add recur_research_v09 -- <LOCAL_USER_HOME>\AppData\Local\Programs\Python\Python312\python.exe -B <LOCAL_USER_HOME>\RECUR\experiments\release-candidate-v0.9\math_mcp_research_v09.py --research-db-dir <LOCAL_USER_HOME>\RECUR\experiments\release-candidate-v0.9\research-db
codex mcp list
# After supervised review, remove the temporary registration:
codex mcp remove recur_research_v09
```

The candidate requires the nine-tool prompt-level MCP approval process already configured in Codex. Do not change that policy to run this checklist.

Do not deploy or publish this candidate. Review the candidate proofs, then the frozen-panel and fresh-session evidence, before considering supervised v1.0 readiness.
