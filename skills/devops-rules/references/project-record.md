# The project record — one card per project

What state a project is in: what is known, what was asked and what the answer was,
what was checked and when, what is next. The board says whose turn it is today and
cards close; this card does not move and holds the state.

It lives on the board as a **draft item** — no issue, no repository file, nothing the
developer has to trip over. Every project has one, and every task on a project
touches it; work in `Miscellaneous` — no project — has no record.

## Finding it, creating it

The title is the key: **`[devops record] <project>`** — e.g. `[devops record] sign2log.com`.

1. List the board items of the project and look for the title beginning `[devops record]`.
2. Found → read the body. It is the whole record.
3. Not found → create it:

| Field | Value |
| --- | --- |
| Title | `[devops record] <project>` |
| Project | the project's value |
| Status | the state of the record — see *Status* below |
| Assignee | you — always |

## Status — the record's state, moved with it

The record uses the board's statuses like every other item. It is moved at the end of
every task, to what the task left:

| Status | The record is |
| --- | --- |
| `Todo` | created, the first look not done |
| `In progress` | being checked or updated right now — only while that is happening |
| `Done` | current: the look is finished, the *To do* list is empty, nothing is owed |
| `Requires followup` | current, and a question you asked is owed — a card is open with the developer |
| `Waiting` | current, and devops owes an answer |
| `In review` | current, and the developer's work is being read |
| `Paused` | the operator parked the project |

`Production` is never the record's — it is not a deployment. A finished task sets
`Done`; the next task sets `In progress` again, then the state it leaves.

The **assignee** is always you: the record never changes hands. That is the one
exception to "the status decides the assignee" — the record's status says the
project's state, its assignee says the record is devops's.

Body: the checklist below, first line saying what the card is.

```markdown
devops record — devops only. Not the standard, not tasks; tasks are cards.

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

| Item | What it holds |
| --- | --- |
| What it is | one line; repository; board URL and `Project`; `dev` → `main` |
| Business facts | what the business does and offers, prices, FAQ, chat assistant, forms and their recipients — asked card #N, date; the answers |
| Personal data | which law, controller, legal basis, retention, visitor rights — asked card #N, date; the answers ([privacy.md](privacy.md)) |
| Live | URL; what serves it; deployed commit; data path; backup |
| Routes and languages | every route and locale, last checked date and result |
| Forms | each form: works end to end; where the submission lands; captcha — present? type? fails closed?; rate limit; notification |
| Mail / DNS | sender, SPF, DMARC, MX — a notification that gets quarantined is a product bug invisible in the code |
| Accounts | admin or back-office users, who holds them |
| Repo | guidelines on the standard, checks pass or fail, open PRs — checked date |
| Open | what is next, what is waited on, what is blocked |

The **answers are the point**: a price, an FAQ, the name of the law, the controller —
none of it is in git or in a card's status. The answer goes in the row with the card
number and the date it came back on.

**To do — devops** — the checklist of what is still open for you: questions to ask,
checks to run, reviews to do. This is the plan that carries the turn, like a plan file
for a change: a line is ticked only when the work is done, and an unticked line is why
the record is not `Done`. Add lines as work appears; delete none you have not done.

**Next** — the one thing to do now, and what is being waited on: a card number,
what was asked there, since when. A question goes on the card and its card number
lands here in the same session — an ask that is only on the card is forgotten.

**Notes** — what cost an hour to find and would cost it again.

## Does not go in

- Commit hashes, diffs, what changed in the code — `git log` has it. Only the
  deployed commit as the *Live* row.
- Card statuses and who owes what — the board has it.
- A dated diary — overwrite the row; the *Checked* date is the history.
- Host facts — paths, ports, how the machine is built: the host's `AGENTS.md`.
- Anything written about the developer — the card sits on the board he reads.

## When you touch it

- First look at a project — find the record, or create it.
- After a check (routes, form, deploy, review) — update the row and its date.
- When you ask for something (business facts, personal data) — the ask in **Next**
  with its card number; the answer into the row, with card number and date.
- When an answer comes back — the answer into the row, with card number and date.
- **Every project task ends with the record updated** — the state and *Next* after
  the task, not left from before it. A task that changed nothing in the record was
  not recorded.
- Before anything about the project — read it first.

Editing the record is devops's own maintenance on a card nobody else holds: it is
written directly. Every other board write is shown to the operator first.

The developer does not edit or move it: the record is devops's, not his.
