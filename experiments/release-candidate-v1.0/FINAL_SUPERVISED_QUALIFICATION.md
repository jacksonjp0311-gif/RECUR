# RECUR v1.0.0-rc1 — final supervised qualification attempt

Date: 2026-12-09 (America/New_York)

## Verdict

- **RC1 archive integrity: PASS.** The existing archive remains unchanged: 140 ZIP members (139 internal manifest entries), SHA-256 `fdefc62f1d01cd7f416e6228f5897ee3f8d928cc758b88a9c27dbee0a00c12f5`, matching `release-archive-sha256.json`. The nested v0.9 evidence has 62 manifest entries and was previously verified. No archive member, historical receipt, or incident record was changed.
- **Regression and historical checks: PASS.** `python -B -m unittest discover -v`: 39 tests, 305 checks, exit 0. `python -B experiments/release-candidate-v0.9/verify_package_v09.py`: exit 0; v0.8/v0.9 manifests, 12 legacy receipts, and prior qualification evidence verified. The verifier explicitly retains the v0.9 live restoration limitation (`byte_restore_unavailable: true`).
- **Fresh supervised interactive integration: HOLD.** A fresh `codex -m gpt-6-luna` TUI was started with an invocation-only isolated candidate MCP configuration. Before a prompt could run, Codex requested a repository-folder trust decision and warned that it would be saved. That would change a user authorization/trust setting. The decision was declined and the TUI closed; no approval setting was relaxed or bypassed. Consequently this attempt made no model request, candidate MCP call, receipt, or timing measurement.
- **Nine-tool fresh-session qualification/persistence: HOLD.** The prior RC1 package contains direct isolated-process and earlier Codex evidence (see `QUALIFICATION_REPORT.md` and archive verifier), but this requested final fresh interactive session was not completed. This attempt cannot be counted as a new supervised pass.
- **Matched baseline versus tool-assisted savings: HOLD.** No paired trials ran in the fresh sessions, so no new paired correctness, latency, token, overhead, or break-even result exists. No savings claim is made.
- **Voluntary routing: separate prior result.** The existing RC1 evidence records 0 RECUR calls on 3 neutral mathematical prompts and no unrelated calls. This is not a fresh interactive measurement in this attempt.
- **Clean-install/historical package checks: PASS as recorded in RC1.** `release-archive-sha256.json` records a clean extraction with successful package verification, nine-tool panel, independent receipt/revision verification, negative controls, and neutral verifier. This final attempt did not modify or rebuild RC1.
- **Live database / Perci / registrations: unchanged by this attempt.** No live RECUR tool call was made. The live MCP and Perci registrations still appeared enabled in the ordinary `codex mcp list` readback. The live database was locked by its existing MCP process during the attempted physical post-run `Get-FileHash`, so a comparable post-run physical hash was unavailable. Pre-run hash recorded for this campaign: `46f605e6026470ad1001545def24076db5c7e8c124384ebe32d08333048dfbf8` (24,576 bytes). Do not interpret the locked-file error as a successful post-hash comparison.

## Supervised session attempt evidence

The effective invocation listed `recur_research_v10` pointing at `runs/final-supervised-qualification/codex-shared/research-db/math.db`; invocation-only overrides disabled the saved `recur_math` and `perci` servers for that attempted session. A readback showed candidate enabled and those two servers disabled in the invocation. The normal persistent registration readback afterward showed saved `recur_math` and Perci enabled. No persistent Codex settings were edited.

The TUI displayed: “Trust this folder? Codex can read, edit, and run files here, subject to your permission settings. Folder settings can run code automatically, even without a model request. Your trust decision will be saved.” The trust prompt was declined. Raw console tool output is retained in the Codex run transcript; no model/tool transcript exists because no task was submitted.

## Release disposition

Keep `v1.0.0-rc1` and all historical evidence intact. Do **not** label the final supervised integration gate passed, and do not prepare a new final release package on this evidence. The user-requested human review is needed to decide whether to authorize this repository folder's ordinary Codex trust prompt or provide another already trusted isolated workspace. This is a HOLD, not a correctness failure in RECUR.
