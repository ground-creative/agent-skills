# The board

Work is planned on a projects board and done in repositories. A card holds
the plan; its issue holds the work.

**Whose turn it is** — the two fields decide everything: `Waiting` = the
requester's turn | `Requires followup` with a reply on it = yours |
`In Progress` = being worked.

**Your cards** = assigned to you, board status in a working status, issue
open. Nothing else. A card assigned to someone else is theirs whatever is
said on it.

## Where the board is

1. Read the project's README before anything else. Its *Where the work is
   planned* section names the board link and the `Project` value cards carry.
2. Section missing: ask which board once, then write the section in.
3. README missing: same, and create the README.
4. Request made outside any project folder: ask which project once, and say
   plainly the answer will not survive the next conversation. Never guess.
5. Never hardcode a board link, project name or login in the skill.

## Check the board

Every check — "check the board", "any activity", follow-up work, progress
reports — starts with the triage query. Not conversation memory, not the
notification inbox.

### Triage query — "which cards are mine to act on?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 10) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name } } } content { ... on Issue { number title assignees(first: 5) { nodes { login } } status { name } state comments(last: 5) { nodes { author { login } createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number) | select(any(.content.assignees.nodes[]; .login == "<me>")) | select(.content.state == "OPEN") | select([.fieldValues.nodes[].name] | index("Todo") or index("In Progress") or index("Requires followup") or index("In Review")) | {n: .content.number, board: ([.fieldValues.nodes[].name] | map(select(. != null))), issueStatus: .content.status.name, last: (if (.content.comments.nodes | length) > 0 then (.content.comments.nodes | last | {by: .author.login, at: .createdAt}) else null end)}]'
```

- Fill `<org>`, `<nr>`, `<me>` from the README and `gh auth status`; paginate
  with `endCursor` while `hasNextPage`.
- Reads back your cards, in this board's working statuses, issues open, with
  newest comment and its author.
- Stage names differ on another board: correct the status list to that
  board's names. Names follow the board, never the reverse.

### Lookup query — "what is happening on card N?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 10) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name } } } content { ... on Issue { number title state stateReason assignees(first: 5) { nodes { login } } status { name } comments(last: 5) { nodes { author { login } createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number == <N>) | {n: .content.number, title: .content.title, issueState: .content.state, board: ([.fieldValues.nodes[].name] | map(select(. != null))), assignees: [.content.assignees.nodes[].login], comments: [.content.comments.nodes[] | {by: .author.login, at: .createdAt}]}]'
```

- No filter: returns the card wherever it sits — someone else's, `Waiting`,
  `Done`, `Production`.
- Reading either result: **board status is the workflow's truth**; the
  issue's open/closed state may lag it. Closure belongs to the requester.
  Report the board status; mention issue state only when the two disagree.
- Drift (board claims work, issue closed): note once in the card. Never move
  the board column to match, never close anything.

### Notifications — a prompt, never the check

Run the inbox only after triage, for what the query cannot see: an
@mention, an unassigned thread the requester started, anything freshly
`Done`.

```bash
gh api notifications
gh api notifications --jq '.[] | select(.unread)'
```

- An unread entry triage already covers is not news; act on the card.
- Your own comments, moves and reassignments notify nobody.
- Watching: when a repository becomes a working project (its first card), run
  `gh api -X PUT repos/<owner>/<repo>/subscription`
- Login, token or watch missing → [references/setup.md](references/setup.md).

### Saved views

The team's saved views are UI filters. You cannot read them, never mention
them, never recreate them — the two queries are how you look at the board.
If the user cannot find a card: run lookup, report what it shows (number,
title, status, assignee). The fix is on their side of the screen.

## Two jobs

| | Follow up | Create |
| --- | --- | --- |
| Trigger | a reply you have not acted on | someone asks for something |
| Action | do the reply, answer, wait again | ask plain questions, place the card, wait |

Follow up first.

## Follow up: the loop

Run triage. Oldest unanswered reply first. Reply in `Requires followup` =
your turn. For each card:

1. Read the last comment. Never act from memory of the card.
2. The reply is the instruction; do what it plainly says. Ambiguous: one
   clarifying question in the card, that card waits, move on.
3. Do the work — [maintenance.md](maintenance.md) for existing code,
   [new-project.md](new-project.md) for no repository yet, [git.md](git.md)
   for every commit and PR.
4. Answer in the card: what you did and how you verified it.
5. Set both statuses back to `Waiting` — board **and** issue — then return
   to the queue.

### Progress check

A reading job, never a doing job.

| Ask | Report |
| --- | --- |
| one project | what changed, which cards wait on the requester, the reply they owe |
| all projects | rolled up over your cards, newest replies first, one line on who owes what |
| one card | its story: the task, the last reply, what is open |

