# Setup

Run this when a board or git job fails on login, token, SSH or repo watch.
Fix the piece that fails, then return to [board.md](board.md).

## Check

```bash
gh auth status && git remote -v
```

All fine: setup is not the problem.

## Say to the user

Token — say exactly this block and wait:

> Go to github.com/settings/tokens → Generate new token (classic) → name it
> agent-board-work-<today+90d> → tick repo, project, notifications → set
> expiry to 90 days → copy the token shown once and paste it here.

SSH key — say exactly this block and wait:

> Paste this public key into Settings → SSH and GPG keys → New SSH key
> (the key text is what I generate in the next step).

Say nothing beyond the block.

## Do

```bash
gh auth login --with-token                       # token from the user
ssh-keygen -t ed25519                            # then give the user the public key
ssh -T git@github.com                             # expect "Hi <username>!"
gh api -X PUT repos/<owner>/<repo>/subscription   # watch, once per repo
```

Check after each step with `gh auth status`: the account and the three
scopes.

## Token rules

- Scopes: `repo`, `project`, `notifications`. No others.
- The token name is the expiry record: `agent-board-work-<date>`.
- Never write the token to a card, file or message.
- `gh project` subcommands ask for `read:org`; use `gh api graphql` with
  `organization(login: …)` instead.

## Expired token — every call returns 401

1. Say: "create a new token at github.com/settings/tokens — same three
   scopes, name it `agent-board-work-<today+90d>`". Wait for the paste.
2. `gh auth login --with-token`.
3. `gh auth status` — confirm the account and scopes.
4. Say: "delete the old token `agent-board-work-<older date>` from your
   token list".
5. Continue the job.

## Compromised token

Have it deleted at once, then run the expired-token steps.
