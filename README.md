# GenLayer Intelligent Contracts — Corroborated Fact Oracle

A GenLayer **Intelligent Contract** primitive for multi-source fact resolution, plus the minimal `hello_world` contract from the builder journey.

## The primitive: `CorroboratedFactOracle`

`contracts/corroborated_fact_oracle.py`

A fact oracle that trusts one page and one LLM call is a single point of failure. This contract resolves a claim against several independent sources and only declares it `RESOLVED` when a quorum of sources agrees.

### Consensus design (two explicit layers)

| Layer | Mechanism | What it prevents |
|---|---|---|
| Per source | `gl.eq_principle.strict_eq` over a **canonical** JSON payload (`json.dumps(..., sort_keys=True)`) | Drifting, hallucinated or partially-parsed extractions — validators re-fetch and must reproduce byte-identical JSON |
| Cross source | Majority vote over per-source verdicts against a caller-supplied quorum | Single-source capture and premature resolution — disagreement is recorded as `UNRESOLVED`, never silently collapsed |

Each source is fetched with `gl.nondet.web.render(url, mode="text")` and classified with `gl.nondet.exec_prompt(..., response_format="json")`. A source that errors out is recorded as `UNKNOWN` with the failure reason rather than aborting the whole resolution, so one dead URL cannot block a quorum.

### State design

`FactRequest` is a `@allow_storage @dataclass` keyed by id in a `TreeMap`:

| Field | Purpose |
|---|---|
| `claim` | The proposition being resolved |
| `sources_json` | The source set, fixed at creation time |
| `threshold` | Required quorum |
| `resolved` / `verdict` | Outcome (`YES` / `NO` / `UNRESOLVED`) |
| `votes_json` | Full vote split |
| `evidence_json` | Per-source verdict + supporting quote |
| `requester` | Submitting address |

Every resolution is **replayable from chain state alone**: a reviewer can re-derive how the verdict was reached without trusting an off-chain log.

### API

| Method | Type | Description |
|---|---|---|
| `create_request(claim, sources_json, threshold)` | write | Registers a claim with its source set and quorum, returns `req-N` |
| `resolve_request(request_id)` | write | Runs one consensus round over all sources, stores votes + evidence |
| `get_request(request_id)` | view | Full request state including evidence |
| `claim_holds(request_id)` | view | Convenience predicate for downstream contracts |
| `stats()` | view | Counters of created / resolved / unresolved attempts |

Because `claim_holds` is a view, other contracts can consume this oracle as a reusable component instead of re-implementing extraction consensus.

## Deployment record

| Item | Value |
|---|---|
| Network | Studio Next (gasless) |
| Explorer | https://explorer-studio-dev.genlayer.com |
| `CorroboratedFactOracle` | `0x48Ad6C13b3c069DBab91Be7fa91a600d84b6a114` |
| Deploy tx | `0x55e9100b35d40722cb7f2c6f5bc8b14e55766a5b581ad7b83f3d359a85bff21e` |
| Tx status | `FINALIZED` |
| `Storage` (hello_world) | `0x96637F942F16df8d67b02612168A92DBbBf08265` |

## Reproduce

1. Open GenLayer Studio Next: https://studio-dev.genlayer.com/
2. Upload `contracts/corroborated_fact_oracle.py` (note: the filename must be unique in your Studio workspace, otherwise schema loading reports `invalid_contract runner malformed`)
3. Run and Debug → **Deploy** (no constructor arguments; Studio Next is gasless)
4. `create_request` with `claim`, `sources_json` (JSON array of URLs) and `threshold`
5. `resolve_request` with the returned id, then read `get_request`

## Notes

- Keep the `Depends` header on line 1 — it pins the GenVM SDK hash.
- Storage scalars must be wrapped: `u256(0)`, not `0`. Storage dataclasses only use `str` / `bool` fields; lists and counters are carried as JSON strings.
- `print()` output does not go through consensus; it is for debugging only.
