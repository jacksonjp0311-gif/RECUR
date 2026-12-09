# Installation and reproduction — RECUR supervised v1.0.0

This is a local human-review package. It does not replace or register over a live MCP server. Use a disposable extraction and local test database only.

## Runtime

Python 3.11+; the fixed MCP server and verification scripts use the standard library. No package installation or network access is needed.

## Verify the clean package

Copy this public candidate directory into a new local directory.

```powershell
python -B verify_package_v10.py
python -B run_isolated_panel_v10.py
python -B verify_panel_v10.py
python -B run_negative_controls_v10.py
python -B verify_neutral_v10.py
```

`run_isolated_panel_v10.py` copies `seed-db` into a new disposable directory and starts a fresh MCP process for each case. It refuses to overwrite its run directory. `run_negative_controls_v10.py` uses a separate disposable copy. Both preserve raw protocol responses and before/after seed hashes.

## Supervised Codex use

For a supervised interactive check, use a separate fresh session and an invocation-only MCP registration that points at an explicitly disposable database copy. Keep the saved MCP registrations and global approval policy unchanged. Use the normal `on-request` flow for that invocation and approve each bounded MCP call individually. The final run’s successful session used the candidate MCP only; saved live RECUR and Perci were disabled only by session command-line overrides. Do not select “allow for this session” or “always allow” for the research procedure.

The complete fresh-session and restart receipts are retained under `evidence/final-supervised-qualification/`. The earlier saved-policy `never` denial is retained there too. No folder-trust prompt appeared in the isolated temp workspace during the successful test.

## Limits

The server exposes fixed bounded mathematical tools, not arbitrary execution. Reviewed procedure admission stays human-supervised. This qualification does not establish spontaneous tool selection or computational savings; those remain HOLD research gates. Never point this package at the live RECUR database or production data.
