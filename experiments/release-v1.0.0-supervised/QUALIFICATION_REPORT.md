# RECUR supervised v1.0.0 — final qualification

Date: 2026-12-09. Scope: isolated candidate only; no deployment or publication.

## Verdict by milestone

| Milestone | Verdict | Evidence |
|---|---|---|
| Existing v1.0.0-rc1 archive and history | **PASS** | Before qualification, the 140-member ZIP hash matched its sidecar (`fdefc62f…00c12f5`); all 139 internal manifest entries and the nested v0.9 manifest (62 entries) verified. The RC1 ZIP and v0.9 incident archive remain unchanged. |
| Isolated candidate setup | **PASS** | The candidate server was configured to use only the disposable database under the extracted temporary workspace. Invocation-only overrides disabled saved `recur_math` and Perci for the test sessions; raw logs contain calls only to the named isolated candidate server. The ordinary post-run MCP list still shows the saved live RECUR and Perci registrations enabled. |
| Interactive nine-tool MCP panel | **PASS** | Fresh GPT-6 Luna session `01a25a22-3fd6-7eb2-8d24-b0a632981ae3`, panel `RECUR-V10-ISOLATED-9-TOOL-HELDOUT` (SHA-256 `d7b1f8bd…6170c5a1`): nine individual one-call approvals, nine successful candidate MCP calls, nine exact independent controls, nine valid v3 receipt hashes, and all seven returned revision IDs active in the disposable DB. |
| Restart persistence and unseen generalization | **PASS** | After the panel TUI and its MCP child exited, fresh session `01a25a2d-1da9-7070-80fc-ed6cf5cca063` started a new MCP process against the same disposable DB. `recur_power_sum(power=4,n=353)` returned `1104013007153`; independent summation agrees, the receipt hash verifies, and revision `626aafbfb9b76f3e5c0883d60c95baa8e87b3dfb8d78d6c5fa2dd486ef7b7f29` matches the active panel revision. |
| Clean installation and direct process panel | **PASS** | Extracted the existing archive into a new temp directory. Package verifier passed (139/139 entries and v0.9 archive 62/62); all nine direct fresh-process cases passed exact controls and v3 hashes; all applicable stored revisions were active; seed DB hashes were unchanged. Negative controls passed. |
| Historical regressions and receipts | **PASS** | Repository regression suite: 39 tests and 305 checks passed. v0.9 verifier passed; 12 legacy receipts verified. It continues to report `byte_restore_unavailable: true` for the historical live DB incident. |
| Global authorization and saved registrations | **PASS** | `<LOCAL_USER_HOME>\.codex\config.toml` still reports `approval_policy = "never"`; saved Perci and live RECUR registrations remain enabled. `-a on-request` was supplied only to the isolated Codex process, and each mathematical call received the one-time `Allow` choice. No trust prompt appeared, and no trust, global approval, or saved MCP registration was changed. |
| Physical live database hash comparison | **HOLD (measurement unavailable)** | The live database remained open by its existing process, so a post-run `Get-FileHash` could not read it. No request was sent to the live MCP and the candidate’s configured database path is in the disposable temp workspace. Pre-run hash on record: `46f605e6026470ad1001545def24076db5c7e8c124384ebe32d08333048dfbf8` (24,576 bytes). No post-hash equality is claimed. |
| Spontaneous routing | **HOLD / negative evidence retained** | The prior neutral panel selected RECUR on 0/3 math prompts and made no unrelated call. One neutral fourth-power result was wrong (`210017202225923` versus exact `209682051448633`). The new nine-tool calls were explicit qualification prompts and do not measure spontaneous selection. |
| Computational savings | **HOLD (not measured)** | No matched ordinary-model or conventional exact-computation baseline ran in this final qualification. No paired savings or break-even claim is made. |

## Interactive panel results

All receipts are `recur.math.v3`, version `1.0.0-rc1`. Raw receipt JSON and the individual approval/call turns are in `evidence/final-supervised-qualification/interactive-success-rollout-v10.jsonl`; independent checks are in `interactive-independent-verification-v10.json`.

