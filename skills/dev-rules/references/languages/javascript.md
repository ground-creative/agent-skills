# JavaScript

JavaScript is for services and interactive front ends: something with a runtime,
or a UI the server cannot render. A page that only needs markup belongs in a
server-rendered project, not a Node application.

## Shape

```
<project>/
├── package.json          dependencies, scripts, engines
├── package-lock.json     the resolved tree — committed
├── src/                  source
├── test/                 what the checks run
└── README.md
```

`package-lock.json` is committed. Without it every install resolves differently,
and "works on my machine" becomes literal.

**State the Node version** in `package.json` under `engines`, and in the README.
A project that needs a version nobody wrote down fails on someone else's machine
with a message that does not mention the version.

## Modules

**`import`/`export`, not `require`.** In a new project, `"type": "module"` in
`package.json`. Mixing the two in one project produces errors that point at the
wrong file.

**Named exports over default exports.** A default export can be renamed at every
import site; the name is the refactor that does not break.

## Rules that matter

**`const` by default, `let` when reassigned.** `var` is not used.

**`===`, never `==`.** Implicit coercion is the source of a class of bug that
reads as impossible until it happens to you.

**`async`/`await` over callbacks and `.then` chains.** Every promise is awaited or
explicitly returned, never left floating — an unawaited promise is an error
nobody sees.

**Configuration from the environment**, read once into a settings module. Not
`process.env.X` scattered through the code, which makes the required set
unknowable.

**Validate at the boundary.** Data from a request, a file, an API or the
environment is untrusted until checked. Everything inside the program is trusted.
Validating in both places means one of them is wrong and neither is authoritative.

**Errors carry context.** `throw new Error("...")` with what was being done and
what the value was. A bare `throw` or a string is not debuggable.

**`fetch` with a timeout.** An awaited request with no timeout hangs until the
platform gives up, which is long after anyone noticed.

## Checks

```bash
npm run lint          # if the project defines it
npm test              # if the project has tests
node --check src/*.js # syntax, for a project without a test setup
```

Read `package.json` `scripts` for what the project actually provides — those
commands are the project's own definition of checked, and they take precedence
over this list.

## Never

- Commit `node_modules/`.
- Commit a lockfile conflict resolution you did not understand.
- Leave an unawaited promise, or an empty `catch`.
- `==` against a value that can be a number or a string.
- Hardcode a URL, a port or a key that differs per environment.
- Add a dependency for something the standard library or one existing dependency
  does.
- Ship without stating the Node version the project needs.
