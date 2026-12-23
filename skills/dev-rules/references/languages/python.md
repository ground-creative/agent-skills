# Python

## Values: config vs env — never hardcode

| Kind of value                                        | Where it lives                                                     |
| ---------------------------------------------------- | ------------------------------------------------------------------ |
| Secret (API key, DB password, token)                 | environment variable, never in code; document in `.env.example`    |
| Environment-specific setting (URL, port, debug flag) | environment / settings module                                      |
| Business data the script processes or displays       | a data/config file the project reads — never a literal in a module |

Rules: same as every language — **never hardcode** secrets, env-specific values, or business data. A missing required setting stops the program and names it. Never silently default.
Python settings follow the shared redacted diagnostics and disclosure rules.

## Write

| Practice                                                                                          | Why                                    |
| ------------------------------------------------------------------------------------------------- | -------------------------------------- |
| Type hints on every function signature                                                            | caught by `mypy`, self-documenting     |
| `pathlib.Path` for paths: `Path("a") / "b"`                                                       | no string path bugs, cross-platform    |
| `encoding="utf-8"` on every `open()`                                                              | never platform default                 |
| `with` for anything that opens a resource                                                         | guarantees close                       |
| Catch only the exception you handle                                                               | bare `except Exception` hides bugs     |
| `None` as default for container params; create inside the function                                | avoids shared mutable default          |
| Read config from environment/settings module; missing required key stops the program and names it | no silent defaults, no secrets in code |
| `logging`, never `print()` for diagnostics                                                        | `print` in commits is debug litter     |
| Virtual environment per project; `pyproject.toml`; commit the lockfile                            | reproducible installs                  |

## Check

```bash
python3 -m compileall -q src    # syntax
```

Then run the project's own tests as its README names them (e.g. `pytest`). Never claim "tested" without the command and its output.

## Never

- Install into system Python.
- Commit a virtualenv, `__pycache__` or `.pyc`.
- Hardcode a path, URL, secret or business value that belongs in env/config.
- `except Exception` to hide an error.
- Leave a `print()` in a commit; use logging.
