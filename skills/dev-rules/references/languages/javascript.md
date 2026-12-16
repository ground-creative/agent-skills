# JavaScript

Open this when picking the pattern for a new project or when writing JavaScript in an existing one, so the code matches the standard shape. Use for services and interactive front ends. A page that needs only markup
belongs in a server-rendered project.

## Shape

```
<project>/
├── package.json
├── package-lock.json    committed
├── src/
├── test/
└── README.md
```

- State the Node version in `package.json` `engines` and in the README.
- A project that already has a different shape follows its own README.

## Write

- `import`/`export`; `"type": "module"` in a new project. Never `require`.
- Named exports over default exports.
- `const` by default, `let` when reassigned. Never `var`.
- `===`. Never `==`.
- `async`/`await`. Await or return every promise; never leave one floating.
- Read configuration from the environment once, into a settings module.
- Validate at the boundary: request, file, API, environment.
- Throw `new Error` with what was being done and the value. Never a bare
  throw or a string.
- Give every `fetch` a timeout.

## Check

1. Read `package.json` `scripts`; run what the project defines.
2. Otherwise:
   ```bash
   npm run lint
   npm test
   node --check src/*.js
   ```

## Never

- Commit `node_modules/`.
- Commit a lockfile resolution you did not understand.
- Leave an unawaited promise or an empty `catch`.
- Use `==` across number and string.
- Hardcode a URL, port or key that differs per environment.
- Add a dependency the standard library or an existing dependency covers.
- Ship without the Node version stated.
