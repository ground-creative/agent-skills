# Node

## Write

| Practice | Why |
| --- | --- |
| `"type": "module"`; `import`/`export`. Never `require` in new code | ESM is the standard |
| State the Node version in `package.json` `engines` and the README | reproducible runtime |
| `const` by default, `let` when reassigned; never `var` | `var` hoists and leaks |
| `===` always, never `==` | no silent coercion |
| `async`/`await`; await or return every promise | no floating promises |
| Read configuration from the environment once, into a settings module | single place, no scattered `process.env` |
| Validate at the boundary: request, file, API, environment | untrusted data enters here |
| `throw new Error("...")` with context and value | never a bare throw or a string |
| Every `fetch` gets a timeout | no hanging requests |
| Commit the lockfile; never commit `node_modules/` | reproducible installs |

## Check

```bash
node --check <file>     # syntax on every changed file
```

Then run the project's own lint/test scripts as its package.json defines them. Never claim "tested" without the command and its output.

## Never

- `require` in new ESM projects; `==`; floating promises; empty `catch`.
- Hardcode a URL, port or key that differs per environment.
- Add a dependency the standard library or an existing one covers.
- Ship without the Node version stated.
