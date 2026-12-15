# The board

## Turns

| Board status | Issue status | Whose turn |
| --- | --- | --- |
| `Waiting` | `Todo` | the requester — an answer is owed |
| `Requires followup` | `In progress` | you — the requester replied |
| `In Progress` | `In progress` | you — you are working |
| `Reviewing` | `In review` | the requester — reading the finished work |
| `Paused` | open or closed | nobody. It is not being worked on; leave it |
| `Done` | closed | the work is finished |
| `Production` | closed | it is live |

You set `Waiting`, `In Progress` and `Done`. Nobody else sets those.
`Requires followup`, `Reviewing`, `Paused` and `Production` are never yours.

## Find your cards and turns

- Your cards are the open issues assigned to you, in the `Project` the README
  names. Fetch those and nothing else — no project-wide scan.
- Your turn: one of them at `Requires followup` or `In Progress`.
- Not your turn: `Waiting`, `Reviewing`, `Paused`, `Done`, `Production`.
- Your turn on a draft: a draft assigned to you at `Requires followup`.
- Never change an assignee. Not to yourself, not to anyone else, not on any
  card, not on any draft.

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

Start every board check, follow-up and progress report with the triage
query. Do not work from conversation memory or the notification inbox.

### Triage query — "which of my cards is it my turn on?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on Issue { number title url state assignees(first: 5) { nodes { login } } comments(last: 5) { nodes { author { login } body createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number) | select(.content.state == "OPEN") | select(any(.fieldValues.nodes[]; .field.name == "Project" and .name == "<project>")) | select(any(.content.assignees.nodes[]; .login == "<me>")) | select(any(.fieldValues.nodes[]; .field.name == "Status" and (.name == "Requires followup" or .name == "In Progress"))) | {n: .content.number, title: .content.title, url: .content.url, board: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]), lastBy: (.content.comments.nodes | last | .author.login), lastAt: (.content.comments.nodes | last | .createdAt)}]'
```

- Fill `<org>`, `<nr>` from the README's board link; `<project>` from its
  `Project` value; `<me>` from `gh auth status`. Paginate with `endCursor`
  while `hasNextPage`.
- Set `<project>` to the repository you are in. Do not query another
  project's cards. Switch only when the user names it.
- Read each returned card as your turn. A requester's reply has set the
  board status to `Requires followup` on it.
- On a board with different stage names, replace the status names in the
  query with that board's.

### Lookup query — "what is happening on card N?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on Issue { number title url state stateReason assignees(first: 5) { nodes { login } } comments(last: 5) { nodes { author { login } body createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number == <N>) | {n: .content.number, title: .content.title, url: .content.url, issueState: .content.state, board: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]), project: ([.fieldValues.nodes[] | select(.field.name == "Project") | .name][0]), assignees: [.content.assignees.nodes[].login], comments: [.content.comments.nodes[] | {by: .author.login, at: .createdAt, body: .body}]}]'
```

- Use the query with no filter to fetch the card wherever it sits.
- Fetch drafts with the query below. Read each draft at `Requires followup`
  assigned to you as your turn.
