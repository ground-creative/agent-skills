# Running the board

Use when triaging, reviewing, closing, or reporting on work.

A card is a real issue once it exists in a repository; a draft card lives only on the
board. One `Status` field drives everything.

## Statuses

A status says **what state the work is in**. It is not a mood and not a placeholder.

| Status              | The work is                                   | Set by       |
| ------------------- | --------------------------------------------- | ------------ |
| `Todo`              | not started                                   | developer    |
| `In progress`       | somebody is working on it **right now**       | developer    |
| `Requires followup` | you replied, they act                         | you          |
| `Waiting`           | you owe an answer                             | you          |
| `In review`         | finished work is being read                   | you          |
| `Production`        | **finished and verified live on the machine** | you          |
| `Done`              | finished but not live                         | you          |
| `Paused`            | set aside; do not act, do not move            | the operator |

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

### Finishing ordinary work

`Production` and `Done` both mean an ordinary issue-backed card is complete. Setting
the final status and closing the backing issue are one completion action, not two
separate approvals: `Production` records verified-live work, `Done` records finished
non-live work, and both close the issue.

1. Confirm the existing completion and acceptance requirements hold; for visual, copy,
   pricing or legal work, the required operator/user acceptance must already be recorded.
2. Set the card to `Production` or `Done`. The board tool closes the backing issue
   as completed as part of the same transition: it closes the issue first, then sets
   the status, and reads both back. Do not run `gh issue close` yourself.
3. Report the final status and the issue state as returned by the tool. If either
   check fails, do not claim the completion landed; show the mismatch and repair it
   before continuing.

This closure accompanies the final status and needs no additional operator approval
once eligibility is established. Standalone-issue reconciliation, deletion, off-boarding
and other discretionary closures still require operator approval. Board-only drafts have
no issue to close; scratchpad, environment and routine records retain their own
lifecycles.

## Read the project, every time

Never work from memory or from an inbox. Return open board-backed issues and persistent
drafts in the declared `Project`, including their status, owner, recent activity and draft
body. Read the authenticated account through the non-disclosing check in
[setup.md](setup.md), not raw credential output.

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") {
  projectV2(number: <nr>) { items(first: 50, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes { id type
      fieldValues(first: 20) { nodes {
        ... on ProjectV2ItemFieldSingleSelectValue { name field {
          ... on ProjectV2SingleSelectField { name } } } } }
      content {
        ... on Issue { number title url state updatedAt
          assignees(first: 5) { nodes { login } }
          comments(last: 3) { nodes { author { login } createdAt } } }
        ... on DraftIssue { title body updatedAt
          assignees(first: 5) { nodes { login } } }
      }
    } } } } }' -F 'cursor=' \
  --jq '.data.organization.projectV2.items.nodes[]
    | select(any(.fieldValues.nodes[]; .field.name == "Project" and .name == "<project>"))
    | select(.type == "DRAFT_ISSUE" or .content.state == "OPEN")
    | {id, type, n: .content.number, title: .content.title,
       status: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]),
       who: ([.content.assignees.nodes[].login] | join(",")),
       updated: .content.updatedAt, body: .content.body,
       lastBy: (.content.comments.nodes | last | .author.login)}'
```

Replace `<org>`, `<nr>` and `<project>` from repository `AGENTS.md`. Paginate with
`endCursor` while `hasNextPage`. Drafts have no issue number or comments; read their bodies.
Fetch only fields needed for the task when restricted infrastructure records are outside the
current scope.

## What is going on: the two views

Assignee says **who durably owns the work or record**. Status says **whose turn it is**.
They are different questions and both get asked.

| View                                  | Query it with                                     | Means                                                                                                                                                         |
| ------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Ours** — work I hold                | assignee = my account (`gh auth status` names it) | I own the operational work or record                                                                                                                          |
| **Theirs** — work the developer holds | assignee = the developer's account                | he owns the implementation work                                                                                                                               |
| **Whose turn** — across both          | `Status`                                          | `Waiting` / `In review` are mine. `Todo` / `In progress` / `Requires followup` are the developer's. `Paused` is nobody's. `Production` / `Done` are finished. |

So the two questions have two answers and both belong in a report:

- **What am I owed?** items at `Waiting` or `In review`, regardless of durable owner.
- **What is the developer owed?** ordinary work items at `Todo`, `In progress` or
  `Requires followup` are the developer's. The `[devops scratchpad]` is DevOps's own
  working set and follows its own lifecycle; never classify it as a developer turn.
- **What is stale?** an item with no owner, an unknown status, or a durable owner that
  contradicts the kind of work. A developer remaining assigned during `In review` is valid;
  status and assignee do not have to agree. The `[devops scratchpad]` remains assigned to
  devops whatever its current work state.

Apply this grouping filter **to the already project-filtered results** from the query above.
Supply `$me` from the non-disclosing authentication check; do not run an unscoped board query:

```bash
  --arg me '<authenticated-account>' --jq '
    [ .[]
      | select(.who != "")
      | {n, title, status, who, updated} ]
    | group_by(if .who == $me then "ours" else "theirs" end)
    | map({view: (if .[0].who == $me then "ours" else "theirs" end), items: .})'
