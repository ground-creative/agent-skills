# JavaScript

## Values: config vs env — never hardcode

In the browser there is no `.env`. Rules:

- **Never hardcode** an API URL, port, key or any environment-specific value in JS. Read it from one settings module (e.g. `import.meta.env` with Vite, or a single `config.js` the build injects).
- Business data and user-visible text live in data/copy files the code imports — never as literals typed into components.
- Secrets never ship to the browser at all — anything the client sees is public, including
  source maps, public environment variables and generated bundles. Follow
  [../secrets.md](../secrets.md) for the shared disclosure boundary.

## Write

| Practice                                                          | Why                            |
| ----------------------------------------------------------------- | ------------------------------ |
| ES modules: `"type": "module"` or `<script type="module">`        | standard, tree-shakeable       |
| `import`/`export`; named exports over default                     | clearer dependencies           |
| `const` by default, `let` when reassigned; never `var`            | `var` hoists and leaks         |
| `===` always, never `==`                                          | no silent type coercion        |
| `async`/`await`; await or return every promise                    | no floating promises           |
| Validate at the boundary: DOM events, fetch responses, user input | untrusted data enters here     |
| `throw new Error("...")` with what was being done and the value   | never a bare throw or a string |
| Every `fetch` gets a timeout                                      | no hanging requests            |
| Commit the lockfile; never commit `node_modules/` or build output | reproducible installs          |

## Check

```bash
node --check <file>     # syntax on every changed file
```

Then run the project's own lint/test/build scripts as its package.json defines them. Never claim "tested" without the command and its output.

## Never

- `==` across number and string.
- `var`; floating promises; empty `catch`.
- `eval()` or `document.write()`.
- Hardcode a URL, port, key, secret or business value that belongs in config.
- Add a dependency the standard library or an existing one covers.