- For a draft, read its body, not comments.

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { type fieldValues(first: 20) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } } } } content { ... on DraftIssue { title body updatedAt assignees(first: 5) { nodes { login } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.type == "DRAFT_ISSUE") | select(any(.content.assignees.nodes[]; .login == "<me>")) | select(any(.fieldValues.nodes[]; .field.name == "Status" and (.name == "Requires followup" or .name == "In Progress"))) | select(any(.fieldValues.nodes[]; .field.name == "Project" and (.name == "New Project" or .name == "Miscellaneous"))) | {title: .content.title, project: ([.fieldValues.nodes[] | select(.field.name == "Project") | .name][0]), updatedAt: .content.updatedAt, body: .content.body}]'
```

- Fill `<org>`, `<nr>` from the README's board link and `<me>` from
  `gh auth status`. Paginate with `endCursor` while `hasNextPage`.
- Report the board status. Mention the issue's open/closed state only when
  it differs from the board status.
- If the board claims work and the issue is closed: note it once in the
  card. Do not move the board column. Do not close anything.

### Notifications

- Run the inbox only after triage.
- Read it for: an @mention, an unassigned thread, anything newly `Done`.
- Ignore an unread entry for a card triage already returned. Act on the
  card.
- Expect no notification from your own comments, moves and reassignments.
- When a repository becomes a working project, watch it once:
  `gh api -X PUT repos/<owner>/<repo>/subscription`
- For a missing login, token or watch, follow [setup.md](setup.md).

### Saved views

- Do not read, mention or recreate the team's saved views.
- If the user cannot find a card: run the lookup query and report what it
  shows.

## Two jobs

| | Follow up | Create |
| --- | --- | --- |
| When | a card is your turn | the user asks for something |
| Do | the loop below | the sections under *Create: the task* |

Do follow-up before create.

## Follow up: the loop

1. Run triage.
2. If it returns no card, stop: nothing is your turn. Report that.
3. If it returns more than one card, list them — number, title, priority, date
   of the reply — recommend the first by `Priority` (High, Medium, Low, empty
   last), then the older reply, and wait for the user to choose.
4. Work the chosen card only:
   1. Read the last comment. Never act from memory of the card.
   2. Do what the reply plainly says. Ambiguous: ask one clarifying question
      in the card, then go to step 5.
   3. Do the work — [maintenance.md](maintenance.md) for existing code,
      [new-project.md](new-project.md) for no repository yet, [git.md](git.md)
      for every commit and PR. Read that repository's README first.
5. Answer in the card: what you did, how you verified it, and the questions
   still open numbered as on the card — or `Questions: none`.
6. Set the status that says whose turn it is:
   - still working → `In Progress` / `In progress`
   - a question the requester must answer → `Waiting` / `Todo`
   - finished → `Done`, and close the issue

   Those three are yours. Nothing else is.
7. Go to step 1.

### Progress check

1. Run triage.
2. List each card it returns: number, title, state, whose turn, the reply the
   requester owes.
3. Recommend the first card as in the loop's step 3. Do not start it until
   the user chooses.

### Thin replies

- "Yes", "do it", half a phone number: do what the reply plainly says. Deduce
  the technical side from the repository and code.
- A reply ambiguous between two different works: ask one question in the
  card.

## Create: the task

1. Check the repository as below.
2. Ask the requester the questions below.
3. Create one issue with the fields below.

### The repository

1. README names it: your project folder is the repository; its board section
   is the `Project` value. The issue is created in that repository.
2. Request touches this repository → the issue goes here, no asking.
3. Request touches another project, no folder open: state the repository you
   believe it is and ask once for a yes.
4. No repository anywhere: the new-project draft below, or ask once.
5. Never create a repository to host an issue.

### The standards

A repository meets the standards when it has a README that says where each
kind of change lives, `docs/` for the obvious things, `.env.example` for
values, editable content files, and the `scripts/` checks. Check once per
session, before the first change.

- Not met: open one `Change:` card: this repository does not meet the
  standards. The reviewer reads the repository, writes the standards docs
  (`docs/`, the README's where-changes-live section) and answers on the card
  with what was written and where. The developer corrects the code to match
  them, and maintains the install, run and test docs.
- Met: a change the README or `docs/` describe is a commit, no card. Say why
  in the commit message.
- Card first, always: shared business data (prices, company details, legal
  text), a new language, anything AI-built.

- Ask the requester, one question at a time, in the words they used:
  - Change: what is needed?
  - Fix: what is broken, what should it do instead?
  - Why: what should it do for them?
  - Anything unclear.
- Do not ask about a technology, structure, file, library, data store,
  hosting choice, or who decides one. Read the repository and code, decide
  the technical side yourself, and write it on the card.

### The card

| Field | Value |
| --- | --- |
| Title | `Change:` / `Fix:` / `New project:` + the requester's words |
| Repository | the one the work touches; none for a draft |
| Project | the README's value, `New Project`, or `Miscellaneous` |
| Status | `Waiting` |
| Priority | empty |
| Assignee | **you, the developer** — always |

Assign yourself on every card and draft you create. The requester never
holds the assignee field: it stays on the developer for the life of the
item.

### The title

Write the prefix, then the requester's own words:

| Work | Prefix | Example |
| --- | --- | --- |
| change | `Change:` | `Change: add a phone field to the contact form` |
| fix | `Fix:` | `Fix: contact form rejects Italian phone numbers` |
| new project | `New project:` | `New project: booking site for the boat rentals` |

- Use the requester's words, not a cleaner phrasing.
- Write lowercase after the prefix, except names. Add no trailing full stop.
- Add no technical word the requester did not use; put the technical reading
  in the body.
- Short enough to scan.

### The card body

- Fill the card body with four sections: *The task*, *What is needed*,
  *Questions*, *Status*, as below.
- Put plain words in *The task*: what the requester asked for and why, in
  their words, then one line `Change:` or `Fix:`.
- Write *What is needed* yourself, from the repository and code.
- List *Questions* as a numbered list, or write "None — waiting to hear from
  you."

```markdown
## The task

Change: add a phone field to the contact form.

In plain words: <what the requester asked for, and why — their words>

Change / Fix: <one line>

## What is needed

<what is needed, and where in the repository — files, page, where the value
comes from>

## Questions

1. <question>
2. <question>

or: None — waiting to hear from you.

## Status

_Waiting. Your reply on this card is what gets done; work starts when it
arrives._
```

### No repository — draft items

A draft item is a card with no issue. It has no comment thread: the whole
conversation is written in its body. It is a conversation between two
people, you and the requester. Do not loop in other people.

| Project value | Use for |
| --- | --- |
| `New Project` | work that will get its own repository |
| `Miscellaneous` | anything else with no project: a note, a question, a request about the developer's setup |

| Board status | Whose turn |
| --- | --- |
| `Waiting` | the requester |
| `Requires followup` | you |
| `Paused` | nobody |
| `Done` | the requester |

1. Create a draft item on the board: a title, the Project value from the table, the full card body, assignee the person talking to you. Status `Waiting`.
2. The assignee stays on the developer for the life of the draft. Do not change it.
3. Your turn: the draft is assigned to you and at `Requires followup`.
4. When it is your turn, do what the newest text in the body says. Write your reply as newly typed text at the end of the body. List the questions still open in it.
5. Sign your reply: your login and the date on a line before it, e.g. `ground-creative — 2026-12-14`. The requester may add their own signature; you do not need one to know a turn exists — the status and assignee say that.
6. After replying, set the status to `Waiting`. Always, open questions or not.
7. For `New Project`: wait for the reviewer to create the repository, then convert the draft into an issue in that repository, carrying the plan and the answers.
8. Set `Done` only when the requester says so. A draft has no issue to close.

### What says what, not how

State in the task what must happen. Do not choose an API, model, library or
file structure there; decide those when the work is done, against the
repository's own standards. Follow [new-project.md](new-project.md) when
there is no repository.

## Statuses

- You set three statuses, and only these: `Waiting` when you create a card or
  hand back a question, `In Progress` while you work, `Done` when you finish.
- On an issue, move the board status and the issue status together. `Done`
  closes the issue.
- `Requires followup` is the requester's reply. `Reviewing`, `Paused` and
  `Production` belong to the requester. Never set any of them.
- `Reviewing` and `Paused` both mean: do not act on it. `Reviewing` is being
  read now; `Paused` was set aside. Neither owes you a reason, and neither is
  yours to change.
- Never change an assignee, on any card or draft, ever. You assign yourself
  when you create one; after that the field is not yours to touch.
- Status names differ between boards: ask what they mean once, before moving
  anything.

## Check the fields

1. After creating a card or draft, fetch the item with the lookup query,
   then check what you set against this table:

| Field | An issue | A draft |
| --- | --- | --- |
| Repository | the one the work touches, per *The repository* | does not apply |
| Project | the README's value | `New Project` or `Miscellaneous` |
| Status | `Waiting`, on board and issue | `Waiting`, on the board |
| Assignee | yourself | yourself |
| Priority | not set by you | not set by you |

2. After every status move, fetch the item and check that the fields still
   hold: status per *Turns* or per *No repository*, assignee unchanged, the
   rest as this table says.
3. Correct every field you set that is wrong. Raise the ones you cannot
   correct as a question on the card or draft.

## Never

- Start or report work without running triage first.
- Work more than one card at a time, or move to a second card without the
  user choosing it.
- Work a card from a project the user did not name.
- Work a card when the newest comment is your own.
- Change an assignee, ever — not by adding yourself to an existing card, not
  by reassigning someone to someone.
- Work a card when the newest comment is your own.
- Work a draft that is not assigned to you, or is not at `Requires followup`.
- Write in a draft body, or a card comment, without a heading or signature
  that names your login.
- Ask the requester about a technology, structure, file, library, data
  store, hosting choice, or who decides one.
- Guess what an ambiguous reply meant — one question in the card.
- End an answer without its open questions, or `Questions: none`.
- Set `Priority`.
- Set or move `Requires followup`, `Reviewing`, `Paused` or `Production`.
- Close an issue for any reason other than setting it `Done`.
- Create a repository to host an issue.
- Hardcode a board link, project name or login in the skill.
- Push to `main`, or merge a pull request — see [git.md](git.md).