| Case | Capability | Exact result | Receipt SHA-256 | Active revision |
|---|---|---|---|---|
| V10-01 | Fourth-power sum, n=349 | `1042948666655` | `0e2d07273e44f558c4015390d1f7cba4abd268d70c5d5e75a5301b89f006ec46` | `626aafbfb9b76f3e5c0883d60c95baa8e87b3dfb8d78d6c5fa2dd486ef7b7f29` |
| V10-02 | Polynomial evaluation | `153/16` | `2c5fa5cb2c954bb31f0c463784031764b4a19d525ba9693664a29156dc3e0fa0` | `1c21016ff11f29911aab3725404db146d62de6018615805a291ef4c14de0d1f2` |
| V10-03 | Rational linear solve | `[-73/35, 136/35]` | `61bb9e2d33cdc15303af1372cb3af05511c34121f169a76254d6b51c6edbad40` | `63fee6790c8af4e65f8fb5a4c11dc5db7f6b8934797b78bf50118e3f210781bd` |
| V10-04 | Exact square-root interval | pass; interval `[21/10,21/10]` | `53850c0bbb43a2afdf93d6e1ad90e939be41c427a95f9604faa5f1c321d7062d` | Not applicable; no revision field |
| V10-05 | Descriptive statistics | count `4`; mean `1/2`; population variance `53/100`; min `-3/5`; max `7/5` | `188a7564c12f99a88ccb4faf11b586cf8d478f97a1ad08358cd42a78fc9b22d2` | Not applicable; no revision field |
| V10-06 | Polynomial derivative | `[2,6]` | `3e879672e2e9661e8c99f1d1dbb10bafd5ee5e7aec9df74fa2685b9ef79f56d6` | `f3160b4dda86fa9440f8790c8eb6778d77c80d5e06beeaa2f7d6fdf7818ada4a` |
| V10-07 | Rational polynomial integral | `15` | `e5d3c602fc02ba549ae52f3116b971ad52f851991a495ff56050db1811ab4ffd` | `03b2b2534535ccc8f5d74384e503ef44e223ece058de9b379bd87c40b85dab18` |
| V10-08 | Probability moments | expectation `7/6`; second moment `11/6`; variance `17/36` | `51e95824cda4e0b61b0a91d97d8207ce3feca8e82bc043e5ad4db33e066f3f66` | `b70a23d7a26932ab3888801d84927483dd2c707bfb232621f8036de82515ac4f` |
| V10-09 | Rational polynomial interpolation | `[2,-1,0,1]`, degree `3` | `7830ac6fb3757c63b7961ccaaf9955d3561be9e9eb35ac7bbbe31ca51df327b6` | `17c9cbde5e85a963a2be3c545607c1e74865ceb588fe68d1146107638bc5fa2a` |

## Token and timing observations

Codex CLI printed actual token totals when the interactive processes closed. The nine-call panel session reported total `88,230`, input `82,879` (with `1,438,720` cached tokens separately displayed), output `5,351`, reasoning `944`. The restart session reported total `13,533`, input `13,170` (with `62,336` cached separately displayed), output `363`. The failed initial `approval_policy=never` session reported total `24,212`, input `24,038` (with `49,152` cached separately displayed), output `174`; that failure is preserved.

The clean direct-process panel includes per-case end-to-end timings in `clean-package-reproduction/isolated-panel-v10-raw.json`; those times include process startup and are diagnostic. They are not a matched comparison and do not establish computational savings. No unavailable token or cost measure has been estimated.

## Isolation and retained failures

The candidate MCP command in the successful interactive sessions pointed to the temporary extracted package and `runs/interactive/research-db`. The live `recur_math` and Perci servers were disabled only by command-line overrides for those invocations; the user config and saved registrations were not edited. All nine mathematical MCP calls in the raw session logs went to the isolated candidate; no alternate math tool was used. The same session also contains retained ancillary attempts to grep the local memory index (process launch failed), read the panel through `node_repl` (failed), and then a one-time approved read-only `Get-Content` of the panel. These did not compute results or touch a database. The existing live server held the live DB file open during post-run hash inspection; consequently the physical hash equality check remains unmeasured.

The initial session using the saved `never` approval policy was retained as a failed attempt; it correctly returned no receipt. The prior RC1 and v0.9 incident records, including restoration-byte limitations and earlier failures, remain present. This final report supersedes the RC1 readiness verdict for this package only; historical reports are preserved under `historical/`.
