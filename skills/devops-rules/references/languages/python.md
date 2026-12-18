# Python — the operations lens

The developer's `dev-rules/references/languages/python.md` says how to write it. This
says what you check, and what breaks when it ships.

## Validate before it ships

```bash
python3 -m compileall -q src          # syntax
python3 -m pytest -q                  # the project's own tests
python3 -c 'import app'               # the entry point imports, not just compiles
```

The last one matters: a package that compiles and fails to import is a deploy that dies
on the first request.

Then run the long-running process the way the service runs it — same interpreter, same
working directory, same user. A script that works when run by hand fails as a service
because of one of those three.

## What reviewing a diff must catch

- **A dependency added without the lock file.** A `requirements.txt` change with no
  pinned version is an unpinned deploy.
- **A path built from the current directory.** The service runs from a different cwd
  than the developer's shell.
- **A secret read with a default.** `os.getenv("KEY", "dev")` ships the dev value to
  production silently.
- **Blocking work in an async handler.** It passes tests and stalls under load.
- **A migration that is not reversible.** Rolling back then becomes a restore.
- **`print` where the platform captures logs.** The output goes nowhere.

## Deploy-time facts

- **The interpreter is not the toolchain.** The runtime may be older, without the
  headers to build an extension, and without the system libraries a wheel needs.
- **Virtual environment.** Installing into the system interpreter on a server is how one
  project breaks another.
- **Compiled artefacts.** `__pycache__` and `.pyc` from a different Python version are
  stale bytecode that runs anyway.
- **Workers and threads.** A deploy changes the process model without saying so; check
  that the process manager restarted, not just the deploy.
- **Long-running jobs.** A worker keeps the old code loaded until it is restarted. The
  deploy is not finished when the file lands.

## Never

- Never `pip install` on a production host outside the project's environment.
- Never run a migration before a backup, or without reading what it drops.
- Never assume a passing test suite means the service starts.