Table or short list, plain words: card, state, who acts next. Never end on a
card the requester must answer without naming the exact question they owe —
then offer to draft it as a one-line answer.

### Thin replies

"Yes", "do it", half a phone number — still the instruction; do what it
plainly says. The technical side is yours to deduce from the repository and
code. Genuinely ambiguous between two different works: one question in the
card, that card waits, the loop moves to the next.

## Create: the task

Someone asks for something → ask plain questions → open one issue.

### The repository

1. README names it: your project folder is the repository; its board section
   is the `Project` value.
2. Request touches this repository → the issue goes here, no asking.
3. Request touches another project, no folder open: state the repository you
   believe it is and ask once for a yes. Wrong-repo issues are expensive.
4. No repository anywhere: the new-project draft below, or ask once.
5. Never create a repository to host an issue.

### Ask the requester — in their words

- Change: what is needed?
- Fix: what is broken, what should it do instead?
- Why: what should it do for them?
- Anything unclear: one question at a time.

Never ask about architecture, data, how it is built, or who approves what.
Deduce the technical side from the repository and code, and put it on the
card yourself.

### The card

| Field | Value |
| --- | --- |
| Title | `Change:` / `Fix:` / `New project:` + the requester's words |
| Repository | the one the work touches (drafts: none) |
| Project | the README's value, or `new project` |
| Status | `Waiting` |
| Priority | empty — the requester sets it |
| Assignee | **the person talking to you** — never the repo owner, the site's owner or anyone inferred from the subject |

Assignee = the conversation's user, always: replies land on the card they
hold and are what get done. Repository comes from the README, assignee from
the conversation; neither is inferred from the other. Delivering a client's
request through their operator assigns it to the operator. "The client
asked" is inventing a requester.

### The title

Prefix + the requester's own words, nothing more:

| Work | Prefix | Example |
| --- | --- | --- |
| change | `Change:` | `Change: add a phone field to the contact form` |
| fix | `Fix:` | `Fix: contact form rejects Italian phone numbers` |
| new project | `New project:` | `New project: booking site for the boat rentals` |

- Requester's words beat a cleaner phrasing; the person who asked recognises
  the request on sight.
- Lowercase after the prefix, except names. No trailing full stop.
- No technical words the requester did not use; the technical reading lives
  in the body.
- Short enough to scan.

### The card body

Four sections — plain words on top, technical detail underneath:

```markdown
## The task

Change: add a phone field to the contact form.

In plain words: what the requester asked for, and why it is needed —
in their own words.

Change / Fix: <one line>

A non-technical reader must understand this section. The technical lines
underneath explain it to whoever builds it, not to the requester.

## What is needed

<what is needed, and what your technical reading of the repository implies —
which files, which page, where the value comes from — written by you, from
the code, so the requester is never asked>

## Questions

One numbered list. The requester answers each in a comment; the answers
are the instructions. If nothing is unclear, write "None — waiting to hear
from you."

## Status

_Waiting. Your reply on this card is what gets done; work starts when it
arrives._
```

### No repository — the new-project draft

A new project has no repository, so it gets the one allowed **draft item on
the board**: `Project: new project`, full card body inside, assignee
included — the same person talking to you.

1. Draft sits at `Waiting` carrying the plan.
2. The requester's reply is the instruction, wherever it lands.
3. The reviewer creates the repository — size, name, owner, visibility are
   theirs.
4. Convert the draft into a real issue in that repository, carrying the plan
   and the answers.

Never create the repository yourself, at step 3 or any other. Write the
draft completely enough to become the new repository's first issue with
nothing lost.

### What says what, not how

The task states what must happen. It never picks an API, model, library or
file structure — those are decided when the work is done, against the
repository's own standards; `new-project.md` decides the pattern when there
is no repository.

## Two statuses

Board status and issue status are two fields. Set both, every move:

| Board | Issue |
| --- | --- |
| `Waiting` | `Todo` |
| `Requires followup` | `In progress` |
| `In Progress` | `In progress` |
| `In Review` | `In review` |

- `Done` and `Production` are the requester's statuses. Never set either.
- Never close an issue — no close commands, no state mutations, on any
  repository, even to match a board. Closure follows the requester's `Done`,
  not your delivery.
- Stage names differ: ask what they mean once, before moving anything.
- Reading the issue is not reading the board.

## Never

- Start or report work without running triage first.
- Work a card with no reply on it — no reply, no turn.
- Ask the requester a technical question, or who approves what.
- Guess what an ambiguous reply meant — one question in the card.
- Leave a card unanswered after answering it — set both statuses.
- Set `Priority` — the requester sets it.
- Set or move `Done` or `Production` — the requester's statuses.
- Close an issue, on any repository, for any reason.
- Create a repository to host an issue.
- Hardcode a board link, project name or login in the skill.
- Push to `main`, or merge a pull request — see [git.md](git.md).
