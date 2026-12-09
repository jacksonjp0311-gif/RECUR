# Final supervised qualification continuation — 2026-12-09

This continuation supersedes the earlier same-day HOLD only for the new isolated run below. The original HOLD report and its blocked `approval_policy=never` attempt remain unmodified.

## Results

- Existing RC1 archive: PASS, 140 ZIP members; SHA-256 `fdefc62f1d01cd7f416e6228f5897ee3f8d928cc758b88a9c27dbee0a00c12f5`; internal 139-entry manifest and archived v0.9 62-entry manifest verified.
- Fresh supervised interactive nine-tool panel: PASS. Session `01a25a22-3fd6-7eb2-8d24-b0a632981ae3`, GPT-6 Luna, disposable candidate DB, nine one-call MCP approvals. Independent exact controls 9/9; v3 receipt hashes 9/9; all seven returned revisions active.
- Process/session restart persistence: PASS. New session `01a25a2d-1da9-7070-80fc-ed6cf5cca063`, new MCP process, same isolated DB. Unseen p=4, n=353 returned `1104013007153`; independent exact sum agrees; v3 receipt SHA-256 `9263ac85433176ae43c50f033592fb4c5ab7fa058720a41746ea25170f90b9e1`; active revision matches panel.
- Clean archive extraction, direct panel, independent verifier, negative controls: PASS. Seed hashes unchanged.
- Regressions/historical checks: PASS. 39 tests, 305 checks; v0.9 verifier passes with its historical `byte_restore_unavailable: true` limitation retained.
- Saved configuration: PASS. Global policy remains `never`; saved live RECUR and Perci registrations remain enabled. The successful sessions used invocation-only `-a on-request`, per-call approval, and candidate-only database paths. No folder trust prompt appeared. No live or Perci MCP call was made.
- Ancillary session failures retained: the panel session’s local memory-index grep could not start and a `node_repl` panel read failed; an individually approved read-only `Get-Content` then loaded the frozen panel. No alternate mathematical capability was called and no database was touched by these attempts.
- Physical live database post-run file hash: HOLD; file remained open by its existing server process. The attempt made no live tool calls. No physical hash equality is claimed.
- Spontaneous routing: HOLD; prior neutral result remains 0/3 selections with one wrong ordinary-model answer. Computational savings: HOLD; no matched baseline was run and no savings are claimed.

## Preserved artifacts

- `interactive-success-rollout-v10.jsonl` and `interactive-independent-verification-v10.json`
- `restart-session-rollout-v10.jsonl` and `restart-independent-verification-v10.json`
- `clean-package-reproduction/` contains the fresh-extract raw panel, exact verification, negative controls, and neutral verification.
- `interactive-never-policy-failure-rollout.jsonl` preserves the first denied attempt; no global approval setting was changed.
- `SUPERVISED-FINAL-QUALIFICATION-2026-12-09.md` preserves the prior HOLD report.

The isolated results qualify functional and supervised integration readiness for human release review. They do not qualify spontaneous adoption or computational savings.
