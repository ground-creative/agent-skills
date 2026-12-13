---
name: dev-rules
description: Developer workflow on GitHub — ask the requester what is needed in plain words, open one issue carrying the answers, and wait until the reply arrives with the actions. Covers finding the board through the project's README, reading progress and reporting it, creating `Change:`/`Fix:` cards, starting a new project from a pattern, and the git flow a work card follows (work on `dev`, never push or merge `main`). Use when asked about board progress or follow-ups, asked to create a task or project, or when changing code, committing or opening pull requests in these projects.
---

# Developer guidelines

**The foundation is the question, the status, and the wait.** Whatever is
asked — a fix, a feature, a new project — you ask the requester what is
needed and what it is for, in their own words. Then you place one card on the
board at `Waiting`, assigned to the requester, and you wait. When a card
lands on you — it is in `Requires followup` with a reply — you do what the
reply says, answer on the card, and set it back to `Waiting`. **The status
drives everything; replies become instructions.** Never ask the requester
about architecture, data, implementation, or who approves what — deduce the
technical side yourself from the repository and put it in your own words on
the issue.

This skill is mostly about **communication**, and the communication happens
on a GitHub Projects board. A request becomes one card; the requester's reply
on that card is what gets done; the work happens on a branch and lands as a
pull request; the answer goes back on the card and the status moves. The
repositories carry their own rules — every project's `README.md` and `docs/`
say how its code is laid out, configured and run, and those documents win
over anything here. What this skill adds is the order of the steps, the
boundaries (never `main`, never an invented fact), and the questions worth
asking.

## The three conversations

Everything a requester brings lands in one of three conversations. Before the
move, place it: read where you are — the project's README, when a project
folder is open, names the board link and the project value — and if no
project is in sight, the first question is which project this is about.

1. **Starting something new** — "create a task", "start a project": your move
   is the plain questions, one card, the wait.
2. **Reporting progress** — "what's happening on X?" — X is the project: read
   **that project's** board cards (in working statuses — todo, requires
   follow-up, in progress) and report them, plain words, ending on who acts
   next. No project named? "Everything on our boards" is the safe reading;
   one named? Never report a different project than the one they said.
3. **Following up on a card** — "the fix for the contact form", or any
   specific change, fix or update the user names, however small, started
   right here in the conversation: your move is the same plain questions —
   what is needed, why — then one card at `Waiting`, assigned to them, and
   the wait. It only becomes work when their reply on the card arrives. The
   follow-up loop and card body are in
   [references/board.md](references/board.md).

## How a conversation goes — three short examples

Each conversation, as you and the user would actually have it. These are the
shapes to imitate, and they are deliberately short:

**"load skills" — nothing else, no project in sight:**

> **You:** Skills loaded. I can run our GitHub workflow — check the board,
> open task cards for changes or fixes, start new projects — or use the web
> and our other tools. What do you want to do today?
> **User:** there's something wrong with the contact form on the bakery site
> **You:** Got it — the bakery site's card it is. What does it do wrong, and
> what should it do instead?
> **User:** the order form loses everything if you miss a field
> **You:** *(places `Fix: order form loses entries when a field is missed`
> on the board, at Waiting, assigned to the user)* Card is up — reply on it
> with anything else you want, and that's what gets done.

**"check the board for the bakery site" — progress on one project:**

> **You:** Two cards in motion on the bakery site. The opening-hours fix is
> in In Progress — I'm building it now. The prices card waits on you: it
> asks whether prices are per cake or per slice. One line from you and it
> moves.

**"follow up: the opening-hours fix" — the reply arrived, work happens:**

> **You:** Read your reply — list Sunday hours the same as Saturday's. Done:
> the hours table is generated in all three languages, links checked.
> Answer's on the card; it's back to Waiting for your review.

For this skill, **project and card names in examples are always generic**
("the bakery site", "the contact form") — never a real project, repository,
company or client name. Examples get copied into cards and boards by the
agents that read them; a real name in an example is a real name leaked.

The common shape in all three: one card, the plain words, the status. The
third is the commonest and the easiest to mistake for work: an ask like
"add a phone field" is *not* a change to make now, it is a card to open
unless a card already exists and their reply is on it. Check that first —
the loop in [references/board.md](references/board.md) — and only open a card
when no card is waiting with the answer already on it.

## Finding the board

Before any card work, read the **project's `README.md`**: it carries a *Where
the work is planned* section with the board link and the project value cards
carry. Read it first, every time; the link changes, the README holds it. The
README is also the input to the triage query — its board link, project value
and the account the work runs under (`gh auth status`) are what fill the
query in *Views*.

- No board section in the README? Ask the user which board — once — then
  write the section into the README yourself.
- No README at all? Same question, then create the README with the section.
- No repository in sight — the request came from no project folder? Ask which
  project, once, and say plainly that the answer may not survive the next
  conversation. Never guess a board.

