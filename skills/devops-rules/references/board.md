# Running the board

Use when triaging, reviewing, closing, or reporting on work.

A card is a real issue once it exists in a repository; a draft card lives only on the
board. One `Status` field drives everything.

## Statuses

A status says **what state the work is in**. It is not a mood and not a placeholder.

| Status | The work is | Set by |
| --- | --- | --- |
| `Todo` | not started | developer |
| `In progress` | somebody is working on it **right now** | developer |
| `Requires followup` | you replied, they act | you |
| `Waiting` | you owe an answer | you |
| `In review` | finished work is being read | you |
| `Production` | **live on the machine** | you |
| `Done` | finished, released, closed | you |
| `Paused` | set aside; do not act, do not move | the operator |

### Picking the status — in this order

1. **Is it live on a machine?** → `Production`. A timer that runs, a deploy that
   served, a config that took effect. This is the answer for finished host work.
2. **Is it finished but not live?** → `Done`.
3. **Is somebody working on it at this moment?** → `In progress`. If work stopped,
   it is not `In progress` — it is `Paused`, or `Todo`.
4. **Is it waiting on a person?** → `Waiting` (you) or `Requires followup` (them).

`In progress` is the most-abused value on any board. It does not mean "this exists",
"this is mine", "I touched it today", or "this will take a while". It means the work
is happening now. A record of something already done is never `In progress`.

### A record of finished work

A draft describing what was done carries the **state the work reached**, not the
state it passed through:

- the timer runs, the deploy is live, the config took effect → **`Production`**
- finished and put away, nothing live → **`Done`**
- decided and deliberately not built → **`Paused`**, with the reason in the body

The issue's own open/closed state is separate from the field. Closing is your act.
Setting a status never closes an issue.

## Read the project, every time

Never work from memory or from an inbox. The query below returns every open item in
the project with its status, assignee and last comment, which is everything a
triage needs.

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") {
  projectV2(number: <nr>) { items(first: 50, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes {
      fieldValues(first: 20) { nodes {
        ... on ProjectV2ItemFieldSingleSelectValue { name field {
          ... on ProjectV2SingleSelectField { name } } } } }
      content { ... on Issue {
        number title url state
        assignees(first: 5) { nodes { login } }
        comments(last: 3) { nodes { author { login } createdAt } } } }
    } } } } }' -F 'cursor=' \
  --jq '.data.organization.projectV2.items.nodes[] | select(.content.number) |
    {n: .content.number, title: .content.title, state: .content.state,
     status: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]),
     who: ([.content.assignees.nodes[].login] | join(",")),
     lastBy: (.content.comments.nodes | last | .author.login)}'
```

Paginate while `hasNextPage`.

## What is going on: the two views

Assignee says **whose work it is**. Status says **whose turn it is**. They are different
questions and both get asked.

| View | Query it with | Means |
| --- | --- | --- |
| **Ours** — work I hold | assignee = my account (`gh auth status` names it) | I owe the next move, or I am the record's owner |
| **Theirs** — work the developer holds | assignee = the developer's account | he owes the next move |
| **Whose turn** — across both | `Status` | `Waiting` / `In review` are mine. `Todo` / `In progress` / `Requires followup` are the developer's. `Paused` is nobody's. `Production` / `Done` are finished. |

So the two questions have two answers and both belong in a report:

- **What am I owed?** items assigned to me at `Waiting` or `In review`.
- **What is the developer owed?** items assigned to him at `Todo`, `In progress` or
  `Requires followup`.
- **What is stale?** anything whose status and assignee disagree — an item assigned to me
  at `In progress`, or assigned to the developer at `In review`. That is a wrong field,
  not a state. The exception is the `[devops record]` draft: its status is the project's
  state and its assignee is always devops.

The query gives one list. The filter is a `group_by` on the assignee — `$me` is the account
`gh auth status` names:

```bash
  --jq '
    [ .data.organization.projectV2.items.nodes[]
      | {n: (.content.number // "-"), title: .content.title,
         status: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]),
         who: ([.content.assignees.nodes[].login] | join(",")),
         updated: .content.updatedAt} ]
    | group_by(if .who | test($me) then "ours" else "theirs" end)
    | map({view: (.[0].who | if test($me) then "ours" else "theirs" end), items: .})'
