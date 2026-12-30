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

| He says                                           | Check                                                                                                                | Answer                                                                                                                          |
| ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| 401 on everything                                 | token expired or revoked                                                                                             | [secrets.md](../secrets.md), credential recovery                                                                                |
| 403 on a status change, reads fine                | **which kind of 403?** `insufficient_scopes` = a scope, `"the MCP server is not available from …"` = the environment | Two different fixes. A scope follows [secrets.md](../secrets.md); a blocked MCP server is his operator's, and no token fixes it |
| 404 on the repository                             | missing or unauthorized access                                                                                       | Do not conclude the repo is gone                                                                                                |
| "The board MCP server is not reachable"           | the environment blocks the MCP server, not the token                                                                 | He tests with a token; if it still refuses, his operator owns it                                                                |
| "No such project"                                 | owner, number, org board vs personal board                                                                           | Two boards can share a name. Name the exact owner and number                                                                    |
| "The status field is not called that"             | every board names its own statuses                                                                                   | Ask what the names mean once, write the mapping down, then use theirs                                                           |
| "I cannot assign it to myself"                    | issues need push access; drafts take `assigneeIds`                                                                   | Say which of the two he is doing — they fail for different reasons                                                              |
| "My comment posted but the status did not change" | a comment and a status move are different calls                                                                      | Say which call to make                                                                                                          |
| "Rate limited"                                    | secondary limit — too many writes in a minute                                                                        | Wait, retry once. Not a permission problem; do not send him to credential recovery                                              |
| "My query returns nothing"                        | filters: `Project` value, assignee, open state                                                                       | An empty result is usually a filter, not an empty board                                                                         |

## Check whether the issue is the card

An issue backing a board item **is the card**, and a conversation in its comments is
normal. Only an unlinked standalone issue is a second tracker. Check the board linkage
before treating the thread as an access failure.

**For a standalone issue**, follow [board.md](../board.md), _Standalone issues are a
second tracker_. Reconcile it with the board rather than creating another card for the
same work. Do not assume an access failure until the developer actually reports or shows
one.

**When board-backed work cannot be recorded**, say so on the thread where he is:

```
This work has no board record, so board-dependent work cannot continue here.
The board status is how the work gets an owner and a next step.
```

Then give him the route from [board-access.md](../board-access.md): his own access
recovery, or his operator if the environment blocks him. Ask for the write outcome;
if it fails, the failed command, exact error and endpoint.

**What not to do:**

- Do not flag a board-backed issue merely because it is a repository issue.
- Do not continue board-dependent work in a standalone issue because it is convenient.
- Do not silently convert or close the issue. Show the proposed reconciliation first.
- Do not write the developer's report or required status for him.

## Drafts are not issues

They fail differently, and the errors do not say so.

- A draft has **no comments** — the body is the whole record. Read and reply through
  `board_draft_read` and `board_draft_reply`.
- A draft's assignee is set through `board_create_draft` or `devops_reassign_card`; an
  issue-backed card is assigned through `board_create_card` or `devops_reassign_card`.
- Draft ids and board-item ids are different; pass the repository/number for an issue
  card, or the exact title for a draft, to the matching tool. Passing the wrong kind
  gives a validation error that reads like a permission error.
- There is no comment API on a draft; use `board_draft_reply` for the body sections.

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
