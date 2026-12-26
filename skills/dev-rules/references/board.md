# The board

## Turns

The board has one `Status` field. You change that field and nothing else.

<<<<<<< Updated upstream
| Status              | Whose turn                                       |
| ------------------- | ------------------------------------------------ |
| `Todo`              | yours — the work has not been started            |
| `Requires followup` | yours — the Reviewer has replied                 |
| `In progress`       | yours — you are working on it                    |
| `Waiting`           | the Reviewer's — an answer is owed               |
| `In review`         | the Reviewer's — the finished work is being read |
| `Paused`            | nobody's. It is not being worked on; leave it    |
| `Done`              | finished but not live; issue closure is separate |
| `Production`        | finished and verified live                       |
=======
| Status              | Whose turn                                     |
| ------------------- | ---------------------------------------------- |
| `Todo`              | yours — the work has not been started          |
| `Requires followup` | yours — the Reviewer has replied               |
| `In progress`       | yours — you are working on it                  |
| `Waiting`           | the Reviewer's — an answer or handover is owed |
| `In review`         | Reviewer/Devops only; never set it             |
| `Paused`            | nobody's. It is not being worked on; leave it  |
| `Done`              | Reviewer/Devops only; never set it             |
| `Production`        | Reviewer/Devops only; never set it             |
>>>>>>> Stashed changes

The GitHub issue's own state — open or closed — is not yours to change. It is not
tied to the `Status` field, and setting a status never closes or reopens an issue.
The Reviewer handles that.

## Find your cards and turns

- Your cards are the open items assigned to you, in the `Project` the repository's
  `AGENTS.md` names. Fetch those and nothing else — no project-wide scan.
- Your turn: one of them at `Todo`, `Requires followup` or `In progress`.
- Not your turn: `Waiting`, `In review`, `Paused`, `Done`, `Production`.
- Your turn on a draft: a draft assigned to you at `Requires followup`.
- Never change an assignee. Not to yourself, not to anyone else, not on any
  card, not on any draft.

## Where the board is

**One home: the project's `AGENTS.md`.** It declares the board link and the `Project`
value, or that the project is boardless. Not the README, not `ROLES.md` — a board written
in two files drifts and nobody notices which one is stale.

1. Read `AGENTS.md` before anything else — the board declaration, branches, checks and
   what not to touch. An explicit boardless declaration means no triage, cards or project
   record: use commits and operator reports.
2. No declaration: ask your user once for the board URL and `Project` value, or an
   explicitly boardless choice. Write that answer into `AGENTS.md` before starting work;
   Reviewer/Devops owns the surrounding file standard.
3. No `AGENTS.md` at all: that is a finding, not a licence to improvise. Ask once and
   create the declaration from the answer.
4. Request made outside any project folder: ask which project once. Never guess.
5. One project per session: the folder you are in. Another project is another
   repository — switch only when the user names it, then read that repository's
   `AGENTS.md` first.
6. Never hardcode a board link, project name or login in the skill.

## Check the board

**At the start of every session, before any code work: run triage.** Not only when
the user says "check the board" — also a session that starts with a fix or a change.
Then tell the user what is pending: number, title, status, how old, and whose turn.

```
My cards: #8 Todo (5 days) · #12 Requires followup (2 days)
Waiting on the Reviewer: #3 In review
```

"No cards of mine" is a valid answer — say it in one line. Nobody will tell you a
card is waiting; the board is where it comes from.

Start every board check, follow-up and progress report with the triage query. Do
not work from conversation memory or the notification inbox.

### Triage query — "which of my cards is it my turn on?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on Issue { number title url state assignees(first: 5) { nodes { login } } comments(last: 5) { nodes { author { login } body createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number) | select(.content.state == "OPEN") | select(any(.fieldValues.nodes[]; .field.name == "Project" and .name == "<project>")) | select(any(.content.assignees.nodes[]; .login == "<me>")) | select(any(.fieldValues.nodes[]; .field.name == "Status" and (.name == "Todo" or .name == "Requires followup" or .name == "In progress"))) | {n: .content.number, title: .content.title, url: .content.url, board: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]), updatedAt: .content.updatedAt, lastBy: (.content.comments.nodes | last | .author.login), lastAt: (.content.comments.nodes | last | .createdAt)}]'
```

- Fill `<org>`, `<nr>` from the repository `AGENTS.md` board link; `<project>` from its
  `Project` value; `<me>` from `gh auth status`. Paginate with `endCursor`
  while `hasNextPage`.
- Set `<project>` to the value declared in `AGENTS.md`. Do not query another
  project's cards. Switch only when the user names it.
- Read each returned card as your turn. A Reviewer's reply has set the
  board status to `Requires followup` on it.
- On a board with different stage names, replace the status names in the
  query with that board's.
- **Use the date.** Compare `updatedAt` / `lastAt` with today's date (`gh api` date,
  see _Start here_ step 5) and say how old each card is: `#8 Todo, 5 days old, nothing
