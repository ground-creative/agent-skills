# Setup and maintenance

This file answers two things, for whoever is confused about setup:

1. **The agent reads it to run setup with the user** — it is a procedure.
   The agent walks the user through it line by line, doing the terminal
   parts itself and telling the user exactly what to click.
2. **The user reads it to understand and maintain their setup** — it answers
   what a token is, how long it lasts, where it is remembered, and what to
   do when something stops working.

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

The split of work during setup is fixed: **the user does what only they can
do in a browser; the agent does everything in the terminal**, reading the
steps out one line at a time — never handing over a block to paste blindly.

## The parts

Setup is a shared job with two sides, and each side should know only half:

- **The user's side** — two moments in a browser, nothing more:
  1. token creation — open *Settings → Developer settings → Tokens (classic) →
     Generate new token (classic)*, name it with today plus 90 days (like
     `agent-board-work-2027-03-13`),
     tick the three scopes `repo`, `project`, `notifications`, and set
     expiration to 90 days; copy the token GitHub shows exactly once;
  2. the SSH key — paste the key the agent generates into
     *Settings → SSH and GPG keys* when told which is which.
  Everything else is not theirs to know: the terminal parts are spoken to
  them, not by them. What they remember: **90 days from today, and the name
  says when**.
- **The agent's side** — the terminal, and the after-care: run the login
  (`gh auth login --with-token`), verify with `gh auth status`, generate and
  test the SSH key, watch the repository, and **own the maintenance** —
  `gh auth status` is its probe on every board visit, expiry warnings are
  spoken a week out, failures are diagnosed (401 → replacement), and
  compromised tokens are revoked immediately by telling the user exactly
  which button on which page, then renewing.

## The order

| Step | Who | What |
| --- | --- | --- |
| 1. Check what exists | agent (terminal) | `gh auth status` — logged in? which account? which scopes? and `git remote -v`. Half of these conversations end here: everything was already configured and nobody remembered. Say what you found and let the user decide to continue. |
| 2. Create the token | user (browser) | Open `https://github.com/settings/tokens` → *Generate new token (classic)* → name it to carry its expiry date, like `agent-board-work-2027-03-13` → tick exactly three scopes: `repo`, `project`, `notifications`. Nothing else. **Expiry: 90 days.** |
| 3. Load it | user → agent (terminal) | The token displays **once**. The user pastes it into the terminal you are working in — **never into a chat message** — and you run `gh auth login --with-token`. `gh auth status` afterwards is the receipt: account and scopes. From then the credential store remembers it; nobody sees the token again. |
| 4. SSH for git | user adds key, agent tests | A push wants a key, not the token. If pushes already work, skip. Otherwise: agent runs `ssh-keygen -t ed25519`; user adds the **public** half under *Settings → SSH and GPG keys*; agent runs `ssh -T git@github.com` and expects *"Hi \<username>!"*; the remote becomes `git@github.com:<owner>/<repo>.git`. (Deploy keys — per-repo, read-only unless write is ticked — exist for when the key must not be account-wide; the card's task states them when they are needed.) |
| 5. Watch the repository | agent (terminal) | `gh api -X PUT repos/<owner>/<repo>/subscription` — so replies flow to the inbox. One per repository, at the moment its first card arrives. |
| 6. The record | neither — it exists already | The expiry date lives in the token's **name** (`agent-board-work-2027-03-13`), shown by `gh auth status` whenever asked. A token is account-level: no card, no project attachment, nothing else to do. |

## Maintenance — the token dies at 90 days

The token expires. What a user experiences, and what to do:

| When | What happens | Who does what |
| --- | --- | --- |
| Day ~83 | `gh auth status` shows the expiry approaching (the agent runs it on every board visit). The agent says: *"the board token expires on 13 March — a two-minute replacement, now or later?"* | agent warns; user says "now" or "later" |
| Replacement day (user says go, or day 90 silently passed and a call failed) | User creates the replacement the same way as step 2 (same page, same three scopes, name with the NEW date), pastes it, agent runs `gh auth login --with-token` | user: browser + paste; agent: terminal |
| Straight after | The user deletes the dead token from their token list so nothing reuses it | user deletes (the agent points at which entry); agent verifies with `gh auth status` |

**GitHub sends nothing** on expiry — the agent's warning, spoken from the
expiry date it read in the token's name, is the notification. A
**compromised** token skips the calendar: the user revokes it the same
minute the compromise is known and the replacement runs at once.
