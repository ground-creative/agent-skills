# The board

Work is planned on a GitHub Projects board, not in a conversation. A card is
an item on that board; the board is where the request, the discussion and the
status live; the repository is where the code lives.

The foundation of everything here is **one question asked in plain words**.
The requester is not technical and does not know architecture — so you never
ask them about it. You ask what is needed and why, place the card, and wait.
**The status says whose turn it is: `Waiting` means the requester holds it,
`Requires followup` matched with a reply means you hold it, `In Progress`
means it is being worked. Nothing about "who approves" is a question to ask
anyone — the status and the assignment answer it by existing.**

**Relevance rule:** the cards that are yours are the ones **assigned to you**,
in the board's working statuses. Relevant is never "everything that
moves" and never "everything on the board" — a card assigned to someone else
is theirs until its assignment or status changes, whatever is said on it. The
triage query in *Views* below encodes exactly this filter, and every
"check the board" run starts from it.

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

## Staying in touch with the board

**The triage query is the check; notifications are only a prompt.** When the
user says "check the board" or "any activity", the work is the query in the
*Views* section above — it reads the board, cards assigned to you in the
working statuses, with their newest comment. Run it first, always. The
notification inbox is a second thing you may run **after** it, for anything
the query cannot see: an @mention from someone else, an unassigned thread the
requester started, anything moved to `Done` since the last check. An unread
inbox entry that the triage query also covers is not news — act on the card,
and the inbox entry goes stale on its own.

Notifications are how replies find you without a user typing "check the
board", and for an agent they are **just an API you read** — there is
nothing magical in it. The reading is one call, and each entry points at the
thread it came from:

```bash
gh api notifications                          # your inbox, newest first
gh api notifications --jq '.[] | select(.unread)'   # only unread
```

One entry says why it arrived (`reason`: `assign` — you were assigned,
`author` — you opened the thread, `mention` — someone @mentioned you), and
carries the issue's URL, which you fetch to read what was actually said.
Your flow is exactly that: list the inbox, fetch the interesting
threads, act, and mark the thread read with
`gh api -X DELETE notifications/threads/<thread-id>/subscription`.

GitHub sends a notification when **someone else acts on a thread you own or
a card you are assigned to**: a reply from the requester on your card, an
assignment landing on you, an @mention. **You get nothing from acting
yourself** — your own comments, status moves and reassignments are silent by
design — which is why the follow-up loop says "read the last comment" rather
than trusting an inbox.

The delivery chain has one link that silently fails: **watching the
repository.** Authoring an issue subscribes you to that single thread; being
assigned notifies you once at the moment of assignment. Neither keeps
flowing if the requester replies three weeks later, and a thread whose only
comments are yours has had nothing to deliver at all. **So: when a
repository becomes a working project — the first card you place in it —
watch it once:**

```bash
gh api -X PUT repos/<owner>/<repo>/subscription   # subscribe to all threads
```

Watch it under the account the work runs under, and do it once per
repository, in the same change as the first card. After that, replies find
their way to the inbox without anyone remembering to ask for progress.

Users and repositories need three things configured once: **a login
(`gh`), a token, and a watched repository.** When any is missing, that is
the job — **[references/setup.md](references/setup.md)** carries the whole
walk: what each step is for, who does it (user in a browser, agent in the
terminal), token scopes, expiry, renewal, the expiry reminder, and SSH —
nothing about the board loop lives there, and nothing about setup lives
here.

## The two queries — the executable form of checking the board

An agent cannot read saved views — they exist only inside the board UI's
state, which no API call exposes — and does not need to: the API reads
every card in every status, and filtering happens in the query itself.
Two queries cover the whole job. Their parameters come from the board's
README section; the first check of every session runs the first query,
never from conversation memory and never from the notification inbox.