```

- **ours** — assigned to my account: the work I hold.
- **theirs** — assigned to anyone else: the work the developer holds.
- **`who` empty** — nobody's. That is a finding on its own, not a view.

Then within each side the status decides the turn, from the table above. If the jq is more
trouble than it is worth in a given shell, print `who` and `status` per row and read them —
what matters is that both questions are answered, not that the filter is clever.

**A draft is not in anyone's turn.** It is the record, not work: a draft assigned to me
at `Paused` is waiting on a decision, an `In review` draft is finished work being read.
Only a card has a turn.

The report shape is in *Report to the operator* below — the two views decide what goes in
its rows.

## Drafts

A draft is a card without a repository: a real piece of work, or a real question,
that has no repository to live in. It costs no issue and converts into a card once
a repository exists.

- One per subject. Edited in place as it grows.
- A draft has no comments — the body is the whole record.
- `Project: Miscellaneous` for anything with no project of its own.
- **A draft is for work with no project.** What was done to a machine, what was
  decided, what was rejected, how it was verified. One per subject, dated body,
  newest entry first — the format is in the skill under *Work lives on the board*.
- **A draft is not for facts that would be true anyway.** Paths, ports, the docroot
  layout, how to reload a service — those live on the machine, in the file the skill
  names. A draft full of them is a second, staler copy of the host document.
- **A draft of finished work still carries a status** — the state it reached:
  `Production` if it is live, `Done` if it is finished and put away, `Paused` if it
  was decided and not built. What it never carries is `In progress`.
- **One draft per project is the project record** — title `[devops record] <project>`,
  assigned to you always; its status is the state of the record and moves with it at
  the end of each task — `Done` when the look is finished and nothing is owed,
  `Requires followup` when a question you asked is owed, `In progress` while it is
  being updated. Body is the checklist and the answers. Read it before judging a card;
  it is what says what the project is about and where it is at.
  [project-record.md](project-record.md)

## Finding the board

**One home: the repository's `AGENTS.md`.** It declares the board and the `Project`
value in one block. Nowhere else — not the README, not `ROLES.md`. A board written in
two files drifts, and nobody notices until one of them is wrong.

1. **`AGENTS.md`** — read the board block. If it is there, use it.
2. **No `AGENTS.md`, or no board in it** — ask the operator once: "which board and
   project do these cards live in?" Then write it into `AGENTS.md` so the question does
   not return, and say on the card that you did.

Never guess a board from a repository name, an organisation, or a previous
repository's board. Two projects on one board are normal; the `Project` value is what
keeps them apart.

One project per session: the repository you were pointed at. Do not scan another
project's cards, and do not work a card from a repository nobody named.

## Putting a project on the board, or taking it off

The board lives in the repository's `AGENTS.md`, so moving a project is a file change
and a card sweep — done in one session, never half of it.

**Onto the board.**

1. Create or find the board and the `Project` option. One board can hold many projects;
   the `Project` value is what keeps them apart.
2. Edit `AGENTS.md`: the board URL and the `Project` value, replacing "no board here".
3. Existing open work becomes cards — one per piece, assigned, at its real status. Say
   which ones you created and where each came from.
4. Say in the commit and to the operator that tracking moved, so nobody keeps a list
   somewhere else.
5. Confirm the developer's session can reach the board before work resumes
   ([setup.md](setup.md)).

**Off the board.**

1. Close or hand over the open cards first. A card nobody will look at again is worse
   than no card.
2. Edit `AGENTS.md`: replace the board block with "no board here" and say how work is
   recorded instead.
3. Say what happened to each card — closed, kept, or moved.

Both directions are a decision the operator makes. Ask, show the edit, then do it.

## Repository issues are a finding, not a task

When the board is declared, the repository's own issue tracker must be empty of work.
An issue used to track something is a second tracker, and the two disagree the moment
someone edits one.

Check it as maintenance, not once:

```bash
gh issue list --repo <owner>/<repo> --state open --json number,title,author,createdAt
```

- **Every open issue is a finding.** Name it: number, title, who opened it. Do not close
  it yourself and do not convert it silently.
- **The fix is a card** that says the issue exists and what to do with it — move the
  content to the board, then close the issue. The card is how it gets done.
- **Check in every review and every routine check.** A tracker that fills up does so
  one issue at a time, and each one looked reasonable when it was opened.

## Checking activity — the whole picture

"The activity check" is not one query. A board where every status is correct can still be
a project that has gone quiet, or one where the developer is working in the wrong place.
Check four things, then advise.

**1. The board, with dates.** The query must return when each item last moved:

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") {
  projectV2(number: <nr>) { items(first: 50, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes {
      fieldValues(first: 20) { nodes {
        ... on ProjectV2ItemFieldSingleSelectValue { name field {
          ... on ProjectV2SingleSelectField { name } } } } }
      content { ... on Issue {
        number title url state updatedAt
        assignees(first: 5) { nodes { login } }
        comments(last: 1) { nodes { author { login } createdAt } } }
        ... on DraftIssue { title updatedAt assignees(first: 5) { nodes { login } } } }
    } } } } }' -F 'cursor=' \
  --jq '.data.organization.projectV2.items.nodes[] |
    {n: (.content.number // "-"), title: .content.title,
     status: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]),
     who: ([.content.assignees.nodes[].login] | join(",")),
     updated: .content.updatedAt,
     lastBy: (.content.comments.nodes | last | .author.login),
     lastAt: (.content.comments.nodes | last | .createdAt)}'
```

