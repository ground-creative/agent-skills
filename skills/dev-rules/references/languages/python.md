# Python

## Write

| Practice | Why |
| --- | --- |
| Type hints on every function signature | caught by `mypy`, self-documenting |
| `pathlib.Path` for paths: `Path("a") / "b"` | no string path bugs, cross-platform |
| `encoding="utf-8"` on every `open()` | never platform default |
| `with` for anything that opens a resource | guarantees close |
| Catch only the exception you handle | bare `except Exception` hides bugs |
| `None` as default for container params; create inside the function | avoids shared mutable default |
| Read config from environment/settings module; missing required key stops the program and names it | no silent defaults, no secrets in code |
| `logging`, never `print()` for diagnostics | `print` in commits is debug litter |
| Virtual environment per project; `pyproject.toml`; commit the lockfile | reproducible installs |

## Check

```bash
python3 -m compileall -q src    # syntax
```

Then run the project's own tests as its README names them (e.g. `pytest`). Never claim "tested" without the command and its output.

## Never

- Install into system Python.
- Commit a virtualenv, `__pycache__` or `.pyc`.
- Hardcode a path, URL or secret that differs per machine.
- `except Exception` to hide an error.
- Leave a `print()` in a commit; use logging.
