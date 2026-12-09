# Architecture

`math_mcp_research_v10.py` is a fixed JSON-RPC stdio interface exposing the same nine bounded mathematical methods as v0.9. The server imports its arithmetic and certificate modules from this package directory, and loads the frozen nine-tool schemas from `tool-schemas-v10.json`; it does not import from the repository checkout. It opens seven stores under the one required database directory. There is no dynamic import, candidate execution, automatic admission, or network capability.

`seed-db/` is a copy of the isolated v0.9 research database. The test client clones it into one disposable database per request. It writes pre/post hashes of the seed and run DB files and retains raw protocol responses. This is application-level path isolation, not an OS access-control boundary.

New receipts use `recur.math.v3` with `version: 1.0.0-rc1`; the archived v0.9 helper remains for historical receipt verification. Exact integers and rationals are serialized canonically as decimal and reduced fraction strings. Historical v2 and v3 receipt bytes remain under `archive-v0.9/` and are checked without rewriting.

## Final supervised v1.0.0 evidence

The v1.0.0 review package adds no mathematical domain or runtime feature. The final nine-case Codex qualification used a command-line-only candidate MCP registration pointing into a temporary extracted copy and a disposable research database. Per-call approvals were individually granted; the saved `approval_policy`, saved MCP registrations, Perci, and live database were not used or changed. A second fresh Codex process/session queried a previously unseen fourth-power input after restart and returned the same active reviewed revision. Raw rollout files and exact receipt verification are in `evidence/final-supervised-qualification/`.

This confirms the supervised functional path and process/session persistence for the measured cases. It does not establish spontaneous routing or computational savings. The historical neutral-choice failure and the unavailable current physical post-run live-database hash are retained in the final report and ledger.