**2. Age.** Compare `updated` and `lastAt` with **today's date — and get it, do not assume
it.** The dates on every item came from GitHub's clock, so `now` has to come from the same
place or the subtraction is nonsense.

```bash
curl -sI https://api.github.com | grep -i '^date:'     # the API's own clock, no auth needed
date -u                                                  # local clock — same minute, usually
```

Use the GitHub header. It is the clock that stamped the items, it needs no authentication,
and it is not thrown off by a machine whose time is wrong. If the two disagree by more than
a few seconds, the local clock is wrong and every age you compute from it is wrong too.

An item untouched for a week has an answer, and the answer is often "nobody is on this"
rather than "it is fine".

| Looks like | Usually means |
| --- | --- |
| in the developer's turn, untouched for days | he has not started, or is stuck and has not said |
| in my turn, untouched for days | I owe something and have not delivered |
| `Paused` for weeks | a decision has not been made. Ask, or say it is parked |
| `Production` / `Done` and untouched | normal |

**A stale item is a finding with an action**, not a row in a table:

- **In my turn, untouched**: do it now, or say to the operator what blocks it.
- **In the developer's turn, untouched past a day**: tell the operator, then post once
  on the card asking for status — the state, the age, the ask; no ultimatum.
- **`Paused` for days**: ask the operator whether it is still parked.
- **A wrong field**: a status that contradicts its assignee, a card in
  `Miscellaneous` whose repository exists, a project with no `Project` option. Say
  what is wrong, propose the fix, and with the operator's yes make it.

**3. The repository.** The board is what is planned; the repository is what happened. When
they disagree, the repository is right:

```bash
gh issue list --repo <owner>/<repo> --state open --json number,title,createdAt
gh pr list    --repo <owner>/<repo> --state open --json number,title,updatedAt
gh api repos/<owner>/<repo>/commits?per_page=1 --jq '.[0].commit.committer.date'
```

Also check the agent files, because they are the other half of the standard:

```bash
for f in AGENTS.md ROLES.md CLAUDE.md; do
  printf '%-12s ' "$f"; gh api repos/<owner>/<repo>/contents/$f --jq '.size' 2>/dev/null || echo MISSING
done
```

- **An open issue that is not a card** is the finding from *Repository issues* — a second
  tracker, and the work is happening in the wrong place.
- **An open pull request with no card** says the same about a change.
- **Commits newer than the last card activity** mean work is happening that the board does
  not know about.
- **`AGENTS.md` or `ROLES.md` missing**, or `CLAUDE.md` that is not `@AGENTS.md`, is the
  repository off the standard — pass 0 of the audit, and the same conclusion: fix it first.
