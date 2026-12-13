# Setup and maintenance

Run this procedure when a board or git job hits what setup covers: no `gh`
login, a missing or wrong-scope token, no SSH key, a repository nobody
watches. Fix the failing piece with the steps below, then return to
[board.md](board.md).

Prerequisite for the whole flow — three things ready on the machine:

- a **GitHub login** — `gh` installed and logged in on the host machine;
- a **token with three scopes** — issues, board fields, notifications;
- **SSH** — for git pushes without per-push credentials.

**Never mention the token past step 3** — the user never sees it again, the
agent never stores it beyond the credential store, and it is never written
into cards, files, or messages.

## Browser steps — spoken to the user

Give the user these two blocks when the steps come up. Step order: token
first (it unblocks everything), SSH key when a push fails or the remote is
empty.

**Token creation:**

> Go to github.com/settings/tokens → Generate new token (classic) → name it
> agent-board-work-<today+90d> → tick repo, project, notifications → set
> expiry to 90 days → copy the token shown once and paste it here.

**SSH key:**

> Paste this public key into Settings → SSH and GPG keys → New SSH key
> (the key text is what I generate in the next step).

Do not say more than the block; the clicks are the user's to make.

## Terminal steps — yours, in this order

```bash
gh auth status && git remote -v            # 1. diagnose: login, scopes, remote
# if all fine → stop, setup is not the problem
gh auth login --with-token                 # 2. (token pasted from above)
ssh-keygen -t ed25519                      # 3. generate key (path shown → user adds it)
ssh -T git@github.com                      # 4. expect "Hi <username>!"
gh api -X PUT repos/<owner>/<repo>/subscription   # 5. watch, once per repo
```

After step 2, `gh auth status` is the receipt — account + the three scopes.
After step 4, the remote is `git@github.com:<owner>/<repo>.git`.

The expiry record is the token name itself
(`agent-board-work-<date>`) — `gh auth status` shows it whenever asked.
Nothing to write down anywhere.

## Maintenance — when the token expires

Token expires at day 90 → every call fails with 401. Run this:

```bash
gh auth status          # confirm expired, and read which named token
```

Then, in this order:

1. Say to the user: *"create a new token at github.com/settings/tokens —
   same three scopes, name it `agent-board-work-<today+90d>`"* — wait for
   the paste.
2. `gh auth login --with-token` with the replacement.
3. `gh auth status` — verify the account and the three scopes.
4. Say to the user: *"delete the old token `agent-board-work-<older date>`
   from your token list"* — you cannot delete it for them.
5. Continue the interrupted job.

If the token is **compromised** rather than simply expired — visible in
logs, pasted into a chat, anything suspect — have it deleted immediately
(reminder above), then run steps 1–4 and continue.

## Scopes — three, and nothing else

`repo` (issues, contents, pushes), `project` (board fields and statuses),
`notifications` (the inbox). An organisation's board needs none of the
`org:` family — `gh`'s own subcommands may warn `Missing required token
scopes: 'read:org'` (`gh project view --owner`), but the raw API calls the
workflow uses (`gh api graphql` with `organization(login: …)`) do not. If
you prefer `gh`'s project subcommands over raw GraphQL, add `read:org` —
the only acceptable extra.