```

- **ours** — assigned to my account: the work I hold.
- **theirs** — assigned to anyone else: the work the developer holds.
- **`who` empty** — nobody's. That is a finding on its own, not a view.

Then within each side the status decides the turn, from the table above, except the
`[devops scratchpad]`: it is DevOps's checklist, not a turn-based handover. `Todo` means
not started, `In progress` means unfinished, `Paused` means parked by the operator and
`Done` means every item is complete. Never use `Requires followup` on it: dependencies are
unchecked items whose linked work cards carry their own handover statuses. If the jq is
more trouble than it is worth in a given shell, print `who` and `status` per row and read
them — what matters is that both questions are answered, not that the filter is clever.

**A draft may hold real work or a persistent record.** Its body is authoritative, and its
status describes that work or record. Do not treat every draft as a developer turn: a
scratchpad assigned to devops stays with devops even when it reflects a developer's open card.

The report shape is in _Report to the operator_ below — the two views decide what goes in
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
  newest entry first — the format is in the skill under _Work lives on the board_.
- **Standing environment facts have their own persistent drafts** —
  `[devops environment] <project>` and, for shared machines,
  `[devops environment] host:<host-id>`. Paths, ports, docroots and reload procedures belong
  there under the restricted-readership and approval rules in
  [environment-record.md](environment-record.md). Do not duplicate them in work cards or
  project summaries.
- **A draft of finished work still carries a status** — the state it reached:
  `Production` if it is live, `Done` if it is finished and put away, `Paused` if it
  was decided and not built. What it never carries is `In progress`.
- **One draft per active working set is the scratchpad** — title
  `[devops scratchpad] <project>`, assigned to you always. It holds current work, checked
  items, temporary state and next action; it is not proof of completed work. Its lifecycle
  and completion rules are in [scratchpad.md](scratchpad.md). Read it before the work card.

## Finding the board

There are two entry modes; do not confuse them.

### Board-first activity

1. Obtain the board URL/ID from the operator's request or existing DevOps context. If absent,
   ask once. Operational boards are private by default.
2. Follow [setup.md](setup.md): identify missing tooling separately, authenticate locally,
   identify the DevOps account and request the required organization/project permission.
3. Query DevOps-owned items and recent activity across that board. Do not require repository
   access and do not use public fetching to bypass privacy.
4. Read relevant `[devops scratchpad]` drafts for context. Their **Permanent** section
   supplies the repository URL; a selected card may also link its backing repository.
5. Only when selected work requires it, read that repository's root `AGENTS.md` through
   authorized remote access. No local clone is needed for instructions. A private-repository
   404 is an access issue to resolve, not evidence that the repository is absent.

### Repository-first work

For a named repository's change, review or audit, its root `AGENTS.md` is the **one home** of
its board URL and `Project`, or an explicitly boardless choice—not the README or `ROLES.md`.
Read it before project-scoped triage. If the declaration is absent, ask once for the board
URL/`Project` or boardless choice and write it there before work.

Boardless projects use the durable non-secret environment/work/observation references declared
in `AGENTS.md`. Environment operations stop when those references are absent or unreadable.
Never guess a board from a repository name, organization or previous project.

One project per session unless the operator asks for a general DevOps activity check. In that
case enumerate DevOps-owned items across the selected board, then read only those items and
their referenced project records; do not scan unrelated repositories.

## Putting a project on the board, or taking it off

The board lives in the repository's `AGENTS.md`, so moving a project is a file change
and a card sweep — done in one session, never half of it.

**Onto the board.**

1. Find the board, or create it. One board can hold many projects; the `Project`
   value is what keeps them apart. No board yet: creating one is a change outside the
   repository. Follow _A new board_ below and wait for the operator's yes before
   anything is created.
2. Edit `AGENTS.md`: the board URL and the `Project` value, replacing "no board here".
3. Existing open work becomes cards — one per piece, assigned, at its real status. Say
   which ones you created and where each came from.
4. Say in the commit and to the operator that tracking moved, so nobody keeps a list
   somewhere else.
5. Confirm the developer's session can reach the board before work resumes
   ([setup.md](setup.md)).

**Off the board.**

1. Close or hand over open work cards first. A card nobody will look at again is worse
   than no card.
2. Choose and approve the access-controlled boardless environment runbook plus its work and
   immutable-observation stores. Migrate the project environment runbook, project summary and
   routine history, then read them back. Do not close them as ordinary work.
3. Edit `AGENTS.md`: replace the board block with "no board here" and durable non-secret
   references to those approved runbook/work/observation locations. Environment operations
   cannot continue until those references resolve.
4. Say what happened to each work card — closed, kept or moved. Keep shared-host records used
   by other board-backed projects shared; never move or delete them for one departing project.
   Remove only the departing project's link after its replacement runbook is verified.

Both directions are a decision the operator makes. Ask, show the edit, then do it.

### A new board

The developer works from the same board, so build it for both roles. The script
[scripts/create_board.py](../scripts/create_board.py) does the building; you ask,
run it, and check. It creates one private board and changes nothing that already
exists.

**Who does what.**

| Who      | Does                                                                                        |
| -------- | ------------------------------------------------------------------------------------------- |
| Operator | Says yes to creating the board. Names the organisation and the projects.                    |
| You      | Ask, show the plan, run the script, give the team access, check, record where the board is. |

**The organisation.** The board belongs to a GitHub organisation, and that
organisation must already exist. Never pick one from the repository's name or
from a board you worked on before: ask the operator which organisation owns the
work. If there is none, creating it is the operator's step; come back when it
exists.

**Ask once, in one list.** You need four things, and none of them can be read
from the repository:

- the organisation that will own the board;
- a title for the board;
- the projects: one `Project` option per repository or client of this team;
- the developer account. The `Developer` view shows every card that is not
  assigned to this account, and it is normally the account that created the
  board.

**Show the plan and wait for a yes.** Run the script with `--dry-run`. It prints
what would be created and creates nothing. Show that to the operator and stop
until you get a yes.

**Create the board.** Run the script without `--dry-run`. It needs the GitHub CLI,
logged in to an account that may create boards in the organisation:

```bash
python3 scripts/create_board.py --org <org> --title "<title>" \
  --project "<project>" [--project "<project>" ...] --developer <developer account>