- **No commit and no card movement for a week** is a stalled project. Say that rather than
  reading out statuses.
- **A card per finding** — many small cards that ship in one change make the board
  unreadable. Name them and ask him to group them: *A card per finding* below.

**4. Then advise.** The report is not the table — it is the table and what to do about it:
the two views, anything stale with its age, anything wrong (an issue in a repo that has a
board, a status contradicting its assignee, a pull request nothing tracks, an agent file
missing), one recommendation, and one question if you need an answer.

**When the answer is "nothing is happening", say it.** A board where everything is
correct, quiet and old is a finding, not a clean bill.

## Report to the operator

**What the report says: what we are handling now, and why — in the operator's terms.**
Not your bookkeeping. Which drafts you moved, what status you set on a record, how a
card is shaped: your own working state, the operator sees the board for that.

The report answers three questions and nothing else:

- **What are we handling now** — the projects with work in flight, one line each: what
  is being done and whose turn it is. Cards in the developer's turn: what he was asked.
- **What is paused, and why** — each one, one line: the reason (it is an app, no
  procedure yet; no repo; a decision waiting).
- **What needs the operator's decision** — or "nothing".

A report with no paused items and no decision says neither. A status table of your
drafts is not a report.

```
Handling: Sign2log Website — guidelines on dev, developer card #8 out; answers to the
business questions asked on it. BIS Website — chatbot card #7 with the developer.
Paused: SafeSchool and Sign2log Portal — apps, no standard yet. Arkilius — no repo.
Needs you: nothing.
```

When the operator asks how the board stands — triage — the table comes first and the
recommendation follows:

| # | Card | Status | Whose turn |
|---|---|---|---|
| 7 | Change: chatbot answers questions outside office hours | `Requires followup` | developer |

then which card you propose to act on, and the one question you need answered if any.

## Reviewing a card

1. Read the card's body for the task and the comments for the developer's report.
2. Open the pull request. The diff is the claim; the card is the summary.
3. Run the repository's checks on the commit you are about to merge.
4. Check the change against the repository's standards document.
5. Verify the behaviour — on a preview ([preview.md](preview.md)), not on a local
   server that ignores `.htaccess`.
6. Merge for release — normally `dev` into `main` — then deploy
   ([deploy.md](deploy.md)). Whichever direction the operator directs, what lands on
   `main` must already meet the conditions in [review.md](review.md).
7. Answer on the card: what you verified, what is live, what remains.

Merging is never the delivery. The card moves to `Done` when the site serves it.

## A card per finding — ask him to group

A card for every line of a check is the board turned into a to-do list. When a triage or
scan shows it, it is a finding like an issue in the repo — name it, and ask him to group
it. You do not group it for him: the cards are his.

- Name the cards that are one subject by number, and the card that should hold them —
  usually the card the change already has.
- He moves the items into one card's body, closes the others with a line naming where
  they went, and keeps that card's status true.
- Ask before reviewing any of them: a review of one card from a pile about to change is
  a review of the wrong shape.

## Sending work back

Say precisely what is wrong and where, and move the card to `Requires followup`.
One card, one reason set — not a lecture. If the same class of mistake appears
twice, the fix belongs in the repository's standards document, not in the card.

## Where answers go

An answer that must be seen from the board goes in the **issue body** — the board
shows the body and never the comments. A conversation goes in comments. Do not
rewrite a task description to add a report; that destroys the thing the card exists
to record.

## Adding an issue to the board

Auto-add is off by design; a board that pulls every issue from every repository
becomes noise. Add deliberately:

```bash
gh issue create --repo <owner>/<repo> --title "…" --body-file body.md --project "<project title>"
gh project item-add <nr> --owner <owner> --url <issue-url>
```

`gh` needs the `project` scope: `gh auth refresh -s project`.

## What not to do

- Do not create repository issues to track work; that is a second tracker beside
  the board.
- Do not move a card you did not review.
- Do not touch `Paused`.
- Do not close issues outside the project in front of you.
- Do not change assignees.
- Do not report from memory. Query.
