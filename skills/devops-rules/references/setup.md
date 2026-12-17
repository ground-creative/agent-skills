# Setup: credentials this role needs

Use when a board call, merge or deploy fails on authentication: 401, 403, 404 on a
private repository, or a public-key refusal.

The operations side of the same accounts the developer skill covers, with different
rights.

## What this role needs, and nothing more

| Right | Why | Failure without it |
| --- | --- | --- |
| `repo` scope on the code host | read diffs, merge, close, comment | 404 on private repositories |
| `project` scope | read the board, change `Status`, close cards | board reads via `gh project` fail; writes refused |
| `notifications` scope | the agent's own inbox | no idea anything happened |
| SSH or a deploy key for the deployed tree | fetch the commit being deployed | `Permission denied (publickey)` at deploy time |
| Access to the runtime | validate, reload, smoke test | cannot verify anything you deploy |

`read:org` is not required: `gh project` subcommands want it, but the same data comes
from `gh api graphql` with `organization(login: …)`.

## Check first

```bash
gh auth status
git -C <deployed tree> remote -v
ssh -T git@<code host>            # expect a greeting naming the account
```

If all three are fine, authentication is not your problem — read the error again
before changing anything.

## The token

- One token per purpose, named with its expiry date, so its death is predictable:
  `<role>-<yyyy-mm-dd>`.
- Scopes: `repo`, `project`, `notifications`. Nothing else.
- Expiry: 90 days. Do not use a non-expiring token because it is convenient; an
  eternal token is an eternal risk.
- The token is never written to a card, a file, a commit, a log line or a message.
- If a command needs more scope than this, that is a finding to report, not a reason
  to mint a wider token.

## When it fails

- **401** — expired or revoked. Mint a replacement with the same scopes and name
  pattern, re-authenticate, confirm the scopes, then delete the old one. Delete is
  part of the fix.
- **403 on a board write** — a scope is missing, or the token belongs to an account
  without access to the project. Check which, do not guess.
- **404 on a private repository** — usually authentication, not deletion. Check
  `gh auth status` before believing the repository is gone.
- **`Permission denied (publickey)`** — the key is not the one the remote expects.
  Confirm which key the tree is configured to use before generating a new one.
- **A runtime refusing your commands** — privilege, not authentication. Find out
  which account and group the operation needs; a host document should say.

## Never

- Do not rotate a credential on a production host without telling the operator what
  stops working while you do it.
- Do not commit a deploy key or place one inside the served tree.
- Do not reuse a developer's credential for operations, or the operations credential
  for development. The whole point of two roles is that one can be revoked without
  stopping the other.
- Do not store anything sensitive in shell history, in a repository, or in a command
  line you will paste somewhere.
