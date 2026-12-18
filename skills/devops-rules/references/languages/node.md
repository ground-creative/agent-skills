# Node and JavaScript — the operations lens

The developer's `dev-rules/references/languages/node.md` and `javascript.md` say how to
write it. This says what you check, and what breaks when it ships.

## Validate before it ships

```bash
npm ci                    # from the lock file, never npm install
npm run build             # if there is a build, before the tests
npm test                  # the project's own suite
node --check <entry>.js   # the file that actually starts the service
```

`npm ci` not `npm install`: the first installs exactly the lock file, the second may
resolve something newer — which is a deploy nobody reviewed.

## What reviewing a diff must catch

- **`package.json` changed without `package-lock.json`.** Same change, both files.
- **A dependency added for one function.** Every dependency is a supply chain, a licence
  and a future upgrade.
- **Front-end code reading a secret.** Anything in a browser bundle is public. A key in
  client JavaScript is a published key.
- **A `latest` or `^` range introduced into a production manifest.** It resolves
  differently on the next deploy.
- **An unbounded loop over user input.** It passes tests and pins the CPU on one request.
- **An error swallowed in a promise.** `catch {}` and no logging is a silent failure that
  will be reported as "it does not work sometimes".

## Deploy-time facts

- **The build artefact is what serves, not the source.** Deploying source without the
  build, or the build without the source, gives a running service from the wrong code.
- **Node version.** A runtime one minor version behind fails on syntax it cannot parse,
  and the error is at startup, not in the tests.
- **`node_modules` on the production host.** Rebuilt or copied — copied binaries built
  on another platform do not run.
- **Environment variables.** A `.env` the developer has and the server does not is the
  most common "works locally" cause.
- **Process manager.** Restarting the deploy does not restart the worker. Check what is
  actually running, not what was started.

## Never

- Never deploy with `npm install --production` and expect reproducibility. The lock file
  is the contract.
- Never put a secret in a build argument, a bundle, or a `NEXT_PUBLIC_*` style variable.
- Never trust a client-side validation as the only validation.
