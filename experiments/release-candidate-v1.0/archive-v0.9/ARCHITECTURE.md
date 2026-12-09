# v0.9 architecture and trust boundaries

v0.9 branches the v0.8 isolated SQLite research database and retains its nine bounded MCP query tools. No procedure is stored as executable code. Existing exact formulas/certificates continue to be evaluated by fixed, typed arithmetic routines. Candidate review and database admission remain distinct from query calls.

## Exact-value transport

The server adapts legacy arithmetic receipts to schema `recur.math.v3` at the MCP boundary. Exact integer-valued result/input metadata is serialized as canonical base-10 strings. Fractional values are reduced rational strings (`p/q`); integral rationals are decimal strings. Timing, JSON-RPC IDs and opaque provenance hashes are metadata and remain unchanged. The receipt hash covers the v3 row using compact sorted-key UTF-8 JSON.

The adapter does not mutate stored historical receipts. The verifier branches by schema: v2 records are checked against their original bytes/encoding contract, while v3 records use the v3 representation. Python and JavaScript tests cover parse/serialize round trips, normalization and receipt-hash verification, including integers larger than JavaScript's exact Number range.

## Review and persistence

The v0.9 candidate database is a local branch, not the live DB. Five records were admitted only after the user's explicit v0.9-isolated approval: polynomial identity, rational inverse, derivative, integral, and finite-distribution moments. Typed admission receipts and revision links are preserved. A supplemental `review-provenance.db` carries immutable revision IDs for the polynomial and inverse stores, whose legacy schemas did not expose provenance in query receipts. All admitted-procedure query receipts are checked against active revisions after process restart.

A missing lookup remains an honest miss. Tests and analysis scripts use temporary copies and exact arithmetic; no code-bearing procedure execution or automatic promotion exists. Query MCP tools cannot admit or revoke knowledge.

## Evidence boundaries

A procedure certificate proves its stated mathematical identity; it does not by itself prove generalization or correct tool routing. The frozen panel, misses, malformed requests, unrelated prompts, raw receipts, independent answers and failures are retained. The first fresh qualification thread unexpectedly called live `recur_math` for its power sum; a neutral prompt also selected that endpoint. Its two new query receipt rows were identified and removed from the live event table, preserving all earlier events and formula rows. Original database file bytes cannot be compared because no pre-run snapshot exists; this remains a release HOLD. The temporary v0.9 registration was removed after qualification.

Neutral selection was 0/3 for the v0.9 MCP and 1/3 for the legacy live RECUR MCP; Perci was selected for all three math prompts. The unrelated request triggered no tools. Token counts are unavailable, and thread wall times/tool markers are not matched computational-cost measurements. A fresh Codex session tested cross-session retrieval; do not equate a receipt/cache hit with learning.
