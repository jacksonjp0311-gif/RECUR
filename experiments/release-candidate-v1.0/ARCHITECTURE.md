# Architecture

`math_mcp_research_v10.py` is a fixed JSON-RPC stdio interface exposing the same nine bounded mathematical methods as v0.9. The server imports its arithmetic and certificate modules from this package directory, and loads the frozen nine-tool schemas from `tool-schemas-v10.json`; it does not import from the repository checkout. It opens seven stores under the one required database directory. There is no dynamic import, candidate execution, automatic admission, or network capability.

`seed-db/` is a copy of the isolated v0.9 research database. The test client clones it into one disposable database per request. It writes pre/post hashes of the seed and run DB files and retains raw protocol responses. This is application-level path isolation, not an OS access-control boundary.

New receipts use `recur.math.v3` with `version: 1.0.0-rc1`; the archived v0.9 helper remains for historical receipt verification. Exact integers and rationals are serialized canonically as decimal and reduced fraction strings. Historical v2 and v3 receipt bytes remain under `archive-v0.9/` and are checked without rewriting.