on it since`. A card in your turn that is days old is the finding — work it, or say
  on the card why not.

### Lookup query — "what is happening on card N?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on Issue { number title url state stateReason assignees(first: 5) { nodes { login } } comments(last: 5) { nodes { author { login } body createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number == <N>) | {n: .content.number, title: .content.title, url: .content.url, issueState: .content.state, board: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]), project: ([.fieldValues.nodes[] | select(.field.name == "Project") | .name][0]), assignees: [.content.assignees.nodes[].login], comments: [.content.comments.nodes[] | {by: .author.login, at: .createdAt, body: .body}]}]'
```

- Use the query with no filter to fetch the card wherever it sits.
- Fetch drafts with the query below. Read each draft at `Requires followup`
  assigned to you as your turn.
- For a draft, read its body, not comments.

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { type fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on DraftIssue { title body updatedAt assignees(first: 5) { nodes { login } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.type == "DRAFT_ISSUE") | select(any(.content.assignees.nodes[]; .login == "<me>")) | select(any(.fieldValues.nodes[]; .field.name == "Status" and (.name == "Requires followup" or .name == "In progress"))) | select(any(.fieldValues.nodes[]; .field.name == "Project" and (.name == "New Project" or .name == "Miscellaneous"))) | {title: .content.title, project: ([.fieldValues.nodes[] | select(.field.name == "Project") | .name][0]), updatedAt: .content.updatedAt, body: .content.body}]'
```

- Fill `<org>`, `<nr>` from the repository `AGENTS.md` board link and `<me>` from
  `gh auth status`. Paginate with `endCursor` while `hasNextPage`.
- Report the board status. Mention the issue's open/closed state only when
  it differs from the board status.
- If the board claims work and the issue is closed: note it once in the
  card. Do not move the board column. Do not close anything.

### Notifications

- Run the inbox only after triage.
- Read it for: an @mention, an unassigned thread, anything newly `Done`.
- Ignore an unread entry for a card triage already returned. Act on the card.
- Expect no notification from your own comments, moves and reassignments.
- When a repository becomes a working project, watch it once:
  `gh api -X PUT repos/<owner>/<repo>/subscription`
- For a missing login, token or watch, follow [setup.md](setup.md).

### Saved views

- Do not read, mention or recreate the team's saved views.
- If the user cannot find a card: run the lookup query and report what it
  shows.

## Two jobs

|      | Follow up           | Create                                |
| ---- | ------------------- | ------------------------------------- |
| When | a card is your turn | the user asks for something           |
| Do   | the loop below      | the sections under _Create: the task_ |

Do follow-up before create.

## Follow up: the loop

1. Run triage.
2. If it returns no card, stop: nothing is your turn. Report that.
3. If it returns more than one card, list them — number, title, priority, date
   of the reply — and recommend the first: highest `Priority` (`High`, `Medium`,
   `Low`, empty last), then the older reply. If a card has no `Priority`, set it
   first (see _Priority_). Wait for the user to choose.
4. Work the chosen card only:
   1. Read the last comment. Never act from memory of the card.
   2. Do what the reply plainly says. Ambiguous: ask one clarifying question
      in the card, then go to step 5.
   3. Do the work — [maintenance.md](maintenance.md) for existing code,
      [new-project.md](new-project.md) for no repository yet, [git.md](git.md)
      for every commit and PR. Read that repository's README first.
5. Answer in the card: what you did, how you verified it, and any questions still
   open numbered as on the card. No questions: end with the last real thing you said.
6. Set the `Status` that says whose turn it is:
   - still working → `In progress`
   - a question the Reviewer must answer → `Waiting`
   - finished → `Done`

   You never change the issue's own state. The Reviewer does.

7. Go to step 1.

### Progress check

1. Run triage.
2. List each card it returns: number, title, status, whose turn, the reply
   the Reviewer owes.
3. Recommend the first card as in the loop's step 3. Do not start it until
   the user chooses.

### Thin replies

- "Yes", "do it", half a phone number: do what the reply plainly says. Deduce the technical side from the repository and code.
- A reply ambiguous between two different works: ask one question in the card.

## Create: the task

1. Check the repository as below.
2. Ask the plain-words questions below.
3. Create one board item with the fields below.

### The repository

1. `AGENTS.md` names it: your project folder is the repository; its board block
   supplies the `Project` value. The item is placed for that project.
2. Request touches this repository → the item carries its `Project` value, no asking.
3. Request touches another project, no folder open: state the repository you
   believe it is and ask once for a yes.
4. No repository anywhere: the new-project draft below, or ask once.
5. Never create a repository to host a board item. Never create or use an unlinked
   standalone issue as a second tracker; an issue linked as a board item is the card,
   per [git.md](git.md).

### The standards

A repository meets the standards when it has an `AGENTS.md` declaring the board or an
explicitly boardless choice and the branches, a `ROLES.md` naming the roles, `CLAUDE.md`
pointing to `AGENTS.md`, a README that says what the project is and how to run it,
`docs/GUIDELINES.md` for the standard, `.env.example` for values, editable content files,
and the `scripts/` checks. Check once per session, before the first change.

- Not met: open one `Change:` card. The Reviewer writes the standards docs and
  answers on the card with what was written and where; then you correct the
  code to match. See _Work flow_ step 1 of [SKILL.md](../SKILL.md).
- Whether a change needs a card is decided by one list, the one in _Work flow_
  step 2 of [SKILL.md](../SKILL.md). It is not repeated here.

- Ask the Operator, in plain words, and **all the questions in one message** as a
  numbered list — never one drip per message:
  - Change: what is needed?
  - Fix: what is broken, what should it do instead?
  - Why: what should it do for them?
  - Business content: what the business does and offers, its prices, the FAQ and
    the answers, what a chat assistant may say, which forms exist and where each
    one goes. The repo cannot answer these; the Operator can. Ask for every one
    you need in the same message as the rest.
  - Anything unclear.
- Do not ask the Operator about a technology, structure, file, library, data store,
  hosting choice, or who decides one. Read the repository and code, decide
  the technical side yourself, and write your proposal on the card.

### The card

| Field    | Value                                                               |
| -------- | ------------------------------------------------------------------- |
| Title    | `Change:` / `Fix:` / `New project:` + the task in plain words       |
| Project  | the repository `AGENTS.md` value, `New Project`, or `Miscellaneous` |
| Status   | `Waiting`                                                           |
| Priority | optional — `High`, `Medium` or `Low`, yours to set                  |
| Assignee | **you** — always                                                    |

Assign yourself on every card and draft you create. The assignee field stays
on you for the life of the item. Never change it after.

### Priority

`Priority` is yours to set at creation and to change when the order changes. It is
optional: empty means you have not ranked it yet, not a mistake.

`High` — breaks what people use, or blocks other work. `Medium` — moves the project
to its next release. `Low` — nice to have.

When the user asks what is more relevant, answer with an ordered list — number, title,
priority, one line why — and set `Priority` on the cards you ranked so the board says
the same thing as your answer.

### The title

Write the prefix, then the task in plain words:

| Work        | Prefix         | Example                                           |
| ----------- | -------------- | ------------------------------------------------- |
| change      | `Change:`      | `Change: add a phone field to the contact form`   |
| fix         | `Fix:`         | `Fix: contact form rejects Italian phone numbers` |
| new project | `New project:` | `New project: booking site for the boat rentals`  |

- Say what the task is in plain words, not a quote of the user's message.
- Write lowercase after the prefix, except names. Add no trailing full stop.
- Add no technical word the user did not need to make their point; put the technical reading in the body.
- Short enough to scan.

### The card body

Two sections: _The task_ and _What is needed_. _Questions_ is added only when there are any.

- Put plain words in _The task_: what is needed and why — the task itself makes this clear, so do not restate who asked for it.
- Write _What is needed_ yourself, from the repository and code.
- List _Questions_ as a numbered list only when there are questions. No Questions section and no "none" line when there are none. The board `Status` field already says whose turn it is — no status footer in the body.

```markdown
## The task

Change: add a phone field to the contact form.

<what is needed and why, in plain words>

## What is needed

<what is needed, and where in the repository — files, page, where the value
comes from>

## Questions

1. <question>
2. <question>
```

### No repository — draft items

A draft item is a board item with no backing issue. It has no comment thread: the whole
conversation is written in its body. It is a conversation between two people, you and the
Reviewer. Do not loop in other people.

| Project value   | Use for                                                                                  |
| --------------- | ---------------------------------------------------------------------------------------- |
| `New Project`   | work that will get its own repository                                                    |
| `Miscellaneous` | anything else with no project: a note, a question, a request about the developer's setup |

| Board status        | Whose turn or state                                |
| ------------------- | -------------------------------------------------- |
| `Waiting`           | the Reviewer                                       |
| `Requires followup` | you                                                |
| `Paused`            | nobody                                             |
| `Done`              | finished but not live                              |
| `Production`        | finished and verified live; set by Reviewer/Devops |

1. Create a draft item on the board: a title, the Project value from the table, the full card body, assignee you. Status `Waiting`.
2. The assignee stays on you for the life of the draft. Do not change it.
3. Your turn: the draft is assigned to you and at `Requires followup`.
4. When it is your turn, do what the newest text in the body says. Write your reply as newly typed text at the end of the body. List any questions still open — only when there are any.
5. Sign your reply: your login and the date on a line before it, e.g. `ground-creative — 2026-12-14`. The Reviewer may add their own signature; you do not need one to know a turn exists — the status and assignee say that.
6. After replying, set the status to `Waiting`. Always, open questions or not.
7. For `New Project`: the Reviewer creates the repository and converts the draft into an item backed by that repository, carrying the plan and the answers. From then on you work your cards at `Todo` and `Requires followup`.
8. Set `Done` when the work is finished but not live. Only Reviewer/Devops sets
   `Production` after verifying it live; issue closure remains separate.

### What says what, not how

State in the task what must happen. Do not choose an API, model, library or
file structure there; decide those when the work starts, against the
repository's own standards. Follow [new-project.md](new-project.md) when
there is no repository.

## Statuses

- You set `Waiting` when you create a card or hand back a question, `In progress` while
  you work, `In review` when finished work is ready for Reviewer, and `Done` when work
  is finished but not live.
- `Requires followup` is the Reviewer's reply. `Paused` and `Production` belong to
  Reviewer/Devops. Never set either of them.
- You never close or reopen an issue. Its state is the Reviewer's to change.
- `In review` and `Paused` both mean: do not act on it. `In review` is being
  read now; `Paused` was set aside. Neither owes you a reason, and neither is
  yours to change.
- A draft titled `[devops scratchpad] <project>` is devops's working set:
  never edit it, move it, or assign it. It is not yours.
- Never change an assignee, on any card or draft, ever. You assign yourself
  when you create one; after that the field is not yours to touch.
- Status names differ between boards: ask what they mean once, before moving
  anything.

## Check the fields

1. After creating a card or draft, fetch the item with the lookup query,
   then check what you set against this table:

| Field    | A board item                               | A draft                                    |
| -------- | ------------------------------------------ | ------------------------------------------ |
| Project  | the repository `AGENTS.md` value           | `New Project` or `Miscellaneous`           |
| Status   | `Waiting`                                  | `Waiting`                                  |
| Assignee | yourself                                   | yourself                                   |
| Priority | yours: `High` / `Medium` / `Low`, or empty | yours: `High` / `Medium` / `Low`, or empty |

2. After every status move, fetch the item and check that the fields still
   hold: status per _Turns_ or per _No repository_, assignee unchanged, the
   rest as this table says.
3. Correct every field you set that is wrong. Raise the ones you cannot
   correct as a question on the card or draft.

## Never

- On a board-backed project, start or report work without running triage first.
- Work more than one card at a time, or move to a second card without the
  user choosing it.
- Work a card from a project the user did not name.
- Work a card when the newest comment is your own, unless triage and its status say it
  is your turn. A newer devops review or deployment comment is not a new instruction.
- Change an assignee, ever — not by adding yourself to an existing card, not
  by reassigning someone to someone.
- Work a draft that is not assigned to you, or is not at `Requires followup`.
- Write in a draft body, or a card comment, without a heading or signature
  that names your login.
- Ask about a technology, structure, file, library, data
  store, hosting choice, or who decides one.
- Guess what an ambiguous reply meant — one question in the card.
- End an answer with a filler line: `Questions: none.`, `Nothing from my side`,
  `Nothing to report` — say nothing when there is nothing to say.
- Set or move `Requires followup`, `Paused` or `Production`.
- Close or reopen an issue, on any repository, for any reason. Its state is
  the Reviewer's to change.
- Create a repository to host a board item, or create/use an unlinked standalone issue
  as a second tracker. Board-backed issues are cards — see [git.md](git.md).
- Hardcode a board link, project name or login in the skill.
- Push to `main`, or merge a pull request — see [git.md](git.md).
