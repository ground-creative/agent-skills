# Setup

Run this before board work, or when a board/git job fails on tooling, login, authorization,
token, SSH or repo watch. Fix the piece that fails, then return to [board.md](board.md).

## Check and recover board access

The board is private by default and does not require a public web fetch or repository clone.
Separate missing tooling, missing authentication and missing authorization.

1. If `gh` is absent, use the operating system's supported installation procedure or official
   GitHub CLI package/release instructions. Follow the project's installation policy, obtain
   approval for a machine change and do not use interactive privilege escalation through the
   agent. Verify `gh --version`.
2. Authenticate locally with `gh auth login --hostname github.com --web --git-protocol https
   --scopes repo,project,notifications`; the user completes browser sign-in. Never paste a
   password, token, cookie or private key into chat, cards or commands.
3. Identify the account with `gh api user --jq '.login'`. Do not dump raw `gh auth status` or
   credential configuration into model context.
4. Read the selected board/cards. For work that requires recording, prove an authorized status
   write and read it back; a successful read does not prove write permission.
5. If permission is missing, ask the user for one precise action: name the board URL/ID,
   Developer login, organization/project, redacted failure and whether read or write access is
   needed. The board owner must grant the account the required organization/project membership
   and role; authentication alone cannot grant it.
6. `401` means expired/revoked/missing authentication; `403`/missing scope means insufficient
   permission; a private-resource `404` may mean unauthorized, not absent. If the environment
   blocks the API, its owner fixes that. Stay on the access thread until the required board
   access works or the operator owns the remaining decision.

If authentication and board permissions are correct, setup is not the problem. Read a redacted
error again before changing credentials.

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
