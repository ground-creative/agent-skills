# The board

Work is planned on a GitHub Projects board, not in a conversation. A card is a
real issue in the repository the work touches. The board is where the plan,
the approval and the discussion live; the repository is where the code lives.

The failure this prevents is work that was requested, assigned and answered,
and then lost because nobody looked at the board — and code that changed with
no plan anyone agreed to.

## Where the board is

Every repository's `README.md` names it:

```markdown
## Where the work is planned

Board: https://github.com/orgs/Jinda-Outsourcing-Co-Ltd/projects/1
Project: Jinda Website
```

**Read the README before anything else.** It says which board the work belongs
to and which `Project` value the cards carry.

**If the README has no board link, ask the user which board to use, then write
it into the README.** Once, so nobody is asked twice.

**If the README has no `Project:` line, deduce it** — read the board's cards
whose `Repository` field is this repository and take their `Project` value. A
repository with no cards yet has no project to deduce, and the answer is a
question to the user.

## Two jobs

There are two, and they are different:

| | Follow up | Create |
| --- | --- | --- |
| Trigger | a card already exists, assigned to you, in a status that means you act | someone asks for something |
| Action | read what was asked, do it, answer, set the card back to `Waiting` | write the plan, create the card at `Waiting`, assign it to the requester |

Follow up comes first. It is the job that goes wrong when it is skipped.

## The statuses

| Status | Who acts | What it means |
| --- | --- | --- |
| `Waiting` | the requester | the plan is written, nobody has agreed to it yet |
| `In Review` | the requester | they are reading it — wait |
| `Requires followup` | the assignee | they asked questions; answer them |
| `Todo` | the assignee | approved, waiting to start |
| `In Progress` | the assignee | being worked on |
| `Done` | nobody | finished |

**`In Review` means wait. `Done` means done.** Neither is yours to act on
unless the card is assigned to you.

## Follow up

**A card assigned to you is work to do, not news to report.**

The board is checked before starting anything and before answering anything.
The cards that need you are the ones assigned to you whose status is one of:

- `Requires followup`
- `Todo`
- `In Progress`

**Order them by `Priority`** — `High` before `Medium` before `Low` — and take
them in that order. Everything else is not yours: `Waiting` and `In Review` are
waiting on the requester, `Done` is finished.
**`In Progress` is where work lands and where it can leave.** A card in
`In Progress` goes to `Done` when the work is finished, and back to `Waiting`
when something comes up that needs the requester. It is the only status a card
leaves for a reason other than being finished.
### The loop

1. **Read the whole card.** The comments are where the request lives — the
   body holds the plan, and a reply is usually in a comment. **Read every
   comment, and read the last one first**: it is the current request.
2. Do the work.
3. Answer in the card, as a comment. Say what was done and what the result
   was. If a question in the body is still open, answer it in the body.
4. **Set the card back to `Waiting`.** A card you have answered is waiting for
   the requester again, not for you.

**A reply that changes nothing is still a reply.** Answer, then set the status,
in that order — a card left in `Requires followup` after you answered it looks
exactly like a card nobody read.

**Do not report status instead of working.** A card assigned to you that needs
your answer is the work. The report comes after the answer, not instead of it.

**When you are asked what is going on, answer from the board, not from
memory.** Read the cards, read their comments, and say what the last message
was and what you did about it. A status report built from what you remember
about a card is how a reply gets missed and then reported as missing.

### Where the answer goes

| | |
| --- | --- |
| The plan | the card body, under `## Goal`, `## Plan`, `## Open questions` |
| Questions and their answers | the card body, under `## Decisions` |
| What you did | a comment |

**The body is the record.** A reader who was not there reads the body and the
comments and knows what happened.

### The issue shows a different status from the board

**The board's `Status` and the issue's own status are two things, and they
drift apart unless they are set together.**

