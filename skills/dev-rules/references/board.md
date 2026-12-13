# The board

Work is planned on a GitHub Projects board, not in a conversation. A card is a
real issue in the repository the work touches. The board is where the request,
the approval and the discussion live; the repository is where the code lives.

The foundation of everything here is **one question asked in plain words**. The
requester is not technical and does not know architecture — so the agent does
not ask them about it. It asks what is needed and why, opens the issue, and
waits. The reply is the approval, and it carries the actions.

## Where the board is

Each repository's `README.md` names its own board, under a heading like
*Where the work is planned*:

```markdown
## Where the work is planned

Board: <link to the GitHub Projects board>
Project: <the project value cards for this repository carry>
```

**Read the README before anything else.** It says which board the work belongs
to and which project value the cards carry.

**If the README has no board section, ask the user which board to use — once —
then write the section into the README**, so the same question is never asked
twice. A repository whose README lacks the section is a bug in the README.

**Never hardcode a board link or a project name in this skill.** The link
changes; the README is the one place that holds it.

## Two jobs

There are two, and they are different:

| | Follow up | Create |
| --- | --- | --- |
| Trigger | a card exists with a reply you have not acted on | someone asks for something |
| Action | read the reply, do what it asks, answer in the card, wait again | ask what is needed — in plain words — then open the card and wait |

Follow up comes first. It is the job that goes wrong when it is skipped.

## Follow up: the loop

Before any work, and before any report: check the cards assigned to you, oldest
unanswered reply first. For each:

1. **Read the last comment first.** Not what you remember of the card — what
   was last said. A report built from memory is how a reply gets missed.
2. **The reply is the approval and it carries the actions.** The requester answers
   your questions; what they answer is what you do. If their answer is
   ambiguous, ask one clarifying question in the card and keep waiting — do not
   guess.
3. **Do the work**, by the rules of the reference it needs — maintenance for a
   change to existing code, `new-project.md` for something with no repository
   yet, git.md for every commit and PR.
4. **Answer in the card** — what you did and how you verified it, in words the
   requester can follow in a minute.
5. **Move the card back to `Waiting`** and set Status on the board **and** on
   the issue (`Waiting` on the board, `Backlog` on the issue). Set both, every
   time — see *Two statuses below*.

A status report is not the work. The answer on the card is the work.

## Create: the task

Someone asks for something — a change, a fix, a feature, a new project. The
agent's job is to ask the right plain questions and open one issue.

### What you ask — and what you never ask

**Ask, in the requester's words:**

- *Change:* **what is needed?** One line of their own words.
- *Fix:* **what is broken, and what should it do instead?**
- *Why is it needed?* — what they hope it will do for them.
- Anything obviously unclear in what they described, one question at a time.

**Never ask them:**

- anything about architecture, data, where things live, or how it is built;
- anything with a technical word in it.

**Deduce the technical side yourself** — from the repository's README and code
— and write it into the plan yourself. A non-technical requester has no way to
answer "where does the data live", so the answer must come from the agent
reading the project, not from the user.

### The card

| Field | Value |
| --- | --- |
| Title | `Change: <what is needed>` or `Fix: <what is broken>` — after the requester's words |
| Repository | the repository the work touches |
| Project | the value the README names |
| Status | `Waiting` on the board, `Backlog` on the issue |
| Priority | empty — the requester sets it |
| Assignee | the person who asked for it |
| Body | the card body below |

**The card is assigned to the requester.** It waits with them; their reply
approves it and carries the actions.

### The card body

Four sections, in plain words first and technical detail underneath:

```markdown
## The task

Change: add a phone field to the contact form.

In plain words: what the requester asked for, and why it is needed —
in their own words.

Change / Fix: <one line>

A non-technical reader must understand this section. The technical lines
underneath explain it to whoever builds it, not to the requester.

## What is needed

<what is needed, and what the technical reading of the repository implies —
which files, which page, where the value comes from — written by the agent,
from the code, so the requester is never asked>

## Questions

One numbered list. The requester answers each in a comment; the answers
are the instructions. If nothing is unclear, write "None — waiting for
approval."

## Approval

_Awaiting reply from the requester. The reply is what gets done; do not
start before it arrives._
```

### What says what, not how

The task states what must happen. It does not pick an API, a model, a library
or a file structure — those are decided when the work is done, against the
repository's own standards, and `new-project.md` decides the pattern for
something with no repository yet.

## Two statuses

The board's status and the issue's own status are two fields, and GitHub keeps
them in sync only when board and repository have the same owner. Set both,
every time, or one of them lies:

| On the board | On the issue |
| --- | --- |
| `Waiting` | `Backlog` |
| `In Progress` | `In progress` |
| `Done` | `Done` — which closes the issue |

**`Done` closes the issue.** A card marked done while the issue stays open is
two different claims, and the issue is the one people find.

**Reading the issue is not reading the board.** The board is the workflow; the
issue status is a summary for someone who found the issue on its own.

## Never

- Start or report work without checking the board for cards assigned to you.
- Ask the requester about architecture, data, or any technical decision —
  deduce it yourself and put it on the card.
- Work a card before the reply that approves it arrives.
- Guess what an ambiguous reply meant — ask in the card, once.
- Leave a card in `Waiting` after answering it — set both statuses.
- Set `Priority`. The requester sets it.
- Hardcode a board link, a project name or a login in this file or the skill.
- Push to `main`, or merge a pull request. See [git.md](git.md).