```

It gives the board these fields. An option with another name hides the card from
a role.

| Field      | Options                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------- |
| `Status`   | `Todo`, `In progress`, `Requires followup`, `Waiting`, `In review`, `Production`, `Done`, `Paused` |
| `Priority` | `High`, `Medium`, `Low`                                                                            |
| `Project`  | the projects the operator named, plus `New Project` and `Miscellaneous`                            |

It adds four views: `Developer`, `Devops`, `Production` and `Done`. It then adds
one card, sets the card's status, reads it back and removes the card. It prints
the board's URL at the end.

**If the script stops partway,** the board may exist by now. Look at it in
GitHub. Do not run the script again on the guess that nothing was created: that
makes a second board.

**Give the team access.** The script cannot do this: GitHub has no API for adding
people to a board. A new board in an organisation is private, so nobody else can
see it until you link it to a team:

```bash
gh project link <number> --owner <org> --team <team-slug>
```

If the organisation has no team yet, the operator creates one and says who
belongs to it. Ask for the team once, then link the board to it.

**Record where the board is.** Write the board URL and the `Project` value in the
repository's `AGENTS.md`. A role finds the board only there.

**Check it before the first real card.** Put one card on the board and confirm
that the developer account can read it, move its `Status` and write on it. If it
cannot, fix the access ([setup.md](setup.md)) before any work is placed there.

Never change the options of a board that already holds cards without the
operator's yes: a renamed option removes that status from every card that had it.

## Standalone issues are a second tracker

A repository issue backing a board item **is the card**; its comments are the card's
conversation. Only an open standalone issue not represented by a board item is a second
tracker and a finding.

Check it as maintenance, not once:

```bash
gh issue list --repo <owner>/<repo> --state open --json number,title,author,createdAt
```

- Match every open issue to a board item before judging it.
- **For a standalone issue**, name its number, title and author. Show the proposed board
  move or closure to the operator and wait; do not silently convert or close it.
- **Do not create a second card about the same work.** Reconcile the existing issue with
  the board, then use that board-backed issue as the card.
- **Check in every review and every routine check.** A second tracker grows one reasonable
  issue at a time.

## Checking activity — the whole picture

On a project/activity entry, read `[devops scratchpad] <project>` and
`[devops environment] <project>` first, then the actual work card. For a general DevOps
queue check, start with assigned work items at `Waiting` or `In review`, plus operational
work currently `In progress`; use the scratchpad to understand each selected item.
Persistent `[devops environment]` and `[devops routine]` drafts are context/reference
records, not automatically tasks to act on.

Then read the relevant `[devops scratchpad] <project>` for current work, outstanding items,
temporary state and next action. Its status never overrides newer work-card evidence. If absent,
continue the board/repository check and create it from verified findings; absence is not
inactivity.

Finally check recent Developer cards, replies and relevant PR/deployment evidence in the same
project scope. Report what requires DevOps action, what waits on someone else and what changed
since the last check. A general "check my activity" may enumerate DevOps-owned items across
projects, but reads only those items and the project records they explicitly reference.

The detailed checks below provide dates, stale-work signals and repository reconciliation.

**1. The board, with dates.** Use sibling `Issue` and `DraftIssue` fragments and filter
explicitly on this project's `Project` value:

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") {
  projectV2(number: <nr>) { items(first: 50, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes { id type
      fieldValues(first: 20) { nodes {
        ... on ProjectV2ItemFieldSingleSelectValue { name field {
          ... on ProjectV2SingleSelectField { name } } } } }
      content {
        ... on Issue { number title url state updatedAt
          assignees(first: 5) { nodes { login } }
          comments(last: 1) { nodes { author { login } createdAt } } }
        ... on DraftIssue { title updatedAt
          assignees(first: 5) { nodes { login } } }
      }
    } } } } }' -F 'cursor=' \
  --jq '.data.organization.projectV2.items.nodes[]
    | select(any(.fieldValues.nodes[]; .field.name == "Project" and .name == "<project>"))
    | select(.type == "DRAFT_ISSUE" or .content.state == "OPEN")
    | {n: (.content.number // "-"), title: .content.title,
       status: ([.fieldValues.nodes[] | select(.field.name == "Status") | .name][0]),
       who: ([.content.assignees.nodes[].login] | join(",")),
       updated: .content.updatedAt,
       lastBy: (.content.comments.nodes | last | .author.login),
       lastAt: (.content.comments.nodes | last | .createdAt)}'
```

