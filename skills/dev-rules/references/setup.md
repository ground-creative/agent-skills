# Setup and maintenance

One job, one file: how a user's machine and account get **ready** to run the
board workflow — `gh` logged in, a token with the right scopes, SSH for git,
repositories watched — and how they are **maintained** afterwards. Nothing
here is about the board flow itself; the flow lives in
[board.md](board.md), and this file is opened only when a step fails or is
missing.

The split of work during setup is fixed: **the user does what only they can
do in a browser; the agent does everything in the terminal**, reading the
steps out one line at a time — never handing over a block to paste blindly.

## The order

| Step | Who | What |
| --- | --- | --- |
| 1. Check what exists | agent (terminal) | `gh auth status` — logged in? which account? which scopes? and `git remote -v`. Half of these conversations end here: everything was already configured and nobody remembered. Say what you found and let the user decide to continue. |
| 2. Create the token | user (browser) | Open `https://github.com/settings/tokens` → *Generate new token (classic)* → name it to carry its expiry date, like `agent-board-work-2027-03-13` → tick exactly three scopes: `repo`, `project`, `notifications`. Nothing else. **Expiry: 90 days.** |
| 3. Load it | user → agent (terminal) | The token displays **once**. The user pastes it into the terminal you are working in — **never into a chat message** — and you run `gh auth login --with-token`. `gh auth status` afterwards is the receipt: account and scopes. From then the credential store remembers it; nobody sees the token again. |
| 4. SSH for git | user adds key, agent tests | A push wants a key, not the token. If pushes already work, skip. Otherwise: agent runs `ssh-keygen -t ed25519`; user adds the **public** half under *Settings → SSH and GPG keys*; agent runs `ssh -T git@github.com` and expects *"Hi \<username>!"*; the remote becomes `git@github.com:<owner>/<repo>.git`. (Deploy keys — per-repo, read-only unless write is ticked — exist for when the key must not be account-wide; the card's task states them when they are needed.) |
| 5. Watch the repository | agent (terminal) | `gh api -X PUT repos/<owner>/<repo>/subscription` — so replies flow to the inbox. One per repository, at the moment its first card arrives. |
| 6. Leave the expiry where it will be found | agent (board) | Comment on the project's first card: *"Setup note: token expires \<the date in the token's name>."* That card is what every progress check of this project reads earliest. |

The user does steps 2 and the key half of 4 — that is all. The agent never
touches the token beyond the paste, never stores it anywhere except the
credential store, and never writes it into a card, a file or a message.

## Scopes — three, and nothing else

`repo` (issues, contents, pushes), `project` (board fields and statuses),
`notifications` (the inbox). An organisation's board needs none of the
`org:` family — the token shows `Missing required token scopes: 'read:org'`
warnings from `gh`'s own subcommands (`gh project view --owner`), but the
raw API calls the workflow actually uses (`gh api graphql` with
`organization(login: …)`) do not. If `gh`'s project subcommands are preferred
over raw GraphQL, add `read:org` — that is the only acceptable extra.

## Token lifetime and renewal

Classic tokens live **90 days** by choice: long enough not to annoy, short
enough that a leaked one dies on a date everyone knows. The expiry date is
remembered twice: **in the token's name** and **in the expiry note on the
project's first card** (setup step 6).

**There is no renewal — there is replacement.** Generate a new token with
the same three scopes, `gh auth login --with-token`, delete the old entry on
the same token list. GitHub sends **nothing** when a token dies — no email,
no banner, no inbox item; calls just start failing with 401. Two detectors
cover it:

- **Planned:** the agent reads the expiry note on every progress check of
  that project, compares it with today's host date, and **warns the user
  within seven days of the date**: *"Heads up: the board token expires on 13
  March — replacement is a two-minute job, now or then?"*
- **Unplanned:** a board or repo call fails with 401 → `gh auth status`
  names the cause → run the replacement ceremony.

A token that is compromised does not wait for expiry: **revoke immediately**
on the token list, then run the replacement.
