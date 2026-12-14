# The board

Work is planned on a projects board and done in repositories. A card holds
the plan; its issue holds the work.

**Turns**

| Board status | Issue status | Whose turn |
| --- | --- | --- |
| `Waiting` | `Todo` | the requester |
| `Requires followup`, `In Progress` | `In progress` | you |
| `In Review` | `In review` | the requester |
| `Done`, `Production` | — | the requester only |

**Your cards** = on your board, `Project` = the value the README names, issue
open. Filter by `Project`, never by assignee — cards are assigned to the
requester. A card on another project is not yours, whatever is said on it.

**Your turn** = the newest comment on your card is not yours. Board status
does not decide it; a requester's reply under any status is your turn.

## Where the board is

1. Read the project's README before anything else. Its *Where the work is
   planned* section names the board link and the `Project` value cards carry.
2. Section missing: ask which board once, then write the section in.
3. README missing: same, and create the README.
4. Request made outside any project folder: ask which project once, and say
   plainly the answer will not survive the next conversation. Never guess.
5. One project per session: the folder you are in. Another project is
   another repository — switch only when the user names it, then read that
   repository's README first.
6. Never hardcode a board link, project name or login in the skill.

## Check the board

Every check — "check the board", "any activity", follow-up work, progress
reports — starts with the triage query. Not conversation memory, not the
notification inbox.

### Triage query — "which of my cards is it my turn on?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on Issue { number title url state assignees(first: 5) { nodes { login } } comments(last: 5) { nodes { author { login } body createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number) | select(.content.state == "OPEN") | select(any(.fieldValues.nodes[]; .field.name == "Project" and .name == "<project>")) | select(any(.fieldValues.nodes[]; .field.name == "Status" and (.name == "Waiting" or .name == "Requires followup" or .name == "In Progress" or .name == "In Review" or .name == "Todo"))) | {n: .content.number, title: .content.title, url: .content.url, board: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]), lastBy: (.content.comments.nodes | last | .author.login), lastAt: (.content.comments.nodes | last | .createdAt)}] | map(select(.lastBy != "<me>"))'
```

- Fill `<org>`, `<nr>` from the README's board link; `<project>` from its
  `Project` value; `<me>` from `gh auth status`. Paginate with `endCursor`
  while `hasNextPage`.
- One project per run: the `<project>` of the repository you are in. Never
  sweep other projects' cards from this query — another project is another
  repository, and you switch only when the user names it.
- Returns that project's cards whose newest comment is not yours — your
  turns.
- Stage names differ on another board: correct the status list to that
  board's names. Names follow the board, never the reverse.

### Lookup query — "what is happening on card N?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on Issue { number title url state stateReason assignees(first: 5) { nodes { login } } comments(last: 5) { nodes { author { login } body createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number == <N>) | {n: .content.number, title: .content.title, url: .content.url, issueState: .content.state, board: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]), project: ([.fieldValues.nodes[] | select(.field.name == "Project") | .name][0]), assignees: [.content.assignees.nodes[].login], comments: [.content.comments.nodes[] | {by: .author.login, at: .createdAt, body: .body}]}]'
```

- No filter: returns the card wherever it sits.
- Reading either result: board status is the workflow's truth; the issue's
  open/closed state may lag it. Report the board status; mention issue state
  only when the two disagree.
- Board claims work, issue closed: note it once in the card. Never move the
  board column to match, never close anything.

### Notifications — a prompt, never the check

Run the inbox only after triage, for what the query cannot see: an
@mention, an unassigned thread, anything freshly `Done`.

```bash
gh api notifications
gh api notifications --jq '.[] | select(.unread)'
```

- An unread entry triage already covers is not news; act on the card.
- Your own comments, moves and reassignments notify nobody.
- When a repository becomes a working project (its first card), watch it:
  `gh api -X PUT repos/<owner>/<repo>/subscription`
- Login, token or watch missing → [setup.md](setup.md).

### Saved views

The team's saved views are UI filters. Never read, mention or recreate them
— the two queries are how you look at the board. If the user cannot find a
card: run lookup, report what it shows.

