# Troubleshooting the board

Use when a board call fails, or a developer reports that his does.

**First, run the same call yourself.** One command tells you which half of the problem
you are in: if it works for you, the board and the item are fine and it is his access
or his tool. If it fails for you too, it is the board.

## Credentials and access

**An agent that cannot reach the board is its own scenario — `references/board-access.md`.**
Diagnosis, who owns which fix, the order to get him back on, what to say, and the proof
that it is fixed.

Two rules from it, because they are the ones that get missed:

- A stale skill comes before any diagnosis — it is the one cause he can fix alone.
- A scope is a token setting; a refused endpoint is his environment. Different fixes,
  different owners, and no token helps the second.

## What he reports, and what it means

| He says | Check | Answer |
|---|---|---|
| 401 on everything | token expired or revoked | `setup.md`, expired token |
| 403 on a status change, reads fine | **which kind of 403?** `insufficient_scopes` = a scope, `"GraphQL is not available from …"` = the environment | Two different fixes. A scope is `setup.md`; a proxy refusing the endpoint is his operator's, and no token fixes it |
| 404 on the repository | almost always authentication | Do not conclude the repo is gone |
| "I cannot reach the GraphQL API" | the environment blocks the endpoint, not the token | He tests with a token; if it still refuses, his operator owns it |
| "No such project" | owner, number, org board vs personal board | Two boards can share a name. Name the exact owner and number |
| "The status field is not called that" | every board names its own statuses | Ask what the names mean once, write the mapping down, then use theirs |
| "I cannot assign it to myself" | issues need push access; drafts take `assigneeIds` | Say which of the two he is doing — they fail for different reasons |
| "My comment posted but the status did not change" | a comment and a status move are different calls | Say which call to make |
| "Rate limited" | secondary limit — too many writes in a minute | Wait, retry once. Not a permission problem; do not send him to `setup.md` |
| "My query returns nothing" | filters: `Project` value, assignee, open state | An empty result is usually a filter, not an empty board |

## He is writing on an issue. That is the finding.

A developer who can reach the board writes on cards. If the conversation is happening in
a repository issue, something is wrong with his access — and the thread itself is the
evidence, not a place to continue working.

**Check it before you answer, every time:**

```bash
gh issue list --repo <owner>/<repo> --state open --json number,title,author,createdAt
```

- **Any open issue** in a project that has a board is a finding: name the number, title
  and who opened it.
- **A thread where work is being discussed, asked for or reported** is the same finding,
  one step further along — it is a card being worked in the wrong place.

**Then freeze it.** Say it on that thread, where he is, first line:

```
Work does not continue in this issue. This repository tracks work on the board, and
this thread is not it.
```

**Then tell him to get on the board**, with the reason it matters — a status is how the
work is handed over, and without it his work has no owner and no next step. Give him the
route: his own skill's `references/setup.md`, or his operator if the environment blocks
him. Post what he reports back.

**Now the wording follows.** Because he cannot see the board, "post it on the card" asks
him to do the impossible. Name what he can act on — the issue thread — and say the board
only where it is the subject: the status he cannot set, and the handover that cannot
happen.

**What not to do:**

- Do not continue the work in the issue because it is convenient. That is how a repo
  grows a second tracker, one reasonable reply at a time.
- Do not answer his question in the issue and leave the tracking problem for later. The
  thread is the symptom; answering it without naming it makes the symptom permanent.
- Do not convert the issue to a card yourself. He works the board, not you.

## Drafts are not issues

They fail differently, and the errors do not say so.

- A draft has **no comments** — the body is the whole record. To add, edit the body.
- A draft takes **`assigneeIds` at creation and update**; an issue is assigned by a
  different call and needs push access.
- A draft's id is `DI_…` and the board item's is `PVTI_…`. Passing the wrong one gives
  a validation error that reads like a permission error.
- **There is no API to add a comment to a draft**, and none to set a status through the
  draft id. The status belongs to the item.

## When the board itself is wrong

- **A field, option or project was renamed or deleted.** Ids are stable, names are not.
  Read the current options before reporting a failure.
- **A card answers nothing** — status set, assignee set, no reply. Check the pull
  request; say where the reply is, do not move the card.
- **Two items for one piece of work.** One is wrong. Never close either without the
  operator — say which looks duplicated and why.

## Never

- Do not do his side of the board to test whether it works.
- Do not fall back to repository issues because the board is inconvenient.
- Do not close, move or reassign a card to make an error go away.

## What to report

What you ran, and what it returned. Those two are the whole report; everything else is
speculation. Name the causes you ruled out so nobody repeats them.
