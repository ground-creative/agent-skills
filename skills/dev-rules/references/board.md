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

**If there is no README at all, the question is the same**: which board and
which project? Ask it once, then create the README with the board section in
it — that is part of the work.

**If there is no repository anywhere in sight — the request was made outside
any project folder** — ask which project it belongs to, once. The answer
cannot be written into a README that does not exist, so say plainly that this
question will come back in a new conversation unless the host records it
somewhere permanent (its own notes, or the workspace README if there is one).
Do not pretend a guess is memory.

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

### What a progress check reports back

A progress check ("anything happen on the board?", "check our progress") is a
**reading job**, not a doing job — and the reading has a shape, because the
requester is not technical and cannot read a GitHub UI:

| The ask | The report |
| --- | --- |
| one project's progress | for that project: what changed since last look, which cards wait on the requester's reply, and the single most urgent reply they owe |
| all progress, no project named | the same, rolled up over every card assigned to us — newest replies first, then a one-line list of who owes what |
| one card named | that card's story: the task, the last reply, what is open |

The report is a table or a short list in plain words — card title, current
state, **who acts next**. It ends by saying what would move things forward and
offering to do it: *"Card 3 waits on your reply to Q2 — want me to draft it as
a question you can answer in one line?"* Never end a progress report on a
card the requester must answer without naming the exact question they owe.

### When the reply is missing what it should carry

A requester who is not technical answers with half the information — "yes",
"do it", a phone number with no area code. **The reply is still the
instruction; do what it plainly says.** What it does *not* decide — the
technical side, the pattern, where things live — the agent still deduces
itself. The only time to go back to the card is when the reply is genuinely
ambiguous between two different pieces of work. Then ask one plain question in
the card and keep that card waiting; the loop moves to the next card.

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
| Project | the value the README names — or **`new project`** when the work is starting one, so it is obvious the card is a request, not a change to something that exists |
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

**`Production` is a board status that is not ours.** Some boards carry a
status for work that is live in production — it is set by the requester or
their team when they deploy, not by the developer. The agent reads it as
"this change is live and confirmed"; it never sets a card to `Production`
itself, and never moves a card *from* `Production`. If a board's stage names
differ from these, ask the requester what theirs mean before moving anything —
once.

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
