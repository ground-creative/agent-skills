# Setup: credentials this role needs

Use before board work, or when a board, merge or deploy fails on authentication,
authorization or tooling: missing `gh`, 401, 403, a private-resource 404, or a public-key
refusal. The operations side has the same account boundaries as the developer skill, with
different rights.

## Board access comes first

For a board-activity request, do not require a repository. The board is the entry point and
is private by default. Missing tooling, missing authentication and missing authorization are
three different failures; never treat them as one.

1. **Check the local capability.** If `gh` is absent, follow the operating system's supported
   installation procedure or the official GitHub CLI release/package instructions. Pin or
   verify the installed source/version according to the host's installation policy. Ask for
   approval when installation changes the machine; do not use interactive privilege escalation
   through the agent. Verify `gh --version` after installation.
2. **Authenticate locally with a classic PAT.** Use the interactive token flow below, not
   browser OAuth for constrained access. The operator selects **Paste an authentication token**
   and enters it directly in the terminal. Never paste it into chat, cards or commands.
3. **Identify the account.** `gh api user --jq '.login'` returns only the login. Verify this
   is the DevOps account expected for the board. Do not dump `gh auth status` or credential
   configuration into model context.
4. **Check authorization, separately from authentication.** Request the selected board and
   determine whether the account can read its cards/drafts. For board-backed work that requires
   recording, prove an authorized status write and read it back. Read access alone is not write
   access.
5. **Ask the operator for exactly what is missing.** Name the board URL/ID, the DevOps login,
   the organization/project, and whether read or write access failed. Request that the board
   owner grant that account the appropriate project role and any required organization
   membership. Authentication cannot grant organization or board permission by itself.
6. **Report only redacted failure evidence.** `401` means missing/expired/revoked credentials;
   `403` or missing scope means insufficient permission; a private-board `404` may mean
   unauthorized or absent and must not be called nonexistent. An environment refusing the API
   belongs to the operator/network owner. Stay on the access thread until the required board
   read/write works or the operator owns the remaining decision.

Use this operator request when permission is missing:

> Board: <board URL/ID>. DevOps account: <login>. Please grant this account the required
> organization/project membership and board role for <read-only review / card and status
> writes>. Authenticate locally if needed; do not send me a token. The current failure is
> <redacted error and endpoint>.

No repository access, environment runbook or SSH credential is required merely to check board
activity. If the account lacks board permission after local authentication, stop and let the
board owner authorize it.

## What this role needs, and nothing more

| Right                                     | Why                                          | Failure without it                                |
| ----------------------------------------- | -------------------------------------------- | ------------------------------------------------- |
| `repo` scope on the code host             | read diffs, merge, close, comment            | 404 on private repositories                       |
| `project` scope                           | read the board, change `Status`, close cards | board reads via `gh project` fail; writes refused |
| `notifications` scope                     | the agent's own inbox                        | no idea anything happened                         |
| SSH or a deploy key for the deployed tree | fetch the commit being deployed              | `Permission denied (publickey)` at deploy time    |
| Access to the runtime                     | validate, reload, smoke test                 | cannot verify anything you deploy                 |

The interactive GitHub CLI token login additionally validates **`read:org`** and **`workflow`**.
Grant those two for this authentication path. `read:org` is read-only membership/project access;
it is not `admin:org`. `workflow` permits workflow-file changes. Neither is optional in the
interactive PAT flow even when board reads themselves use GraphQL.

## Check first

Use the project's non-disclosing credential check to return only account, required scopes,
authentication state and remote host. Do not return raw `gh auth status` or `git remote -v`
output: either can contain sensitive data, and a remote URL can embed a credential. Without
an approved redacting check, ask the operator to run those checks locally and report only
those fields. Redaction after tool output is too late.

If authentication and scopes are correct, read a redacted error again before changing them.

## The credential

- One classic PAT per purpose, named with its expiry: `<role>-<yyyy-mm-dd>`.
- For the interactive token login, select exactly `repo`, `project`, `notifications`,
  `read:org`, and `workflow`. These are classic-PAT scopes, not fine-grained permission names.
  The latter two are CLI authentication requirements; `read:org` is not `admin:org`.
- Set a limited expiry. Browser OAuth has its own application permissions and is not the
  default for this constrained PAT flow.
- A credential is never written to a card, commit, log, message or command argument. Only
  the approved secret store or configuration file may persist it, under
  [secrets.md](secrets.md).
- If a command needs more scope than this, report it rather than silently widening access.

## Ask for the rights, and say it in one block

When the fix needs a human — a token minted, a key added, a proxy allowlisted — give
them one block, exactly, and nothing around it.

Token authentication:

> Create or update a **classic** PAT with `repo`, `project`, `notifications`, `read:org`
> and `workflow`, and a limited expiry. I will start GitHub CLI's interactive token login.
> Choose **Paste an authentication token** and enter it directly in the terminal. Never
> paste a password or token here. Do not select `admin:org`.

SSH key:

> Paste this public key into Settings → SSH and GPG keys → New SSH key
> (the key text is what I generate in the next step). A public key is not a secret;
> never send the private key.

Then:

```bash
gh auth login --hostname github.com --git-protocol https
# Choose: Paste an authentication token
# Authenticate Git with your GitHub credentials: Yes when Git HTTPS access is wanted
ssh-keygen -t ed25519                            # give the operator only the public key
ssh -T git@<code host>                           # expect "Hi <username>!"
gh api -X PUT repos/<owner>/<repo>/subscription   # watch, once per repo
```

Do not request or display a token. Verify the account with `gh api user --jq '.login'`,
then test the actual board. Browser OAuth is a separate flow and must not be mixed with
this PAT procedure.

## Expired or revoked credential

Every call returns 401.

1. Create or update a classic PAT with the same five scopes and limited expiry.
2. Run the interactive token login above and enter it directly in the local terminal.
3. Verify the account and board access without displaying the credential.
4. Tell the operator to revoke the old credential if it remains active.
5. Continue the job.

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
   with only its expected `host_id`. On mismatch, stop and ask which machine and named
   environment was reached. Do not try alternate accounts/addresses, change trust or perform
   further discovery until the mapping is resolved and approved.
7. **Test only the permitted operation** and return redacted results. A successful connection
   does not prove permission to deploy, edit configuration or access another project's data.

### First contact, before an environment record exists

This is a bounded intake exception, not permission to operate the host:

1. Obtain approval for first contact, intended address/account and independent host-fingerprint
   verification. Before connecting, the operator identifies the intended machine and purpose
   and approves its planned `host_id` and named project environment entry. If uncertain, stop.
2. Establish verified host trust and authorized access as above. Run only `hostname`, `id -un`,
   OS/container identification and an identity-file presence check; no services, configuration,
   processes, data or environment dumps. Any unexpected identity stops discovery: ask before
   trying another target or account.
3. Confirm the reached machine is the approved target and its stable `host_id`, plus which
   named project environment instance(s) it hosts. With approval, the host administrator creates
   `/etc/agent-ops/identity` (or the single-user local equivalent), owned by that administrator
   and not writable by deployment accounts. It contains only `host_id`, no secrets or
   environment details.
4. Read it back, disconnect and reconnect through the verified trust path. Confirm account and
   `host_id` again.
5. Draft the complete environment record with one named entry per discovered instance from
   sanitized evidence and operator answers. Resolve any unknown machine/instance mappings
   before including them; obtain approval and read the record back. Only then perform
   ordinary environment operations.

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
