# JavaScript

## Shape

```
<project>/
├── index.html
├── src/
│   ├── main.js
│   ├── components/
│   ├── styles/
│   └── utils/
├── package.json
├── package-lock.json    committed
├── vite.config.js       or webpack.config.js, esbuild.js
└── README.md
```

- Use ES modules (`"type": "module"` in package.json, or `<script type="module">`).
- Named exports over default exports.
- `const` by default, `let` when reassigned. Never `var`.
- `===`. Never `==`.
- `async`/`await`. Await or return every promise; never leave one floating.
- Validate at the boundary: DOM events, fetch responses, user input.
- Throw `new Error` with what was being done and the value. Never a bare throw or a string.
- Give every `fetch` a timeout.

## Check

1. Read `package.json` `scripts`; run what the project defines.
2. Otherwise:
   ```bash
   npm run lint
   npm test
   npm run build
   ```

## Never

- Commit `node_modules/`.
- Commit `dist/` or `build/` output.
- Commit a lockfile resolution you did not understand.
- Leave an unawaited promise or an empty `catch`.
- Use `==` across number and string.
- Hardcode a URL, port or key that differs per environment.
- Add a dependency the standard library or an existing dependency covers.
- Manipulate DOM outside component lifecycle.
- Use `document.write` or `eval`.