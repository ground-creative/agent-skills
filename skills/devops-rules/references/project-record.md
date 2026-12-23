# The project record — one card per project

What state a project is in: what is known, what was asked and what the answer was,
what was checked and when, what is next. Cards close; this record persists. Its title,
`Project` value and devops assignee remain stable; its body and status change.

It lives on the board as a **draft item** — no issue, no repository file. Every project
with a declared board has one; explicitly boardless projects and work in `Miscellaneous`
have no board record. It is separate from `[devops environment] <project>`.

The summary is restricted to authorized devops/operators. Personal-data answers, account
holders and infrastructure references may be sensitive even without secrets. If the board
cannot enforce that readership, store only non-sensitive state and a reference to the approved
access-controlled record. Never place secret values or personal data in this summary.

## Finding it, creating it

The title is the key: **`[devops record] <project>`** — e.g. `[devops record] sign2log.com`.

1. List the board items of the project and look for the title beginning `[devops record]`.
2. Found → read the body. It is the whole record.
3. Not found → create it:

| Field    | Value                                        |
| -------- | -------------------------------------------- |
| Title    | `[devops record] <project>`                  |
| Project  | the project's value                          |
| Status   | the state of the record — see _Status_ below |
| Assignee | you — always                                 |

## Status — the record's state, moved with it

The record uses the board's statuses like every other item. It is moved at the end of
every task, to what the task left:

| Status              | The record is                                                                 |
| ------------------- | ----------------------------------------------------------------------------- |
| `Todo`              | created, the first look not done                                              |
| `In progress`       | being checked or updated right now — only while that is happening             |
| `Done`              | current: the look is finished, the _To do_ list is empty, nothing is owed     |
| `Requires followup` | current, and a question you asked is owed — a card is open with the developer |
| `Waiting`           | current, and devops owes an answer                                            |
| `In review`         | current, and the developer's work is being read                               |
| `Paused`            | the operator parked the project                                               |

`Production` is never the record's — it is not a deployment. A finished task sets
`Done`; the next task sets `In progress` again, then the state it leaves.

The **assignee** is always you: the record never changes hands. Durable ownership is separate
from `Status`; a project-state change never triggers reassignment.

Body: the checklist below, first line saying what the card is.

```markdown
devops record — authorized devops/operators only. Current project state, not tasks or
environment specifications; tasks are work cards and environments have their own record.

## Checklist

...

## To do — devops

- [ ] <what devops still has to do: ask, check, review>

## Next

...

## Notes

...
```

## The checklist — overwrite each row in place

| Item                 | What it holds                                                                                                                         |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| What it is           | one line; full repository URL; board URL and `Project`; `dev` → `main`. This is how board-first work discovers repository `AGENTS.md` |
| Business facts       | what the business does and offers, prices, FAQ, chat assistant, forms and their recipients — asked card #N, date; the answers         |
| Personal data        | which law, controller, legal basis, retention, visitor rights — asked card #N, date; the answers ([privacy.md](privacy.md))           |
| Live                 | public URL, deployed commit and last verified result; link `[devops environment] <project>` for runtime, data and backup details      |
| Routes and languages | every route and locale, last checked date and result                                                                                  |
| Forms                | each form: works end to end; where the submission lands; captcha — present? type? fails closed?; rate limit; notification             |
| Mail / DNS           | sender, SPF, DMARC, MX — a notification that gets quarantined is a product bug invisible in the code                                  |
| Accounts             | admin or back-office users, who holds them                                                                                            |
| Repo                 | guidelines on the standard, checks pass or fail, open PRs — checked date                                                              |
| Open                 | outstanding items and blockers, without repeating the current _Next_ action                                                           |

The **answers are the point**: a price, an FAQ, the name of the law, the controller —
none of it is in git or in a card's status. The answer goes in the row with the card
number and the date it came back on.

**To do — devops** — the checklist of what is still open for you: questions to ask,
checks to run, reviews to do. This is the plan that carries the turn, like a plan file
for a change: a line is ticked only when the work is done, and an unticked line is why
the record is not `Done`. Add lines as work appears; delete none you have not done.

**Next** — one current next action only, with its linked card and current wait where
applicable. Replace it when the action changes; completed actions belong in the relevant
checklist row, not in an accumulating _Next_ history.

**Notes** — what cost an hour to find and would cost it again.

## Does not go in

- Commit hashes, diffs, what changed in the code — `git log` has it. Only the
  deployed commit as the _Live_ row.
- Per-card status history or turn tracking — the board has it. _Next_ names only the
  current action and wait.
- A dated diary — overwrite the row; the _Checked_ date is the history.
- Environment/host facts — paths, ports, runtimes, access or machine design. Link the
  appropriate `[devops environment]` record; do not copy its contents here.
- Instructions to the developer or their report. This summary is for authorized
  devops/operators; developer communication belongs on the relevant work card.

## When you touch it

- First look at a project — find the record, or create it.
- After a check (routes, form, deploy, review) — update the row and its date.
- When you ask for something (business facts, personal data) — replace **Next** with the
  current ask and its card number; retain its date and answer in the relevant checklist row.
- When an answer comes back — the answer into the row, with card number and date.
- **When current project state changes, update the record's state and _Next_** rather than
  leaving them from before the work. Routine work progress remains on its work card; do not
  rewrite this record merely to prove activity.
- Before anything about the project — read it first.

Editing the record is devops's own maintenance on a card nobody else holds: it is written
directly. Approval is required only for developer-facing replies, substantive edits to a
developer-owned card, scope or ownership changes, acceptance decisions, closure or deletion.

The developer does not edit or move it: the record is devops's, not his.
