# Node

## Values: config vs env — never hardcode

| Kind of value                                                             | Where it lives                                                                              |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| Secret (API key, DB password, token)                                      | environment variable; `.env` locally, never committed; document every key in `.env.example` |
| Environment-specific setting (port, host URL, debug flag, feature toggle) | environment, read once into a settings module                                               |
| Business data the app serves                                              | a config/data file in the repo, imported — never a literal in a module                      |

Rules: **never hardcode** any of the above. `process.env.X` is read once in the settings module, not scattered. A missing required key throws and names it — never silently default a secret or URL.
Node settings follow the shared redacted diagnostics and disclosure rules.

## Write

| Practice                                                           | Why                            |
| ------------------------------------------------------------------ | ------------------------------ |
| `"type": "module"`; `import`/`export`. Never `require` in new code | ESM is the standard            |
| State the Node version in `package.json` `engines` and the README  | reproducible runtime           |
| `const` by default, `let` when reassigned; never `var`             | `var` hoists and leaks         |
| `===` always, never `==`                                           | no silent coercion             |
| `async`/`await`; await or return every promise                     | no floating promises           |
| Validate at the boundary: request, file, API, environment          | untrusted data enters here     |
| `throw new Error("...")` with context and value                    | never a bare throw or a string |
| Every `fetch` gets a timeout                                       | no hanging requests            |
| Commit the lockfile; never commit `node_modules/`                  | reproducible installs          |

## Check

```bash
node --check <file>     # syntax on every changed file
```

Then run the project's own lint/test scripts as its package.json defines them. Never claim "tested" without the command and its output.

## Never

- `require` in new ESM projects; `==`; floating promises; empty `catch`.
- Hardcode a URL, port, key, secret or business value that belongs in env/config.
- Add a dependency the standard library or an existing one covers.
- Ship without the Node version stated.