Paginate while `hasNextPage`. Replace `<org>`, `<nr>` and `<project>` from repository
`AGENTS.md`; never infer the scope.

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

| Looks like                                  | Usually means                                          |
| ------------------------------------------- | ------------------------------------------------------ |
| in the developer's turn, untouched for days | he has not started, or is stuck and has not said       |
| in my turn, untouched for days              | I owe something and have not delivered                 |
| `Paused` for weeks                          | a decision has not been made. Ask, or say it is parked |
| `Production` / `Done` and untouched         | normal                                                 |

**A stale item is a finding with an action**, not a row in a table:

- **In my turn, untouched**: do it now, or say to the operator what blocks it.
- **In the developer's turn, untouched past a day**: tell the operator, then post once
  on the card asking for status — the state, the age, the ask; no ultimatum.
- **`Paused` for days**: ask the operator whether it is still parked.
- **A wrong field**: an unknown status, no durable owner, an owner that contradicts the
  kind of work, a card in `Miscellaneous` whose repository exists, or a project with no
  `Project` option. A developer remaining assigned during review is normal. Say what is
  wrong, propose the fix, and with the operator's yes make it.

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

- **An open issue not linked to a board item** is the finding from _Standalone issues_ —
  a second tracker, not a board-backed card.
- **An open pull request with no card** says the same about a change on a board-backed
  project.
