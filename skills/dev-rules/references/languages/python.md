# Python

Python here is for the jobs that are not a website: scraping, scheduled work,
data processing, build and generation scripts. The project's own repository is the
authority on its structure; this file is the practice that holds across them.

## Shape

A project that is more than one script has this shape. A single script does not
need it, and adding it makes the script harder to run.

```
<project>/
├── README.md
├── pyproject.toml          dependencies and project metadata
├── src/<package>/          the importable code
├── scripts/                the checks, and one-off entry points
└── tests/                  what the checks run
```

`pyproject.toml` is the modern answer and the one to use. `requirements.txt` is
acceptable in a project that already has one; do not introduce it into a project
that does not, and do not maintain both.

## Environment and dependencies

**A virtual environment per project, always.** The system Python is not the
project's Python, and installing into it produces a machine nobody can reproduce.

**Declared, pinned, locked.** Every dependency in `pyproject.toml`, direct and
transitive resolved by a lockfile that is committed. A version range without a
lock means two people run different code and only one sees the bug.

**Nothing installed by hand.** If a step is "and then pip install this", that is a
missing line in the manifest.

## Rules that matter

**Configuration comes from the environment.** `os.environ` or a settings module
that reads it, never a path or a secret written into a module. A missing required
setting stops the program with a message naming it.

**Type hints on function signatures.** Not everywhere, not on every variable —
on what a function takes and returns. They are the documentation that cannot go
stale, and they catch the most common error in this language before it runs.

**Explicit encoding on every file operation.** `open(path, encoding="utf-8")`. The
default is platform-dependent, and a generated file that is correct on one machine
and mojibake on another costs an afternoon.

**`pathlib` over string paths.** `Path("a") / "b"` rather than `"a/" + "b"`. The
concatenated version breaks on the platform you are not testing on.

**Do not catch what you cannot handle.** A bare `except:` hides the failure you
needed to see. Catch the specific exception, and either handle it or let it
propagate with context.

**`with` for anything that opens.** Files, connections, sessions, locks.

**No mutable default arguments.** `def f(items=[])` shares one list across every
call. Use `None` and create inside.

## Checks

```bash
python3 -m compileall -q src        # syntax, every module
python3 -m pytest -q                # if the project has tests
```

Add the project's own scripts from `scripts/`. Narrowest first while working, all
of them before finishing.

## Never

- Install into the system Python, or document an install step outside the
  manifest.
- Commit a virtual environment, `__pycache__`, or `.pyc` files.
- Hardcode a path, a URL or a secret that differs per machine.
- Catch `Exception` to make an error go away.
- Leave a `print()` used for debugging in a commit — use logging.
- Generate a file with the platform's default encoding.
- Add a dependency the standard library already covers.
