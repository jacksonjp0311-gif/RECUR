# Installation, isolated qualification, and reproduction

## Runtime

Python 3.11+ on Windows, macOS, or Linux. The fixed MCP server and local verification scripts use the Python standard library. No package installation or network access is needed.

## Isolated direct qualification

1. Copy this public candidate directory into a new local directory. The original private ZIP is retained separately.
2. From that directory, run:

```powershell
python -B run_isolated_panel_v10.py
python -B verify_panel_v10.py
python -B run_negative_controls_v10.py
python -B verify_neutral_v10.py
python -B verify_package_v10.py
```

`run_isolated_panel_v10.py` only reads the package's `seed-db`; it clones it into a newly created `runs/panel-shared-v6/research-db` directory. It takes no user-supplied DB path and will stop if the destination already exists. Every request starts a fresh server process. `run_negative_controls_v10.py` uses a separate disposable copy. The seed database is never passed for writing and its before/after hashes are recorded. Keep the generated `runs/` directory as raw local test output.

To run the server manually, pass an explicit existing disposable research directory:

```powershell
python -B math_mcp_research_v10.py --research-db-dir .\runs\manual\research-db
```

The server has no live DB default. Do not point it at live or production data.

## Codex MCP qualification

The saved Codex MCP registration and reviewer settings must remain unchanged. For a supervised test, use a separate fresh session/configuration that exposes only this candidate server and a disposable DB copy; approve each requested query under the normal per-call review flow. Never disable approval or reuse a live database path. In this run, `codex exec` could not complete MCP calls because interactive approval was unavailable; that failure is retained in `codex-explicit-approval-failure-v10.json`.

## Reproducibility and evidence

`heldout-panel-v10.json` is frozen and hashed. `expected-controls-v10.json` keeps exact controls separate from the model/tool sessions. Direct raw JSON-RPC calls and receipts are saved in `qualification-isolated-panel-v10-raw.json`; independent arithmetic, v3 receipt hashes and active revision checks are in `qualification-independent-verification-v10.json`. Historical verification logs are retained. `package-sha256.json` covers all distributed files except the manifest itself and the ZIP container. `release-archive-sha256.json` records the container hash separately.
