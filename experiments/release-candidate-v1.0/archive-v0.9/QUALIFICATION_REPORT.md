# RECUR v0.9.0-rc1 qualification report

## Verdict

**Functional isolated candidate: PASS. Supervised v1.0 readiness: HOLD.** This qualification adds no mathematical domain. Deployment and publication were not performed.

## Milestones

| Area | Result | Evidence |
|---|---|---|
| Historical preservation | PASS | v0.8 SHA-256 manifest passed before and after; 12 v0.8 lifecycle receipt bytes verify under v2 without rewrite; historical v0.4–v0.8 replay scripts pass. |
| Exact JSON values | PASS | `recur.math.v3`; canonical decimal integer strings and reduced rational strings. Six tests cover Python/Node round trips, >2^53 integers, receipt hashing, nine-tool discovery, revision persistence, and v2 backward verification. |
| Acquisition/review | PASS | Five candidate certificates independently rechecked and explicitly approved for isolated v0.9 only. Five original/v3 admission receipts, plus two polynomial/inverse provenance revisions, hash-verified. |
| Frozen nine-tool panel | PASS | 9/9 independent exact answers, 9/9 valid v3 receipts, seven active stored-procedure revisions matched. A second MCP process repeated all nine with identical answers/revisions. |
| Fresh Codex retrieval | PASS with retained contamination | A fresh GPT-6 Luna session used all nine isolated MCP tools on the fresh panel; 9/9 exact controls and receipts, 7/7 active revision links. Earlier thread routed p4 to live `recur_math`; kept and marked contaminated. A separate isolated fresh-session p4 call passed. |
| Honest misses and invalids | PASS | Seven post-admission misses across unsupported stored records; nine malformed requests and one unknown tool rejected in disposable clones. |
| Voluntary routing | HOLD for RECUR v0.9 | Three neutral math prompts selected v0.9 zero times; one selected legacy live RECUR and Perci verification; two selected Perci. Unrelated plant prompt made no MCP calls. |
| Cost and inference | HOLD / unavailable | No matched direct-computation baseline or tokens. External local MCP batch times and Codex thread/tool-marker timings are recorded, but they do not establish net savings. |
| Live database preservation | HOLD | Two rows written by the accidental live tool selections were preserved and removed. Formula rows and prior event rows matched; current file hash remained stable after cleanup. No pre-run file hash/snapshot existed, so byte-for-byte restoration cannot be proven. |

## Timing and inference data

- MCP process startup plus frozen nine-call batch: **203,159,100 ns**.
- Second fresh MCP process plus same batch: **169,117,600 ns**.
- Fresh Codex nine-call thread: **53,866 ms**; individual MCP tool-marker durations are in `fresh-session-verification-v09.json`.
- First contaminated Codex thread: **49,683 ms**; separate isolated p4 rerun: **10,581 ms**.
- Neutral prompt thread times: 12,236 ms, 13,484 ms, 10,871 ms, and 4,440 ms.
- Tool-reported internal `elapsed_ns` is present for eight of nine panel operations; power sum did not supply it.
- Input/output/reasoning token counts and matched end-to-end cost baseline: **unavailable**. No savings claim is made.

## Generalization limits

Seven capabilities were exercised with changed input values or query parameters. Derivative reused its exact reviewed coefficient key, and probability moments reused the exact reviewed finite distribution; no cross-key generalization is claimed for those capabilities. The package does not claim general model learning.

## Preservation incident

The first directed Codex thread used live `recur_math` for p4 `n=173`, despite the isolated candidate registration. A neutral p4 prompt later selected the live endpoint for `n=1009`. The live tool logged the two query receipts as event rows 46 and 47. Both exact rows were captured in the package, then removed. Event rows 1–45 and formulas were verified unchanged; live file SHA-256 after cleanup is recorded in `live-db-restoration.json` and was rechecked stable. Since there was no pre-run DB snapshot/hash, the live DB preservation milestone remains HOLD. The temporary v0.9 registration was removed; Perci and authorization settings were not changed.

See [`README.md`](README.md) for reproduction and local isolated installation/removal instructions, [`ARCHITECTURE.md`](ARCHITECTURE.md), [`evidence-ledger.json`](evidence-ledger.json), [`qualification-failures.json`](qualification-failures.json), and [`V1_READINESS_CHECKLIST.md`](V1_READINESS_CHECKLIST.md).
