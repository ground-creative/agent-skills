# Python

Open this when picking the pattern for a new project or when writing Python in an existing one, so the code matches the standard shape. Use for scraping, scheduled work, data processing, and build and generation
scripts. A project that already has a structure follows its own repository.

## Shape

A single script needs none of this.

```
<project>/
├── README.md
├── pyproject.toml
├── src/<package>/
├── scripts/
└── tests/
```

- Use `pyproject.toml`. Keep `requirements.txt` only in a project that
  already has one; never keep both.
- Create a virtual environment per project.
- Declare every dependency and commit the lockfile.
- Install nothing by hand.

## Write

- Read configuration from the environment or a settings module. Never write a
  path or secret into a module. Make a missing required setting stop the
  program and name it.
- Put type hints on function signatures.
- Pass `encoding="utf-8"` to every `open`.
- Use `pathlib`: `Path("a") / "b"`.
- Catch only the exception you handle; let others propagate.
- Use `with` for anything that opens.
- Use `None` for a default that is a container; create it inside the
  function.

## Check

```bash
python3 -m compileall -q src
python3 -m pytest -q
```

Run the narrowest while working and all of `scripts/` before finishing.

## Never

- Install into the system Python.
- Commit a virtual environment, `__pycache__` or `.pyc`.
- Hardcode a path, URL or secret that differs per machine.
- Catch `Exception` to hide an error.
- Leave a debugging `print()` in a commit; use logging.
- Write a file with the platform's default encoding.
- Add a dependency the standard library covers.