### The triage query — "which cards are mine to act on?"

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 10) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name } } } content { ... on Issue { number title assignees(first: 5) { nodes { login } } status { name } state comments(last: 5) { nodes { author { login } createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number) | select(any(.content.assignees.nodes[]; .login == "<me>")) | select(.content.state == "OPEN") | select([.fieldValues.nodes[].name] | index("Todo") or index("In Progress") or index("Requires followup") or index("In Review")) | {n: .content.number, board: ([.fieldValues.nodes[].name] | map(select(. != null))), issueStatus: .content.status.name, last: (if (.content.comments.nodes | length) > 0 then (.content.comments.nodes | last | {by: .author.login, at: .createdAt}) else null end)}]'
```

Fill `<org>`, `<nr>` and `<me>` from the board's README; page with the
`endCursor` when `hasNextPage` is true. The status list is the working
statuses *in positive words* — **not** negations (`-status:Done
-assignee:someone`): a negated view includes cards with *no* assignee and
cards nobody ever assigned, which is not what "assigned to me" means, and a
view cannot be run by a script anyway. `Waiting` is absent because it holds
no reply for you; `Done` and closed issues are absent because the requester's
act that sets `Done` is the act that closes the issue — GitHub auto-sets the
issue's planning status to `Done` the instant it closes (`reason:
COMPLETED`), so "issue `CLOSED` with `last` comment from the requester" is
the same fact seen from the other side. Two exclusions therefore say the
same thing, and the triage filter carries **both**: the board-status list
above **and** `select(.content.state == "OPEN")` — the second because on an
org repo the board status field is manual-only and can sit at `In Review`
while the issue underneath is already closed; without the state check such a
card would slip into triage and read as open work that can never be
replied to. Drift — board status claiming work while the issue is closed —
is reported once on the card, never "fixed" by moving the board column.

> Run triage on a board whose README names it as "Work Daniel"
> (org `Jinda-Outsourcing-Co-Ltd`, project `1`, account
> `ground-creative`) returns a card whose issue has just been closed
> by its requester; the drift case is real, and both halves of the
> filter exist because of it.

The status list is also the thing to update when a board's stages change:
before running the query the first time on a new board, read the README, and
if the stage names there differ from these, correct this list to name that
board's stages, never the other way round.

### The lookup query — "what is happening on card N?"

The triage query answers "what is mine?". The other half of everyday work is
**"check card N for me", "what's happening on the prices fix?"** — a named
card. Running the full triage for that is the wrong tool: the card may be
assigned to someone else (its answer may be a status, not a turn), or sit at
`Waiting`, `Done`, or `Production` and the query filters those out on
purpose. Fetch it directly instead, by number, no filter:

```bash
gh api graphql -f 'query=query($cursor: String) { organization(login: "<org>") { projectV2(number: <nr>) { items(first: 50, after: $cursor) { pageInfo { hasNextPage endCursor } nodes { fieldValues(first: 10) { nodes { ... on ProjectV2ItemFieldSingleSelectValue { name } } } content { ... on Issue { number title state stateReason assignees(first: 5) { nodes { login } } status { name } comments(last: 5) { nodes { author { login } createdAt } } } } } } } } }' -F 'cursor=' --jq '[.data.organization.projectV2.items.nodes[] | select(.content.number == <N>) | {n: .content.number, title: .content.title, issueState: .content.state, board: ([.fieldValues.nodes[].name] | map(select(. != null))), assignees: [.content.assignees.nodes[].login], comments: [.content.comments.nodes[] | {by: .author.login, at: .createdAt}]}]'
```

Same query, `<N>` swapped in and the triage filter left off — it returns the
card wherever it sits, showing issue state, board status, who it belongs to
and the newest comments. That pair of queries covers every "check" ask: the
triage query is the loop-opener and answers "anything for me?"; this lookup
answers "anything on card N?" — including when the answer is *"it's not
yours, it's at `Waiting` for the requester"*. Keep both in muscle memory;
neither needs the board UI.

One rule for reading either result: the two sources of state on a card
behave differently. **Board status is always live for you to read and set;
the issue's `state` field (open/closed) may lag the board** — closure is
the repository owner's act, even when the work runs under your account.
So board status is the workflow's truth; issue state is what the person
looking at the issue alone sees. Report the board status; mention issue
state only when they disagree (the drift case above).

### Views — the human-side counterpart you cannot read

The team's board may carry **saved views** — named filters over the same
cards, built in the UI for its people. **You never read a view and never
need to**: no API exposes their definitions, and the triage query above is
your equivalent of the one view that matters here — a view saved as
`assignee:@me -status:Done` stands for exactly that query, nothing more.

Two sentences of view knowledge still earn their place. **One:** when the
user cannot find a card — "where is my card gone?" — the likeliest cause
is their view filtering it out while your queries still show it. Say what
you see ("the card is there, in `Production`"), then tell them the fix is
a view switch, not a missing card. **Two:** views are theirs to create and
change — help them use what exists, never rename or reorganise their views
yourself.

When the user cannot find a card — "where is my card gone?", "X is not on
the board" — remember first that you and they may be seeing different
things: their view may filter out exactly that card while yours shows it.
So say what you see ("the card is there, in `Production`"), then ask which
view they are on and tell them how to switch — the fix is a view switch, not
a missing card. Views are theirs to create and change; help them use what
exists, never rename or reorganise their views for them.

## Two jobs

There are two, and they are different:

| | Follow up | Create |
| --- | --- | --- |
| Trigger | a card exists with a reply you have not acted on | someone asks for something |
| Action | read the reply, do what it asks, answer in the card, wait again | ask what is needed — in plain words — then open the card and wait |

Follow up comes first. It is the job that goes wrong when it is skipped.

## Follow up: the loop

Before any work, and before any report: check the **cards assigned to you**,
oldest unanswered reply first. A card is yours to act on when it is in
`Requires followup` and a reply sits on it. The triage query in *Views* above
is how the check runs — it returns the cards assigned to you, in the board's
working statuses, with the newest comment and who wrote it; a card you cannot
see in that query is not a card you owe work on.

For each:

1. **Read the last comment first.** Not what you remember of the card — what
   was last said. A report built from memory is how a reply gets missed.
2. **The reply is the instruction.** The requester answers your questions;
   what they answer is what you do. If their answer is ambiguous, ask one
   clarifying question in the card and keep waiting — do not guess. Whether
   it "approves" anything is not a question you ask anyone; the fact that a
   reply exists and the card is in `Requires followup` is your turn.
3. **Do the work**, by the rules of the reference it needs — maintenance for a
   change to existing code, `new-project.md` for something with no repository
   yet, git.md for every commit and PR.
4. **Answer in the card** — what you did and how you verified it, in words the
   requester can follow in a minute.
5. **Move the card back to `Waiting`** and set Status on the board **and** on
   the issue. Set both, every time — see *Two statuses below*. That is the
   whole cycle: reply in, work, answer, back to `Waiting`.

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
technical side, the pattern, where things live — still comes from you:
deduce it. The only time to go back to the card is when the reply is
genuinely ambiguous between two different pieces of work. Then ask one plain
question in the card and keep that card waiting; the loop moves to the next
card.

## Create: the task

Someone asks for something — a change, a fix, a feature, a new project. The
agent's job is to ask the right plain questions and open one issue.

### The issue belongs to the right repository

**A real issue cannot exist without a repository, and it must be created in
the one the work touches** — never in a different repo, never in a
convenient one, never in an agent-created one. The README tells you which
repository you are in (the project folder), and its board section gives the
`Project` value the item carries. That pair — repository for the issue,
project value for the board item — is how a card ends up attached to the
right work:

1. **Read the project's README.** It says which board and which project
   value; the repository is the folder you are working in.
2. **If the request touches that repository, the issue goes there.** No
   asking; the folder answered the question.
3. **If the request touches a different project the user named**, but no
   folder for it is open: do not guess the repository from a name. Say which
   repository you believe it to be — *"this sounds like it belongs to the
   bakery site's repository, `bakery-owner/bakery-site`"* — and ask once for
   a yes. Wrong-repo issues are expensive to unwind and invisible until
   someone else finds them.

   Worked example from the wild: the ask was "create a site for my new
   business", the folder was eventually named as `businessinsiam.com` — and
   that folder's README (its board section exists for exactly this) fixed
   the pair: issues to `Dangerson77/BiS-Website`, cards carrying
   `Project: BIS Website`, although the user's own words said neither name.
4. **If no repository is in sight at all**, see *the new-project case*
   below — or ask which project it belongs to, once, before anything is
   created.

**Never create a repository to host an issue.** Only a new project gets a
board draft instead of an issue, for exactly this reason.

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
answer "where does the data live": the answer must come from you reading the
project, not from the user.

### The card

| Field | Value |
| --- | --- |
| Title | `Change: <what is needed>` or `Fix: <what is broken>` — after the requester's words |
| Repository | the repository the work touches — see the new-project case below |
| Project | the value the README names — or **`new project`** when the work is starting one |
| Status | `Waiting` on the board |
| Priority | empty — the requester sets it |
| Assignee | the requester — **the person talking to you in this conversation.** Never the site's owner, never the repo's owner, never anyone inferred from the repository, an organisation or the subject of the questions |
| Body | the card body below |

**The card is assigned to the requester.** The reason is simple: someone has
to hold the card while it is waiting for a reply, and it should be the
person who asked for the work — the one you were talking to. It is not an
approval step and not something to discuss with anyone.

**The requester is who you were talking to, not who the work is about.** A
client's request delivered through their operator is placed on that operator
— the conversation's user — every time. The repository comes from the
README; the assignee comes from the conversation. Neither is inferred from
the other, from the repository owner, or from the subject the questions are
about. Saying "I placed it with the client because it is the client's
request" is inventing a requester — the same failure as inventing a price.

### The title

One line that reads clearly in a list of many. It is the prefix plus the
requester's own words — nothing more:

| The card is | The title starts with | Example |
| --- | --- | --- |
| a change | `Change:` | `Change: add a phone field to the contact form` |
| a fix | `Fix:` | `Fix: contact form rejects Italian phone numbers` |
| a new project | `New project:` | `New project: booking site for the boat rentals` |

The rules the list of one enforces:

- **After the prefix, the requester's words** — the task's own words beat a
  cleaner phrasing you would have written, because the person who asked
  recognises their request on sight.
- **Lowercase after the prefix**, except names that are capitalised anyway;
  **no trailing full stop**.
- **No technical words the requester did not use** — the title is the plain
  version; the technical reading lives in the body.
- **Short enough to scan** — if it needs a second line, the second line
  belongs in the body.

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

### When there is no repository — the new-project draft

A new project has no repository, and **GitHub cannot hold an issue without
one** — so for this one case you place a **draft item on the board** instead
of an issue, with `Project: new project` and the full body above inside it.
That is the one allowed draft: for every other kind of work the card is a
real issue in the repository it touches, because a draft has no comment
thread and notifies nobody, and those jobs need to be discussed.

**The draft carries the same fields a card carries, assignee included** —
`Title: New project: …`, `Project: new project`, `Status: Waiting`,
**`Assignee: the requester you are talking to`**, `Priority: empty`. A draft
needs no repository to have an assignee, and the assignee survives the
conversion into a real issue later. A draft with nobody on it is a card
nobody holds and nobody watches — how a reply lands and goes unseen.

**You never create a repository to turn the draft into an issue.** Creating
a repository is the user's or reviewer's decision — size, name, owner,
visibility are theirs. The new-project flow is then:

1. the draft sits on the board at `Waiting`, carrying the plan;
2. the requester's reply — wherever it lands, chat or comment — is the
   instruction, as with any card;
3. the reviewer creates the repository;
4. the draft is converted into a real issue **in that repository** and moved
   into its project column, still carrying the plan and the answers.

Steps 3 and 4 belong to the reviewer's setup. Your part is a complete,
convertible draft: title, body, questions — all of it written so that
copying it into the new repository as its first issue loses nothing.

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
| `Waiting` | `Todo` |
| `Requires followup` | `In progress` |
| `In Progress` | `In progress` |
| `In Review` | `In review` |

**No row for `Done` — because this workflow never sets it.** `Done` is the
requester's status, set when they confirm the delivered change; and it is
**they who close the issue at that moment** — never the developer, on any kind
of repository, org-owned or not. What fundamentally happens when an issue is
closed: the issue leaves its project column by the tracker's own rule, its
thread becomes read-only of new workflow, and every notification it was
sending stops — a closed issue is finished work, not work waiting on anyone.
The developer closing it would be declaring the requester's acceptance before
it exists; that is why `Done` sits in the *requester's* column of the status
map at the top of this file. When your work completes, the card goes back to
`Waiting` (issue `Todo`), the requester reviews the answer, confirms by
setting `Done` — and only then closes. **Never write a close command**
(`gh issue close`, `stateReason` mutations) on a card, anywhere, on any repo:
if you meet drift — board already `Done`, issue still open because the
requester hasn't closed it yet — report it in the card once and leave closing
where it belongs, with the requester."

**`Production` is a board status that is not ours.** Some boards carry a
status for work that is live in production — it is set by the requester or
their team when they deploy, not by the developer. You read it as
"this change is live and confirmed"; never set a card to `Production`
yourself, and never move a card *from* `Production`. If a board's stage names
differ from these, ask the requester what theirs mean before moving anything —
once.

**Reading the issue is not reading the board.** The board is the workflow; the
issue status is a summary for someone who found the issue on its own.

## Never

- Start or report work without checking the cards assigned to you.
- Ask the requester about architecture, data, any technical decision, or who
  approves what — deduce it yourself and put it on the card; the status and
  assignment do the rest.
- Work a card that has no reply on it — no reply in `Requires followup`, no
  turn.
- Guess what an ambiguous reply meant — ask in the card, once.
- Leave a card in `Waiting` after answering it — set both statuses.
- Set `Priority`. The requester sets it.
- Create a repository to give a card an issue to live in. New projects get a
  board draft; the reviewer creates the repo.
- Hardcode a board link, a project name or a login in this file or the skill.
- Push to `main`, or merge a pull request. See [git.md](git.md).
