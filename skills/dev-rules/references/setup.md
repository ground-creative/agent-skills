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
2. Authenticate locally with `gh auth login --hostname github.com --git-protocol https`.
   Choose **Paste an authentication token** and enter a classic PAT directly in the terminal.
   Never paste a password, token, cookie or private key into chat, cards or commands.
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

Token authentication — say exactly this block and wait:

> Create or update a **classic** PAT with `repo`, `project`, `notifications`, `read:org`
> and `workflow`, and a limited expiry. I will start GitHub CLI's interactive token login.
> Choose **Paste an authentication token** and enter it directly in the terminal. Never
> paste a password or token here. Do not select `admin:org`.

SSH key — say exactly this block and wait:

> Paste this public key into Settings → SSH and GPG keys → New SSH key
> (the key text is what I generate in the next step). A public key is not a secret;
> never send the private key.

Say nothing beyond the block.

## Do

```bash
gh auth login --hostname github.com --git-protocol https
# Choose: Paste an authentication token
# Authenticate Git with your GitHub credentials: Yes when Git HTTPS access is wanted
ssh-keygen -t ed25519                            # then give the user only the public key
ssh -T git@github.com                             # expect "Hi <username>!"
gh api -X PUT repos/<owner>/<repo>/subscription   # watch, once per repo
```

Verify the account with `gh api user --jq '.login'` and test the actual board. Never display
a token. Browser OAuth is a separate flow; do not mix it with this PAT procedure. Follow
[secrets.md](secrets.md) if any credential appears.

## Authentication rules

- For the interactive token login, select exactly `repo`, `project`, `notifications`,
  `read:org`, and `workflow`. These are classic-PAT scopes, not fine-grained permission names.
  The latter two are CLI authentication requirements; `read:org` is not `admin:org`.
- The user enters the token locally, never in chat or a command argument. Its name records
  its limited expiry.
- `workflow` permits workflow-file changes; grant it because the CLI's interactive PAT login
  validates it, not because ordinary board work requires workflow edits.

## Expired or revoked credential — every call returns 401

1. Create or update a classic PAT with the same five scopes and limited expiry.
2. Run the interactive token login above and enter it directly in the terminal.
3. Verify the account and board access without displaying the credential.
4. Tell the user to revoke the old credential if it is still active.
5. Continue the job.

## Compromised credential

Revoke it immediately, then re-authenticate as above. Identify exposure locations and verify
the replacement under [secrets.md](secrets.md), without repeating the value.
