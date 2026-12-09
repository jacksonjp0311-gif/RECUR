# RECUR

**Reusable Evidence and Computation Under Review**

A CPU-only mathematical memory and verification research system. Verified mathematical procedures can be retained, queried across fresh processes, and revised under explicit human review.

## Current checkpoint: v1.0.0-rc1

- Nine direct MCP tools: PASS (exact answers and verified receipts).
- Regressions: 39 tests / 305 checks passed in local qualification.
- Fresh supervised Codex integration: HOLD (interactive trust/approval boundary).
- Voluntary tool selection and matched computational savings: HOLD.

[Public candidate](experiments/release-candidate-v1.0/README.md) | [Installation](experiments/release-candidate-v1.0/INSTALL.md) | [Evidence](experiments/release-candidate-v1.0/QUALIFICATION_REPORT.md) | [Publication notes](experiments/release-candidate-v1.0/PUBLICATION_NOTES.md)

The candidate is isolated research software, not a live integration or autonomous learning claim. Perci remains separate.

## Historical baseline

# RECUR
**Reusable Evidence and Computation Under Review**

A CPU-only experimental library for reusable mathematical identities. Developed separately from Perci and PEGASUS. The research question is whether a verified procedure can replace repeated computation without sacrificing correctness.

## Evidence

- 200/200 synthetic sum-of-squares queries matched direct computation; median 100.0181 ms direct, 53.5358 ms exact-answer cache, 0.0752 ms formula. Excludes acquisition and persistence overhead.
- 12/12 fresh calculations verified with Perci's independent exact arithmetic CLI; median engine time 91 microseconds, 0.3705 s total including launches.
- Three predefined identities persisted in 428 bytes; fresh-process evaluation matched 90/90 unseen inputs, abstained on four unsupported cases. 16.63 ms loading plus recall versus 59.24 ms direct. No model inference.

These are narrow research experiments, not evidence of autonomous discovery, general learning, API savings or live agent integration.

## Run

Python 3, standard library only. From a new working directory copy the scripts under experiments and run pilot.py; restart_pilot.py seed needs a fresh directory without the saved library. Then run restart_pilot.py test in a fresh process. The optional Perci test requires the existing local arithmetic CLI.

## Research next steps

Review mathematical candidates independently, distinguish acquisition from repeat retrieval, measure all overhead, compare cold and ordinary cache baselines, and record rejected hypotheses. Keep authorization and system policy separate. No automatic promotion, shell execution, or model integration is implemented.

## Contents

experiments/: original scripts and synthetic results.

The standalone CLI: python recur.py sum_squares 494. It emits a named RECUR mathematical result receipt. Run python test_recur.py to check the bounded operations. It does not alter Perci or register as an agent tool.

## RECUR 0.2.0: certificate library and math-only MCP experiment

The standalone Python implementation now supports integer power sums for exponents 1 through 8. It validates supplied rational polynomial coefficients by proving P(0)=0 and P(n)-P(n-1)=n^p coefficient by coefficient. An explicit human-operated review command stores only valid identities in SQLite. Each query records a named result receipt; a missing identity returns a miss, not an invented result. No external command execution, policy decisions, autonomous actions, or model training are included.

Example: python math_library.py --db math.db review 2 0 1/6 1/2 1/3
Then: python math_library.py --db math.db query 2 100
Run the experimental stdio endpoint with python math_mcp.py --db math.db. It exposes only recur_power_sum. This endpoint was tested by a local protocol client; live Codex integration has not been tested or installed.

Tests: python -B test_math_library.py; python -B test_math_mcp.py; python -B test_recur.py. The acquisition test verifies cold miss, supplied candidate admission, reopen, 100 fresh results, rejection of a false formula and an unknown power miss. This is independent of Perci at runtime. Candidate generation remains human-supplied; no token or inference savings are claimed. The earlier experiments used Perci (MIT OR Apache-2.0, James Paul Jackson) as a separate verifier; this implementation is newly written, not a clone of its source or policy engine.
