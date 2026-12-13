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

## What the user does in their browser — steps 1 and 4

You say these to the user line by line; the user does them in the browser:

- **Create the token (step 2):** *Settings → Developer settings → Tokens
  (classic) → Generate new token (classic)* → name it
  `agent-board-work-<today+90d>` → tick scopes `repo`, `project`,
  `notifications` → set expiry to 90 days → copy the token shown **exactly
  once** and paste it where you asked.
- **Add the SSH key (between steps 3 and 4):** *Settings → SSH and GPG keys*
  → *New SSH key* → paste the **public** half of the key you generate in
  step 3.

## What you do in the terminal — steps 3, 4 and 5

| Run | Command | Then |
| --- | --- | --- |
| Diagnose first | `gh auth status` and `git remote -v` | If login, scopes and remote are fine, setup is done — say so and stop. |
| Load the token (step 2 → here) | `gh auth login --with-token` | `gh auth status` is the receipt: account + scopes. Tell the user it worked and to forget the token. |
| Create the SSH key (step 4) | `ssh-keygen -t ed25519` | Show the **public** key path on screen for the user to copy into the browser. |
| Test SSH (step 4) | `ssh -T git@github.com` | Expect *"Hi \<username>!"*. Remote becomes `git@github.com:<owner>/<repo>.git`. |
| Watch the repository (step 5) | `gh api -X PUT repos/<owner>/<repo>/subscription` | Once per repository, in the same change as its first card. |
| Record the expiry (ongoing) | the token name itself | You named it `agent-board-work-<date>`; `gh auth status` shows it any time. Nothing to write down anywhere. |

## Maintenance — when the token expires

Token expires at day 90 → every call fails with 401. Run this:

```bash
gh auth status          # confirm expired, and read which named token
```

Then, in this order:

1. **Say to the user:** *"create a new token at github.com/settings/tokens —
   same three scopes, name it `agent-board-work-<today+90d>`"* — and wait
   for the paste.
2. `gh auth login --with-token` with the replacement.
3. `gh auth status` — verify the account and the three scopes.
4. **Say to the user:** *"delete the token named `agent-board-work-<old
   date>` from your token list"* — you cannot delete it for them.
5. Continue the interrupted job.
6. If the token was **compromised** rather than simply expired — visible in
   logs, pasted into a chat, anything suspect — tell the user to delete the
   current token **immediately** from the token list, then run steps 1–3 of
   this maintenance before continuing the job.

## Scopes — three, and nothing else

`repo` (issues, contents, pushes), `project` (board fields and statuses),
`notifications` (the inbox). An organisation's board needs none of the
`org:` family — `gh`'s own subcommands may warn `Missing required token
scopes: 'read:org'` (`gh project view --owner`), but the raw API calls the
workflow uses (`gh api graphql` with `organization(login: …)`) do not. If
you prefer `gh`'s project subcommands over raw GraphQL, add `read:org` —
the only acceptable extra.