- **Commits newer than the last card activity** mean work is happening that the board does
  not know about.
- **`AGENTS.md` or `ROLES.md` missing**, or `CLAUDE.md` that is not `@AGENTS.md`, is the
  repository off the standard — pass 0 of the audit, and the same conclusion: fix it first.
- **No commit and no card movement for a week** is a stalled project. Say that rather than
  reading out statuses.
- **A card per finding** — many small cards that ship in one change make the board
  unreadable. Name them and ask him to group them: _A card per finding_ below.

**4. Then advise.** The report is not the table — it is the table and what to do about it:
the two views, anything stale with its age, anything wrong (a standalone issue, an invalid
status or durable owner, a pull request nothing tracks, an agent file missing), one
recommendation, and one question if you need an answer.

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

| #   | Card                                                   | Status              | Whose turn |
| --- | ------------------------------------------------------ | ------------------- | ---------- |
| 7   | Change: chatbot answers questions outside office hours | `Requires followup` | developer  |

then which card you propose to act on, and the one question you need answered if any.

## Reviewing a card

1. Read the card's body for the task and the comments for the developer's report.
2. Inspect the diff — a direct change on `dev` or a branch PR into `dev` — and the release PR when promoting to `main`. The diff is the claim; the card is the summary.
3. Run the repository's checks on the commit you are about to merge.
4. Check the change against the repository's standards document.
5. Verify the behaviour — on a preview ([preview.md](preview.md)), not on a local
   server that ignores `.htaccess`.
6. Merge for release — normally `dev` into `main` — then deploy
   ([deploy.md](deploy.md)). Whichever direction the operator directs, what lands on
   `main` must already meet the conditions in [review.md](review.md).
7. Answer on the card: what you verified, what is live, what remains.

Merging is never the delivery. Move the card to `Production` after the deployed change is
verified live, or to `Done` when it is finished without going live, using
[Finishing ordinary work](#finishing-ordinary-work) so the backing issue closes with
the final status.

## A card per finding — ask him to group

A card for every line of a check is the board turned into a to-do list. When a triage or
scan shows it, it is a finding like an issue in the repo — name it, and ask him to group
it. You do not group it for him: the cards are his.

- Name the cards that are one subject by number, and the card that should hold them —
  usually the card the change already has.
- He consolidates the items into one card's body, marks the others as consolidated with
  the destination named, and keeps the surviving card's status true. Close any duplicate
  backing issue only with operator approval; the surviving issue closes when its card
  reaches a final status.
- Ask before reviewing any of them: a review of one card from a pile about to change is
  a review of the wrong shape.

## Sending work back

Say precisely what is wrong and where, and move the card to `Requires followup`.
One card, one reason set — not a lecture. If the same class of mistake appears
twice, the fix belongs in the repository's standards document, not in the card.

## Where answers go

A conversation or work report goes in **comments on the board-backed issue**. The issue
body is the task; do not rewrite it to add a report. A substantive correction to a
developer-owned task needs operator approval. If a decision needs a durable home outside
the conversation, link that record rather than replacing the task.

## Adding an issue to the board

Auto-add is off by design; a board that pulls every issue from every repository
becomes noise. Add deliberately. A newly created issue becomes a card only after it is
linked as a board item and read back with its `Project`, `Status` and assignee verified:

```bash
gh issue create --repo <owner>/<repo> --title "…" --body-file body.md --project "<project title>"
gh project item-add <nr> --owner <owner> --url <issue-url>
```

Until that link exists, it is an unlinked standalone issue and must not be used for
tracking. `gh` needs the `project` scope: `gh auth refresh -s project`.

## What not to do

- Do not create or use an unlinked standalone repository issue as a second tracker.
- Do not move a card you did not review.
- Do not touch `Paused`.
- Do not close issues outside the project in front of you.
- Do not change assignees for a status change; ownership changes require approval.
- Do not report from memory. Query.
