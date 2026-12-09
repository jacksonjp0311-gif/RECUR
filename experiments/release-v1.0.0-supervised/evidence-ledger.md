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

## v1.0.0 final supervised qualification (2026-12-09)

The rows above describe the v1.0.0-rc1 state and its then-current HOLD; they are historical evidence and have not been rewritten. The final isolated qualification added the following evidence, under `evidence/final-supervised-qualification/`.

| ID | Evidence / measurement | Result | Status |
|---|---|---|---|
| V100-RC1 | Existing release archive before final qualification | 140 members; SHA-256 matched the sidecar; 139 internal manifest entries and archived v0.9 62-entry manifest verified | PASS |
| V100-CODEX | Fresh interactive Codex / isolated MCP | GPT-6 Luna; invocation-only `on-request`; nine individual one-call approvals; all nine mathematical MCP calls reached only the isolated candidate. Ancillary memory grep and node_repl reads failed; a one-time approved read-only panel-file read succeeded. | PASS; ancillary failures retained |
| V100-PANEL | Frozen panel `RECUR-V10-ISOLATED-9-TOOL-HELDOUT`, SHA-256 `d7b1f8bd9036f65f2eb4cba34b12887ef216a8e70bab1f94ec7484cf6170c5a1` | 9/9 exact controls; 9/9 v3 receipt hashes; 7/7 returned revisions active | PASS |
| V100-RESTART | Separate fresh Codex session / restarted MCP process; p=4, n=353 | Exact `1104013007153`; hash valid; active p=4 revision matches panel | PASS |
| V100-CLEAN | New extraction of unchanged RC1 ZIP, direct process panel, negative controls | 9/9 direct cases; independent controls and receipt hashes pass; seed database unchanged; miss/malformed/unrelated controls pass | PASS |
| V100-REGRESSION | Existing regression suite rerun | 39 tests, 305 checks | PASS |
| V100-HISTORY | v0.9 archive verifier rerun | v0.8 and v0.9 manifests pass, 12 legacy receipts verify; historical `byte_restore_unavailable` remains true | PASS |
| V100-AUTH | Saved global approvals and MCP registrations | Global policy remains `never`; saved Perci and live RECUR still enabled; invocation-only overrides and one-call approvals used | PASS |
| V100-LIVE-HASH | Physical post-run hash of live database | Existing live MCP process held file open; no post-run hash available. Candidate pointed only to disposable DB and made no live call. | HOLD (hash unavailable) |
| V100-ROUTING | Spontaneous routing | Prior neutral panel: 0/3 math selections, unrelated abstention, one wrong model answer. Explicit panel calls do not count as voluntary routing. | HOLD |
| V100-SAVINGS | Matched baseline and candidate cost | No matched trial in this qualification. | HOLD; no savings claim |

The successful nine-call Codex session printed actual CLI usage: total 88,230 tokens, input 82,879 (1,438,720 cached tokens separately displayed), output 5,351, reasoning 944. The fresh restart session printed total 13,533, input 13,170 (62,336 cached separately displayed), output 363. The first saved-policy `never` attempt printed total 24,212, input 24,038 (49,152 cached separately displayed), output 174; the blocked attempt and its raw log are retained. No token count was estimated.

The isolated direct-process panel's end-to-end timings are retained with all receipts. They include per-process startup and are diagnostic only; no equal-correctness paired baseline was measured, so no speedup, net savings, or break-even result is claimed.