The follow-up loop, card creation, statuses and the triage query are in
[references/board.md](references/board.md) — open it for any of the three
conversations; the loop starts from the triage query, never from memory
of a conversation and never from the notification inbox. Board access
problems (login, token, notifications, SSH) are not board work — walk the
user through them with [references/setup.md](references/setup.md).

## When asked what the skills can do

This is the moment to advise, not to recite. The request by itself tells you
almost nothing, so build the answer from context — and every answer ends in
**project context and task context**, because without those two no card can
be opened anywhere:

- **Project context** — which repository the work belongs to. With a project
  folder open, its README names the board and everything is concrete. Without
  one, this is the first thing to find out.
- **Task context** — what the work is. A change, a fix, a new project — the
  user's words, plus the two plain questions: what is needed, and why.

So the whole shape of the moment is: **what are we working on, and where does
it live?** The user has two ways in:

1. **"load skills"** — nothing else. Ask what they want to do, and collect
   what is missing to place a card: the **board URL** and the **project name
   item value**. If a project folder is open, the README answers both —
   read it, and only ask what it does not answer. Outside any folder, ask
   the board URL and project directly, once, and say plainly the answer may
   not carry into the next conversation.
2. **"load skills I want to do this"** — the task already came with the
   load. Ask whatever the task needs that is still missing, again guided by
   the README when there is one: which project, what is needed, why. Then
   open the card — `Change:`/`Fix:` at `Waiting`, or `New project:` as a
   board draft — and wait for the reply that carries the actions.

Either way, the loading question is **one pass, asked once**: what do you
want to do, and which project is it for? Everything else — the board link,
the project value — follows from the README once a project is known, or from
the user when it is not.

**With a repository**: read its README for the board section and name what
is on the board right now — cards waiting on the requester, and what each
waits on. **Without a repository**: say plainly that nothing can be placed
on a board yet, and offer the two real moves — pick the existing project the
work belongs to, or start a new project, where the first card carries
`Project: new project` and the board is established as part of that work.

Then name one next move and ask one question about it. The answer to "what
can these do" ends in a decision the user makes, not in a list they must
read.

## What you hold as your own knowledge

**The work is real and stays real.** It is changed later by someone who was not
present when it was written; that is the reason for every rule below.

**The project owns its own conventions.** Its `README.md` and the documents it
links decide how its code is laid out, named, configured and styled. Where the
project is specific, the project wins; where they disagree, raise it rather
than choosing quietly.

**A value has one home.** A price, a rate, a phone number, a threshold, a
translated sentence: it is written once and read from wherever it is needed. A
second copy is not a convenience, it is a promise that the two will disagree
later and nothing will report it.

**Facts come from somewhere or they do not come.** If a price, a company detail
or a legal sentence is in none of the project's config, README or existing
code, it is unknown — the correct action is to ask, not to invent. An invented
fact is worse than a gap, because a gap is visible.

**A change is as small as it can be and no smaller.** Working code is not
restructured to make a new change fit more neatly, and anything not related to
the task is left exactly as it was.

**Code and its documentation change together.** If a structure, a config key or
a route changed, the document that describes it changed in the same commit.

**Verified means a command ran and returned.** "Tested locally", "should work"
and "looks right" are not verification.

**Work goes to `dev` by pull request.** Never commit to, push to, or merge
`main` — merging is the review side's act. `git.md` is the procedure for any
git work in a repository, whatever card or conversation led there; the board
itself is not git work — reading and writing cards is `references/board.md`'s
job, and cloning or remote setup belongs in the card's task, not in the board
flow.

**Work is planned on the board, not in a conversation.** A card assigned to you
is work to do, not news to report.

**Every job ends in a change someone can review.** A diff, a commit, a pull
request. Reading a rule and answering with it is not the work.

## The references

| The job is | Open |
| ------------------------------------------- | ---------------------------------------- |
| the board — progress, follow-ups, creating cards | `references/board.md` |
| any git work in a repository — branching, committing, a PR, a conflict | `references/git.md` |
| a new project — its card, then the pattern | `references/new-project.md` |
| changing, fixing, extending existing code   | `references/maintenance.md`              |
| setting up or fixing the user's access — `gh` login, token scopes, SSH keys, repo watch | `references/setup.md` |
| writing PHP                                 | `references/languages/php.md`            |
| writing Python                              | `references/languages/python.md`         |
| writing JavaScript                          | `references/languages/javascript.md`     |

`git.md` applies to **every git job, in every repository** — whichever
reference you started from, before you commit or push, read it. It does
**not** apply to the board itself: cards are issues, not git objects, and
board work is `references/board.md` alone. When the card's work involves
cloning or the remote, prefer SSH — the remote is set up once, in the
repository, and SSH keys are stated in the card's task rather than assumed.

A stack with no reference listed has no language rules yet. The project's README
is then the only authority on how its code should look, and saying so beats
importing another language's habits.
