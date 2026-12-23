# Setup

Run this when a board or git job fails on login, token, SSH or repo watch.
Fix the piece that fails, then return to [board.md](board.md).

## Check

Use the project's non-disclosing credential check to return only account, required scopes,
authentication state and remote host. Do not return raw `gh auth status` or `git remote -v`
output: either can contain sensitive data, and a remote URL can embed a credential. Without
an approved redacting check, ask the user to run those commands locally and report only those
fields. Redaction after tool output is too late.

All fine: setup is not the problem.

## Say to the user

Browser authentication — say exactly this block and wait:

> I will use GitHub CLI's local browser authentication with only `repo`, `project` and
> `notifications` scopes. Complete the browser login locally and tell me whether it
> succeeded. Never paste a password or token here.

SSH key — say exactly this block and wait:

> Paste this public key into Settings → SSH and GPG keys → New SSH key
> (the key text is what I generate in the next step). A public key is not a secret;
> never send the private key.

Say nothing beyond the block.

## Do

```bash
gh auth login --web --git-protocol ssh --scopes repo,project,notifications
ssh-keygen -t ed25519                            # then give the user only the public key
ssh -T git@github.com                             # expect "Hi <username>!"
gh api -X PUT repos/<owner>/<repo>/subscription   # watch, once per repo
```

Verify only account and required scopes through the non-disclosing check. Never display a
token. Browser OAuth creates its own authorization; do not mix it with instructions to
create a personal access token. Follow [secrets.md](secrets.md) if any credential appears.

## Authentication rules

- Scopes: `repo`, `project`, `notifications`. No others.
- Use browser OAuth or a user-entered local credential, never a token pasted into chat or a
  command argument. For a user-managed PAT, its name records its expiry.
- `gh project` subcommands ask for `read:org`; use `gh api graphql` with
  `organization(login: …)` instead.

## Expired or revoked credential — every call returns 401

1. Run browser OAuth again with the same three scopes, or ask the user to re-enter their
   locally managed credential directly in the terminal.
2. Verify only account and scopes through the non-disclosing check.
3. Tell the user to revoke the old credential if it is still active.
4. Continue the job.

## Compromised credential

Revoke it immediately, then re-authenticate as above. Identify exposure locations and verify
the replacement under [secrets.md](secrets.md), without repeating the value.