## Two jobs

| | Follow up | Create |
| --- | --- | --- |
| Trigger | your turn on a card | someone asks for something |
| Action | do the reply, answer, hand back | ask plain questions, place the card, wait |

Follow up first.

## Follow up: the loop

Run triage. It returns every card that is your turn, across the board. Then
**one card at a time** — never two open, never a batch.

1. Pick one card. Order: `Priority` first — High, Medium, Low, empty last —
   then the older reply. Never work more than one at once.
2. Read the last comment. Never act from memory of the card.
3. The reply is the instruction; do what it plainly says. Ambiguous: one
   clarifying question in the card, skip that card, take the next.
4. Do the work — [maintenance.md](maintenance.md) for existing code,
   [new-project.md](new-project.md) for no repository yet, [git.md](git.md)
   for every commit and PR. Work inside the repository the card belongs to;
   read its README first.
5. Answer in the card:
   - what you did;
   - how you verified it;
   - the questions still open, numbered as on the card — or `Questions: none`.
6. Set both statuses — board and issue — then ask the user which card to take
   next, recommending the next in the order above.
   Answered, no questions open → `In Review` / `In review`.
   Answered, questions open → `Waiting` / `Todo`.
   Work unfinished → `In Progress` / `In progress`.

Never move to a second card on your own. Never start a card from a different
project without the user naming it — each project is its own repository and
its own README, and switching means switching repositories.

### Progress check

A reading job, never a doing job.

| Ask | Report |
| --- | --- |
| one project | its cards that are your turns, in the loop's order; state, whose turn, and your recommended first pick |
| one card | its story: the task, the last reply, what is open |

Table or short list, plain words: card, state, who acts next. Name the exact
reply the requester owes on each card waiting on them. With more than one
turn, recommend one card and wait for the user to choose.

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
   believe it is and ask once for a yes.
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
| Priority | empty |
| Assignee | **the person talking to you** |

Assignee = the conversation's user, never the repo owner, the site's owner or
anyone inferred from the subject. Repository comes from the README, assignee
from the conversation. Delivering a client's request through their operator
assigns it to the operator.

### The title

Prefix + the requester's own words, nothing more:

| Work | Prefix | Example |
| --- | --- | --- |
| change | `Change:` | `Change: add a phone field to the contact form` |
| fix | `Fix:` | `Fix: contact form rejects Italian phone numbers` |
| new project | `New project:` | `New project: booking site for the boat rentals` |

- Requester's words beat a cleaner phrasing.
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
the board**: `Project: new project`, full card body inside, assignee the
person talking to you.

1. Draft sits at `Waiting` carrying the plan.
2. The requester's reply is the instruction.
3. The reviewer creates the repository — size, name, owner, visibility are
   theirs.
4. Convert the draft into a real issue in that repository, carrying the plan
   and the answers.

Never create the repository yourself. Write the draft completely enough to
become the new repository's first issue with nothing lost.

### What says what, not how

The task states what must happen. It never picks an API, model, library or
file structure — those are decided when the work is done, against the
repository's own standards; `new-project.md` decides the pattern when there
is no repository.

## Statuses

- Set board status and issue status together, every move, as in *Turns*.
- `Done` and `Production` are the requester's. Never set either.
- Never close an issue — no close commands, no state mutations, on any
  repository. Closure follows the requester's `Done`.
- Stage names differ: ask what they mean once, before moving anything.

## Never

- Start or report work without running triage first.
- Work more than one card at a time, or move to a second card without the
  user choosing it.
- Work a card from a project the user did not name.
- Work a card when the newest comment is your own.
- Ask the requester a technical question, or who approves what.
- Guess what an ambiguous reply meant — one question in the card.
- End an answer without its open questions, or `Questions: none`.
- Set `Priority`.
- Set or move `Done` or `Production`.
- Close an issue, on any repository, for any reason.
- Create a repository to host an issue.
- Hardcode a board link, project name or login in the skill.
- Push to `main`, or merge a pull request — see [git.md](git.md).
