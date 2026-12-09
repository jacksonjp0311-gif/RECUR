# Supervised v1.0 readiness checklist (v0.9 candidate)

- [x] Verify v0.8 package hashes before v0.9 changes (36 files; zero mismatches).
- [x] Keep a branched isolated research DB; preserve source checkpoints and receipts.
- [x] Implement v3 canonical exact integer/rational wire values.
- [x] Verify Python and Node round trips, large integers, reduced fractions, v3 receipt hashes, and historical v2 verification.
- [x] Independently derive and check proposals for the five empty procedure stores.
- [x] Obtain explicit human review for each proposed record (all five approved for isolated v0.9 only).
- [x] Admit only approved records to the isolated v0.9 DB and preserve receipts.
- [x] Freeze mixed-domain panel and exact answer key outside Codex sessions.
- [x] Qualify all nine tools on unfamiliar valid inputs; preserve exact-key misses and malformed-input rejection.
- [x] Verify receipt hashes, active revisions, and persistence across actual process restarts and separate fresh Codex sessions.
- [x] Run neutral voluntary-selection prompts; retain missed opportunities, routing choices, and any contamination.
- [x] Run historical regression/replay suite (39 tests, 305 checks; v0.4-v0.8 replays pass).
- [x] Verify final v0.9 package manifest and v0.8 historical manifest.
- [ ] Review live DB side-effect/restoration limitation and voluntary-selection HOLD before considering supervised v1.0.
- [ ] Human review of complete evidence before deployment or publication.

No release/deployment approval is implied by checked implementation items.
