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
The agent-side flow is exactly that: list the inbox, fetch the interesting
threads, act, and mark the thread read with
`gh api -X DELETE notifications/threads/<thread-id>/subscription`.

GitHub sends a notification when **someone else acts on a thread you own or
a card you are assigned to**: a reply from the requester on your card, an
assignment landing on you, an @mention. **You get nothing from acting
yourself** — your own comments, status moves and reassignments are silent by
design — which is why the follow-up loop says "read the last comment" rather
than trusting an inbox.

### The same events reach users by email

Humans get the identical events double: as the inbox entry above, **and as
an email to the address registered on their account** (when the thread is
subscribed and their notification settings allow it — per account, under
*Settings → Notifications*). So "when does the user get an email" has the
same answer as "when does a notification exist": when someone else acts on
their thread, an assignment lands on them, or they are mentioned — and if
they watch the repository, for everything in it. **How a second user gets
notified by the first user's action**: first user creates the issue and
assigns the second → the second receives email + inbox ("assigned you");
first user @mentions them → "mentioned you"; first user replies on a thread
the second authored or watches → it arrives; nobody assigns, mentions or
watches → **nothing arrives**, no matter who created what.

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

**Which account, which token.** Board and repo work runs under the account
the project belongs to — read it from `gh auth status`, never assume it.
A personal access token carries the scopes the flow needs: `repo` (private
issues and pushes), `project` (board fields and statuses), `notifications`
(the inbox this section lives on). Create one at
`https://github.com/settings/tokens` (classic) or by the fine-grained flow,
select the account, grant those scopes, and store it in the host's own
credential store (`gh auth login --with-token` on a host that runs `gh`).
A token is per-account: the notifications it sees are that account's inbox,
so the agent's account is the one that must hold the scopes and the
subscription — and git pushes go over SSH separately (see
[git.md](git.md)).

### Setting it up the first time — walk the user through it

Everything above assumes a working login, a token and a watched repository.
When any of those is missing, setting it up is **the job** — do it with the
user, reading the steps out one line at a time, never handing them the whole
block to paste blindly. The order:

1. **Check what exists first** — `gh auth status` (logged in? which account?
   which scopes?), and the repository's remote (`git remote -v`). Half of
   these conversations end here: everything is already configured and
   nobody remembered.
2. **No login on the host** → create a token: the user opens
   `https://github.com/settings/tokens` in their browser, chooses *Generate
   new token (classic)*, gives it a name like `agent-board-work`, and ticks
   the three scopes — `repo`, `project`, `notifications`. Nothing else —
   and **none of the `org:` family even for an organisation's board**: the
   `project` scope already reads and writes org projects, and the flow never
   touches org or team membership, never manages runners. An `admin:org`
   token is full control of the organisation — membership included — and no
   card workflow justifies carrying that.
   **How long it lasts, and renewal.** At creation the page asks for an
   expiry. **Short is the secure choice** — for a first setup, **30 days**:
   the token is real money-shaped power over the account's repositories, and
   a leaked one that expires in a month heals itself. A **365-day token is
   the deliberate trade once the workflow has lived a month and nothing
   misfired** — fewer expiries, at the price of a longer window if it
   leaks; treat a choice beyond that (including *No expiration*) as what it
   is: convenience bought with an unhealing leak window, justified only for
   a machine that is never shared and never breached. Whichever you pick,
   write the date on the card or set a reminder — long-lived tokens die of
   neglect, not of expiry.
   **There is no renewal:** a token cannot be extended, so maintenance is
   one ceremony, identical whichever expiry you chose — *generate a
   replacement with the same three scopes, load it with
   `gh auth login --with-token`, delete the old entry under the token list
   on the same settings page (and tick the revocation box offered at
   expiry, or revoke manually)*. The host's credential store remembers the
   token in between; the only maintenance event anyone ever sees is
   `gh auth status` printing **expired** months later, which is also the
   detector that starts the ceremony. A token that was compromised — or
   that a terminal history captured — does not wait for expiry: revoke it
   on the same page immediately and run the ceremony now.
3. **Load it on the host** — `gh auth login --with-token`, pasted into the
   terminal. `gh auth status` then confirms account and scopes; that output
   is the receipt. The token displays only once at creation; paste it
   straight into the terminal, never into a chat message — treat it like a
   password the moment it exists.
4. **SSH for git** — a push asks for a key, not the token. If the remote
   already uses SSH and pushes work, done. If not: keypair
   (`ssh-keygen -t ed25519`), the user adds the **public** half under
   *Settings → SSH and GPG keys*, `ssh -T git@github.com` proves it
   ("Hi <username>!"), and the remote is `git@github.com:<owner>/<repo>.git`.
   Deploy keys — per-repository, read-only unless write is ticked — are
   another way when the key must not be account-wide; they belong in the
   card's task when the task is what demands them.
5. **Watch the repository** — the `PUT subscription` call from above, so
   replies actually arrive.

Say plainly which steps the user does in their browser (token generation,
adding the SSH key) and which you run in the terminal. The user never needs
to see the token after the paste, and you never send it anywhere except the
credential store.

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
`Requires followup` and a reply sits on it. For each:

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
technical side, the pattern, where things live — the agent still deduces
itself. The only time to go back to the card is when the reply is genuinely
ambiguous between two different pieces of work. Then ask one plain question in
the card and keep that card waiting; the loop moves to the next card.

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
answer "where does the data live", so the answer must come from the agent
reading the project, not from the user.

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

<what is needed, and what the technical reading of the repository implies —
which files, which page, where the value comes from — written by the agent,
from the code, so the requester is never asked>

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
