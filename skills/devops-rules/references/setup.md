# Setup: credentials this role needs

Use when a board call, merge or deploy fails on authentication: 401, 403, 404 on a
private repository, or a public-key refusal.

The operations side of the same accounts the developer skill covers, with different
rights.

## What this role needs, and nothing more

| Right                                     | Why                                          | Failure without it                                |
| ----------------------------------------- | -------------------------------------------- | ------------------------------------------------- |
| `repo` scope on the code host             | read diffs, merge, close, comment            | 404 on private repositories                       |
| `project` scope                           | read the board, change `Status`, close cards | board reads via `gh project` fail; writes refused |
| `notifications` scope                     | the agent's own inbox                        | no idea anything happened                         |
| SSH or a deploy key for the deployed tree | fetch the commit being deployed              | `Permission denied (publickey)` at deploy time    |
| Access to the runtime                     | validate, reload, smoke test                 | cannot verify anything you deploy                 |

`read:org` is not required: `gh project` subcommands want it, but the same data comes
from `gh api graphql` with `organization(login: …)`.

## Check first

Use the project's non-disclosing credential check to return only account, required scopes,
authentication state and remote host. Do not return raw `gh auth status` or `git remote -v`
output: either can contain sensitive data, and a remote URL can embed a credential. Without
an approved redacting check, ask the operator to run those checks locally and report only
those fields. Redaction after tool output is too late.

If authentication and scopes are correct, read a redacted error again before changing them.

## The credential

- One credential per purpose. A user-managed PAT is named with its expiry so its death is
  predictable: `<role>-<yyyy-mm-dd>`.
- Scopes: `repo`, `project`, `notifications`. Nothing else.
- A PAT expires after 90 days. Browser OAuth uses its own authorization lifecycle; verify
  the granted scopes rather than claiming a separately created PAT governs it.
- A credential is never written to a card, commit, log, message or command argument. Only
  the approved secret store or configuration file may persist it, under
  [secrets.md](secrets.md).
- If a command needs more scope than this, that is a finding to report, not a reason
  to mint a wider credential.

## Ask for the rights, and say it in one block

When the fix needs a human — a token minted, a key added, a proxy allowlisted — give
them one block, exactly, and nothing around it.

Browser authentication:

> I will use GitHub CLI's local browser authentication with only `repo`, `project` and
> `notifications` scopes. Complete the browser login locally and tell me whether it
> succeeded. Never paste a password or token here.

SSH key:

> Paste this public key into Settings → SSH and GPG keys → New SSH key
> (the key text is what I generate in the next step). A public key is not a secret;
> never send the private key.

Then:

```bash
gh auth login --web --git-protocol ssh --scopes repo,project,notifications
ssh-keygen -t ed25519                            # give the operator only the public key
ssh -T git@<code host>                           # expect "Hi <username>!"
gh api -X PUT repos/<owner>/<repo>/subscription   # watch, once per repo
```

Do not request or display a token. Verify only account and required scopes through the
non-disclosing credential check. For a project-managed PAT, the operator enters it directly
into the local authentication prompt instead; never mix that flow with browser OAuth.

## Expired or revoked credential

Every call returns 401.

1. Run browser OAuth again with the same three scopes, or have the operator re-enter the
   project-managed credential directly in the local terminal.
2. Verify only account and scopes through the non-disclosing check.
3. Tell the operator to revoke the old credential if it remains active.
4. Continue the job.

## Compromised credential

Revoke it immediately, then re-authenticate as above. Follow [secrets.md](secrets.md):
identify exposure locations without repeating the value and verify the replacement.

## When it fails

- **401** — expired or revoked. Mint a replacement with the same scopes and name
  pattern, re-authenticate, confirm the scopes, then delete the old one. Delete is
  part of the fix.
- **403 on a board write** — a scope is missing, or the token belongs to an account
  without access to the project. Check which, do not guess.
- **404 on a private repository** — usually authentication, not deletion. Check the
  redacted authentication state and scopes before believing the repository is gone.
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
