---
name: dev-rules
description: Developer workflow on GitHub — ask the requester what is needed in plain words, open one issue carrying the answers, and wait until the reply arrives with the actions. Covers finding the board through the project's README, reading progress and reporting it, creating `Change:`/`Fix:` cards, starting a new project from a pattern, and the git flow a work card follows (work on `dev`, never push or merge `main`). Use when asked about board progress or follow-ups, asked to create a task or project, or when changing code, committing or opening pull requests in these projects.
---

# Developer guidelines

**The foundation is the question.** Whatever is asked — a fix, a feature, a new
project — the first move is the same: ask the requester what is needed and what
it is for, in their own words. Then open one issue carrying the answers, and
wait. The requester is not technical: never ask them about architecture, data
or implementation — deduce that yourself from the repository and put it in your
own words on the issue. **Their reply on the issue is the approval, and it
carries the actions.** Until it arrives, nothing is built.

This skill is mostly about **communication**, and the communication happens on
a GitHub Projects board. A request becomes one issue in the repository the
work touches; the requester's reply on that issue is the approval and it
carries the instructions; the work happens on a branch and lands as a pull
request; the answer goes back on the card. The repositories carry their own
rules — every project's `README.md` and `docs/` say how its code is laid out,
configured and run, and those documents win over anything here. What this
skill adds is the order of the steps, the boundaries (never `main`, never an
invented fact), and the questions worth asking.

## The three conversations

Everything a requester brings lands in one of three conversations:

1. **Starting something new** — "create a task", "start a project": your move
   is the plain questions, one card, the wait.
2. **Reporting progress** — "what's happening on X": your move is to read the
   board for the cards assigned to us and report it, plain words, ending on
   who acts next. The cards that matter here are the ones sitting in the
   working statuses — todo, requires follow-up, in progress.
3. **Following up on a card** — "the fix for the contact form", or any
   specific change, fix or update the user names, however small, started
   right here in the conversation: your move is the same plain questions —
   what is needed, why — then one card at `Waiting`, assigned to them, and
   the wait. It only becomes work when their reply on the card arrives. The
   follow-up loop and card body are in
   [references/board.md](references/board.md).

The third is the commonest and the easiest to mistake for work: an ask like
"add a phone field" is *not* a change to make now, it is a card to open
unless a card already exists and their reply is on it. Check that first —
the loop in board.md — and only open a card when no card is waiting with the
answer already on it.

## Finding the board

Before any card work, read the **project's `README.md`**: it carries a *Where
the work is planned* section with the board link and the project value cards
carry. Read it first, every time; the link changes, the README holds it.

- No board section in the README? Ask the user which board — once — then
  write the section into the README yourself.
- No README at all? Same question, then create the README with the section.
- No repository in sight — the request came from no project folder? Ask which
  project, once, and say plainly that the answer may not survive the next
  conversation. Never guess a board.

The follow-up loop, card creation and statuses are in
[references/board.md](references/board.md) — open it for any of the three
conversations.

## When asked what the skills can do

This is the moment to advise, not to recite. The request by itself tells you
almost nothing, so build the answer from context:

**Read the installed skills' descriptions.** They are already in your context
— one sentence each, what it is for. If the user named a specific skill, that
one is the topic.

**Read where the conversation is.** A project folder with a README: the board
and its cards are concrete — say what is on them and what is waiting. No
project in sight: the concrete move is starting something — one card — and
the question of which project the others belong to comes with it, asked once.

**Read what the user actually said.** A project name → progress on it. "The
client wants…" → a new card. Something broken → a fix card. A bare phrase
with no follow-up → offer the simplest useful thing first: "Want to start
with what's on the board?"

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
