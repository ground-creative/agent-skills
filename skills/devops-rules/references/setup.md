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
- **A runtime refusing your commands** — privilege, not authentication. Read the
  environment record for the authorized account and operation; do not improvise elevation.

## Remote-host SSH and identity

Git hosting authentication is not runtime access. For an existing environment, read its
[environment record](environment-record.md) for host ID, address, account, allowed operations
and host-verification policy before connecting.

1. **Use existing authorized access first.** Check local agent/credential availability through
   a non-disclosing check. Do not generate another key merely because one is not visible.
2. **If a dedicated key is needed, obtain operator approval.** Create it locally with
   `ssh-keygen -t ed25519`, protect it with the system credential manager/SSH agent and give
   the operator only the `.pub` public key. Never display or transmit the private key.
3. **Authorize only the documented remote account.** The remote administrator installs the
   public key for that account with least privilege: read-only diagnostics or the named
   deployment procedure, not unrestricted root by default. Record owner, purpose and rotation
   procedure in the environment record, never key material.
4. **Verify the host before authentication.** Use its configured known-hosts entry or SSH CA.
   If unknown or changed, stop and have the operator verify its fingerprint independently.
   Never use `StrictHostKeyChecking=no` or blindly accept a new key.
5. **Enroll or rotate trust explicitly.** After independent verification, the operator or
   approved local trust procedure writes that verified host key/CA into the user's known-hosts
   or SSH configuration. For rotation, preserve the old entry until the replacement connection
   verifies, then remove the obsolete entry with approval. Reconnect and repeat identity checks.
6. **Connect using the documented address/account and agent.** Confirm remote account and the
   identity file (`/etc/agent-ops/identity`; local equivalent `~/.config/agent-ops/identity`)
   with only its expected `host_id`. A mismatch stops ordinary work.
7. **Test only the permitted operation** and return redacted results. A successful connection
   does not prove permission to deploy, edit configuration or access another project's data.

### First contact, before an environment record exists

This is a bounded intake exception, not permission to operate the host:

1. Obtain the operator's approval for first contact, the intended address/account, independent
   host-fingerprint verification and non-secret discovery only.
2. Establish verified host trust and authorized access as above. Run only `hostname`, `id -un`,
   OS/container identification and an identity-file presence check; no services, configuration,
   processes, data or environment dumps.
3. Ask the operator to confirm the machine and stable `host_id`. With approval, the host
   administrator creates `/etc/agent-ops/identity` (or the single-user local equivalent),
   owned by that administrator and not writable by deployment accounts. It contains only
   `host_id`, no secrets or environment details.
4. Read it back, disconnect and reconnect through the verified trust path. Confirm account and
   `host_id` again.
5. Draft the complete environment record from sanitized evidence and operator answers, obtain
   approval and read it back. Only then perform ordinary environment operations.

The identity file is provisioned during this bootstrap; it is not a prerequisite for the
initial non-secret discovery connection. If any bootstrap verification fails, stop without
operating or creating a partial runbook.

## Never

- Do not rotate a credential on a production host without telling the operator what
  stops working while you do it.
- Do not commit a deploy key or place one inside the served tree.
- Do not reuse a developer's credential for operations, or the operations credential
  for development. The whole point of two roles is that one can be revoked without
  stopping the other.
- Do not store anything sensitive in shell history, in a repository, or in a command
  line you will paste somewhere.
- Do not disable host-key checking, use an undocumented account or assume an SSH connection
  proves the target environment.
