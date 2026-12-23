# Troubleshooting a service

Use when a service is broken: a site, an app, an API, a worker, a scheduled job. The
kind of service changes the detail, not the procedure.

## The order, always

1. **Reproduce it.** One command, the same way each time, before any theory. Its output must
   pass through the project's approved value-suppressing diagnostic mechanism.
2. **Read the actual error through that redacting mechanism.** Logs, traces, configuration,
   data files and command output can contain credentials or personal data; raw reads are not
   permitted. Without an approved redacting reader, ask the operator to supply only the
   sanitized error and category. Follow [../secrets.md](../secrets.md).
3. **Name the layer**, and test the cheapest first:

| Layer           | Ask                                        | Typical tell                                                            |
| --------------- | ------------------------------------------ | ----------------------------------------------------------------------- |
| **Route**       | did the request arrive at the right place? | 404, 502, 504, wrong service answering, TLS failure, connection refused |
| **Application** | did the code do what it says?              | 500, empty body, 200 with nothing in it, a job that exits non-zero      |
| **Runtime**     | is the thing that serves it running?       | down, restarting, healthy but stale, out of memory                      |
| **State**       | is the data what you think?                | works once then not, right file wrong contents, cache, disk full        |

Do not skip to the application because the application is what you know.

## Route

- **404, 502, 504** — nothing behind the name, or the name points at the wrong thing.
  Confirm where the name resolves before touching the service.
- **Connection refused on a port that should be listening** — the process is not bound,
  or is bound to a different interface.
- **TLS failure** — no certificate for that name. On a removed preview this is the
  intended result, not a fault.
- **The wrong service answers** — a default or catch-all is taking the request. Check
  the `Host` or `:authority` header that actually arrives.

## Application

- **5xx with a log line** — the log is the answer. Read it before forming a theory.
- **5xx with no log line** — logging is off or going somewhere else. That is the
  finding; fix it before the original error.
- **200 but the user sees nothing** — the request succeeded and the page is empty.
  Compare what the client sent with what the service expected: content type, method,
  required field.
- **A form posts and nothing happens** — check the response before the code. A blocked
  CSP, a cross-origin refusal and a missing handler are indistinguishable from outside.
- **A job exits 0 and did nothing** — the work ran against nothing: wrong path, empty
  input, a filter that matched no rows. Check the input, not the scheduler.
- **Works locally, fails deployed** — the environment differs in a few known ways:
  version, extension, permissions, a config file that exists in only one place. Find
  which one.

## Runtime

- **Restarting or crash-looping** — the logs show why. The first line after a restart
  describes the restart; read the lines before it.
- **Healthy but stale** — the artefact being served is not the one on disk. Check the
  mount, then the build, then the cache, in that order.
- **Up, but unreachable from its neighbour** — name resolution between services, not
  the network. Use the service name.
- **Memory** — a service killed with no application error is usually OOM. Confirm it
  before adding resources.

## State

- **Cache** — the most common cause of "I changed it and nothing happened". Confirm the
  change is on disk, then that it is being served, then that it is not cached.
- **Permissions** — a file that cannot be written looks like an application bug. Check
  the owner and mode of the file and its parent directories.
- **Disk and inodes** — a full disk produces every error at once. Check both before any
  theory about code.
- **The data** — compare only the required fields through an approved redacted reader.
  Do not read unknown file contents raw; ask the operator for sanitized values when no such
  reader exists.

## Never

- Never expose raw logs, traces, configuration, environment, process arguments or unknown
  data files to model context while diagnosing a service.
- Never change something you do not understand to see whether it helps. That turns one
  fault into two, and the second has no error message.
- Never test a production fix by repeating the failing action until it works.
- Never conclude a service is fine because a health check says so — a health check that
  does not touch the failing path passes while the service is broken.

The paths, ports and container names for the selected machine are in its
[environment record](../environment-record.md). Verify command runner, target and connection
through [environment identity](../environment.md) before acting.

## Never again
