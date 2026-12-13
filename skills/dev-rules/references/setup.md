# Setup and maintenance

You are here because a board or git job hit something that is not yet
working: no `gh` login, a missing or wrong-scope token, no SSH key, a
repository nobody watches. Fix the failing piece with the steps below, then
return to [board.md](board.md).

Before each step, say to the user which of the two they do in this setup:
**everything in the terminal is yours; the browser clicks are theirs.**

It exists because the board flow ([board.md](board.md)) needs three things
ready before it can run at all:

- a **GitHub login** — `gh` installed and logged in on the host machine;
- a **token with three scopes** — issues, board fields, notifications;
- **SSH** — for git pushes without per-push credentials.

Access problems during any board job are **setup jobs, not errors to route
around**: open this file, find the failing step, and walk the user through
it.

**Never mention the token past step 3** — the user never sees it again, the
agent never stores it beyond the credential store, and it is never written
into cards, files, or messages.

## What the user does — browser only

- **Create the token:** *Settings → Developer settings → Tokens (classic) →
  Generate new token (classic)* → name: `agent-board-work-<today+90d>` →
  scopes: `repo`, `project`, `notifications` → expiry: 90 days → copy the
  token shown exactly once.
- **Add the SSH key:** *Settings → SSH and GPG keys* → New SSH key → paste
  the **public** half of the key you generate in step 4.

What the user remembers: **90 days from today, and the token name says
when.** Everything past those two moments is yours to run.

## What you do — the terminal, in this order

| Run | Command | Then |
| --- | --- | --- |
| Diagnose first | `gh auth status` and `git remote -v` | If login, scopes and remote are fine, setup is done — say so and stop. |
| Load the token (after the user pastes it) | `gh auth login --with-token` | `gh auth status` is the receipt: account + scopes. Tell the user it worked and to forget the token. |
| Create the SSH key | `ssh-keygen -t ed25519` | Paste the **public** path on screen for the user to copy into the browser. |
| Test SSH | `ssh -T git@github.com` | Expect *"Hi \<username>!"*. Remote becomes `git@github.com:<owner>/<repo>.git`. |
| Watch the repository | `gh api -X PUT repos/<owner>/<repo>/subscription` | Once per repository, in the same change as its first card. |
| Record the expiry | the token name itself | You named it `agent-board-work-<date>`; `gh auth status` shows it any time. Nothing to write down anywhere. |

## Maintenance — the token expires at 90 days

At expiry the token stops working and calls fail with 401. Nothing else is
affected; the fix is one pass of the terminal column above.

- **Detected when:** `gh auth status` reports the token expired, or a board
  call 401s. That 401 is not an error to route around — it is this file's
  trigger.
- **The user does:** create a replacement token, exactly like the first
  browser moment (same page, same scopes, name carries the NEW date), and
  paste it. Then delete the **old** token entry on the token list.
- **You do:** `gh auth login --with-token` with the replacement, verify with
  `gh auth status`, and confirm to the user that the old entry is the dead
  one — name it for them, since its date tells which is which.

If the token is compromised — visible in logs, pasted into a chat, anything
suspect — do not wait for expiry: revoke the current one on the token list
now, then run this maintenance pass.

## Scopes — three, and nothing else

`repo` (issues, contents, pushes), `project` (board fields and statuses),
`notifications` (the inbox). An organisation's board needs none of the
`org:` family — `gh`'s own subcommands may warn `Missing required token
scopes: 'read:org'` (`gh project view --owner`), but the raw API calls the
workflow uses (`gh api graphql` with `organization(login: …)`) do not. If
you prefer `gh`'s project subcommands over raw GraphQL, add `read:org` —
the only acceptable extra.
