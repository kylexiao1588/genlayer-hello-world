# GenLayer Hello World - Intelligent Contract

A minimal **GenLayer intelligent contract** written in Python with the GenVM SDK, deployed to **Studio Next** as part of the GenLayer builder journey.

## Contract

`contracts/hello_world.py`

| Method | Type | Description |
|---|---|---|
| `__init__(initial_str_storage: str)` | constructor | Sets the initial stored string |
| `get_storage() -> str` | view | Returns the stored string |
| `debug(x: int, *, flag: bool)` | view | Debug print only, no state change |
| `update_storage(new_storage: str)` | write | Overwrites the stored string |

## Deployment record

| Item | Value |
|---|---|
| Network | Studio Next (gasless devnet) |
| Contract address | `0x96637F942F16df8d67b02612168A92DBbBf08265` |
| Constructor arg | `initial_str_storage = "hello genlayer"` |
| Verification | `get_storage()` returned `hello genlayer` |
| Explorer | https://explorer-studio-dev.genlayer.com |

## Deploy it yourself

1. Open GenLayer Studio Next: https://studio-dev.genlayer.com/
2. Create a new contract and paste `contracts/hello_world.py`
3. Open **Run and Debug**, fill `initial_str_storage`
4. Click **Deploy** (Studio Next is gasless, no GEN required)

## Notes

- Keep the two header lines (`# v0.4.0` and the `Depends` hash) at the top of the file - they declare the GenVM dependency.
- `print()` output does not go through consensus; it is for debugging only.
