# v1.0 evidence ledger

This ledger distinguishes direct arithmetic validation, model behavior, and environment-limited integration.

| ID | Evidence / measurement | Result | Status |
|---|---|---|---|
| V10-MANIFEST | v0.9 package manifest verification before v1.0 edits | 62/62 entries matched | PASS |
| V10-ARCHIVE | v0.9 manifest in preserved `archive-v0.9/` | 62/62 entries matched; archive bytes copied, never modified | PASS |
| V10-ISOLATION | Candidate-only direct runner, seed DB and isolated copies | Seed hashes unchanged; paths confined to package seed and `runs/`; live DB hash equal before/after this campaign | PASS (application-level) |
| V10-DISCOVERY | MCP `tools/list` on direct server | All nine expected tool names observed | PASS |
| V10-HELDOUT | Frozen nine-tool panel in `heldout-panel-v10.json` | Nine v3 receipts versioned 1.0.0-rc1; 9 positive results; independent exact controls 9/9; v3 receipt hashes 9/9; applicable active revisions 7/7 | PASS |
| V10-RESTART | Direct tool requests across fresh server process starts against shared disposable DB | Same approved revision records were readable across process restarts | PASS |
| V10-MISS | Unsupported power p=7 | Honest `status=miss`, valid v3 hash | PASS |
| V10-INVALID | Empty statistics; unknown send_email capability | Rejected with JSON-RPC invalid/unsupported query | PASS |
| V10-FRESH-CODEX | Explicit MCP use from ephemeral gpt-6-luna Codex CLI session | Tool selected, approval unavailable, call canceled pre-server; no receipt | HOLD |
| V10-NEUTRAL | Three neutral math tasks + one unrelated task | 0/3 RECUR choices; unrelated no call; one ordinary-model arithmetic answer incorrect | HOLD / failure retained |
| V10-REGRESSIONS | Existing repository test suite | 39 tests, 305 checks pass | PASS |
| V10-HISTORICAL | v0.9 verifier and historical receipt checks | `historical-verification-v10.log` reports pass=true and verifies 12 historical receipts | PASS |
| V10-INSTALL | Clean archive extraction, install/run check | Final ZIP (member count in `release-archive-sha256.json`) extracted into a fresh folder; 9/9 direct panel, v3 receipts, exact checks, miss/invalid controls, neutral check and package verifier passed. Raw clean-install outputs are retained. Earlier broken packaging attempt retained. | PASS |
| V10-SAVINGS | Matched successful end-to-end model/RECUR comparison | Not measured; model calls blocked by approval, no successful candidate arm | HOLD; no savings claim |

## Measurements

Direct panel wall times and exact receipts are retained in `qualification-isolated-panel-v10-raw.json`; exact arithmetic and provenance checks are in `qualification-independent-verification-v10.json`. Neutral prompt raw JSONL, actual runtime usage fields, and externally measured elapsed times are in `neutral-codex-v10-raw.json`. Missing token counts are not estimated. Direct tool receipts do not expose internal timing for power sums; that field is unavailable.

Known ordinary model failure: neutral prompt `sum_{k=1}^{1009} k^4` returned 210,017,202,225,923. Independent arbitrary-precision summation and Faulhaber control both yield 209,682,051,448,633. This error is retained, not corrected in the raw answer.

Historical incident and all earlier failures remain in `archive-v0.9/qualification-failures.json`, `live-db-restoration.json`, and associated raw files. The prior restoration’s byte snapshot limitation remains explicit.
