<div align="center">

![RECUR — local cumulative computation](assets/recur-banner.svg)

**Verified mathematical memory for the AI you choose.**

[![Release](https://img.shields.io/badge/research-v1.0.0%20supervised-1f9e87)](experiments/release-v1.0.0-supervised/) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE) [![Runtime](https://img.shields.io/badge/runtime-Python%203.11%2B-3776ab)](experiments/release-v1.0.0-supervised/INSTALL.md)

[Quickstart](#quickstart) · [Architecture](#architecture) · [Evidence](#evidence) · [Research](#research)

</div>

## Knowledge should accumulate

RECUR is a local, CPU-powered mathematical memory system by **James Paul Jackson**. A compatible AI client can call its bounded mathematical tools via Model Context Protocol (MCP), retrieve an approved procedure, execute it exactly, and receive a hash-verifiable result. Knowledge survives process and session restarts without changing model weights.

The goal is computational ownership: retain verified experience locally and reuse it across models rather than repeatedly paying for rediscovery. The mathematical tool executes without a GPU, paid API, or Perci installation. The cost of agent inference itself is separate.

## Architecture

```text
AI client  ->  MCP query  ->  verified procedure library
                      |               |
                      |               v
                      |         local CPU execution
                      |               |
                      +<-- exact result + receipt

Missing procedure -> honest miss -> separate review queue
              -> independent verification -> approved admission
```

The implementation exposes nine mathematical capabilities for reviewed power sums, polynomial evaluation, linear solves, square-root bounds, statistics, derivatives, rational integrals, probability moments, and interpolation. Exact-key retrieval and new-input execution are distinguished in the evidence. Unsupported queries abstain; reviewed admission is separate from query execution.

## Quickstart

```sh
git clone -c core.autocrlf=false https://github.com/jacksonjp0311-gif/RECUR.git
cd RECUR/experiments/release-v1.0.0-supervised
python -B verify_package_v10.py
python -B run_isolated_panel_v10.py
python -B verify_panel_v10.py
python -B run_negative_controls_v10.py
```

Use Python 3.11+; the standalone runtime uses the standard library. The test copies the shipped seed database into a disposable directory. For MCP registration and manual startup, follow the [installation guide](experiments/release-v1.0.0-supervised/INSTALL.md). Review any new registration and keep existing permissions intact.

## Evidence

| Gate | Status | Evidence |
|---|---|---|
| Direct mathematical panel | PASS | 9/9 exact results and verified receipt hashes |
| Supervised interactive Codex | PASS | 9/9 exact calls; seven active stored revisions |
| Fresh-session restart | PASS | unseen fourth-power sum, valid receipt, same revision |
| Clean installation / regression | PASS | 39 tests, 305 checks reported locally |
| Live physical hash equality | HOLD | post-run hash unavailable in final supervised test |
| Spontaneous tool selection | HOLD | prior neutral panel 0/3 |
| Net computation savings | HOLD | matched cost experiment pending |

The public package preserves reviewed evidence and structured receipts with documented privacy limitations. It does not deploy production services, guarantee voluntary model selection, or establish general inference savings.

## Repository map

| Path | Purpose |
|---|---|
| [experiments/release-v1.0.0-supervised](experiments/release-v1.0.0-supervised/) | Current supervised edition, runtime, seed data, evidence |
| [Qualification report](experiments/release-v1.0.0-supervised/QUALIFICATION_REPORT.md) | Scope and qualification verdict |
| [Publication notes](experiments/release-v1.0.0-supervised/PUBLICATION_NOTES.md) | Public derivative identity and withheld material |
| [RC1 history](experiments/release-candidate-v1.0/) | Prior public release candidate preserved |
| [LICENSE](LICENSE) | MIT license |

## Research

RECUR implements a bounded part of the [Theory of Cumulative Computation](https://github.com/jacksonjp0311-gif/Theory-of-Cumulative-Computation). [ATLAS Federation](https://github.com/jacksonjp0311-gif/ATLAS-FEDERATION) explores reusable research knowledge, while [Learning Amortization](https://github.com/jacksonjp0311-gif/learning-amortization) provides full-cost, accuracy-matched evaluation.

**Own your knowledge. Preserve it locally. Build upon what you have learned.**