GitHub syncs them only when the board and the repository have the **same
owner** — the same organisation, or the same personal account. When the board
belongs to an organisation and the repository to a person's account, they are
unrelated: moving a card on the board does not change the issue, and the issue
keeps whatever status it had.

**So the card says `Done` and the issue still says `Todo`.** Anyone opening the
issue sees work that looks untouched.

**Set both, every time.** The board's status is the workflow; the issue's
status is derived from it, and is never set on its own.

| Board status | Issue status |
| --- | --- |
| `Waiting` | `Backlog` |
| `In Review` | `In review` |
| `Requires followup` | `Todo` |
| `Todo` | `Todo` |
| `In Progress` | `In progress` |
| `Done` | `Done` — which closes the issue |

**`Done` closes the issue.** A card that says `Done` and an issue that is
still open are two different claims, and the issue is the one people open.

**Reading the issue is not reading the board.** If you need to know where a
card is, read the board. The issue's status is a summary for a reader who
found the issue on its own.

## Create

A request for something new becomes a card. The card is created **in the
repository the work touches**, with the plan in its body.

### The card

| Field | Value |
| --- | --- |
| Title | `<what it is>` — see the prefixes below |
| Repository | the repository the work touches — automatic |
| Project | the `Project` value for that repository |
| Status | `Waiting` |
| Priority | empty — the requester sets it |
| Assignee | the person who asked for it |
| Body | the plan |

**The card is assigned to the requester.** It waits with them for approval;
they hand it to whoever does the work. A card assigned to the developer from
the start asks the developer to approve their own plan.

**A card is a real issue, not a draft.** A draft has no comment thread and
notifies nobody, so a plan written on a draft cannot be discussed.

### The title

```
Change: <what changes>
Fix: <what is broken>
New: <what is added>
Ops: <what is changed on the server>
Docs: <what is documented>
Question: <what is being asked>
AI feature: <what it does>
Shared data: <what data>
```

Lowercase after the prefix, no trailing full stop. The title is read in a list
of many — it has to tell them apart.

### The body

```markdown
## Goal

What this has to achieve.

## Plan

How it will be achieved, at the level of decisions. Not code.

## Open questions

What is not decided yet, and what each answer changes.

## Decisions

_Answered here, in the body. The next agent reads this body back._
```

### The plan says what, not how

**A plan states what must be true. It does not write the implementation.**

| The plan states | The plan does not state |
| --- | --- |
| "a chat widget that answers questions about our services" | which API, which model, which file, which prompt |
| "prices and the FAQ are shared with other projects" | where they live, or their values |
| "English and Spanish" | which Spanish, until it is answered |

**How it gets built is decided when it is built**, against the repository's own
standards. A plan that specifies the implementation is a plan that will be
wrong.

### When there is no repository yet

A new project has no repository, so there is nowhere to create the issue. The
card is created in the repository that will hold it, or — if it does not exist
yet — the project is raised as a card on the board like any other, and the
repository is created when the work is approved.

**A repository without a `dev` branch has no place to work.** Create `dev`
before the first change, in the same change that adds the README.

## Pull requests and cards

**A pull request names the card it belongs to** — `Closes #N` in the
description. GitHub then shows the pull request on the card, and the card on
the pull request. The card is where the plan is; the pull request is the
change; the link between them is one line.

**The card moves to `Done` when the change is merged**, not before.

## Never

- Start or report work without checking the board for cards assigned to you.
- Work a card in `In Review` or `Waiting` — those are waiting on the requester.
- Leave a card in `Requires followup` after you answered it.
- Report on a card instead of answering it. The answer is the work.
- Set the board's status and leave the issue's status behind. Set both.
- Write an implementation plan. State what must be true.
- Create a draft card. A draft cannot be discussed and notifies nobody.
- Set `Priority`. The requester sets it.
- Push to `main`, or merge a pull request. See [git.md](git.md).
- Put a login or a project name in this file. The board and the repository
  README hold those; they change.
