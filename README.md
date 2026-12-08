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
