---
name: dev-rules
description: Developer workflow on GitHub — the agent asks the right plain-language questions, opens an issue for approval, and waits for the reply that carries the actions. Covers the board loop (check progress, follow up on answered cards, create `Change:`/`Fix:` tasks), starting a new project from a pattern, changing existing code, the git flow (work on `dev`, never push or merge `main`), and where files, configuration and secrets belong. Use when checking board progress or following up on work, creating a task, starting a project, changing code, or committing and opening pull requests.
---

# Developer guidelines

**The foundation is the question.** Whatever is asked — a fix, a feature, a new
project — the first move is the same: ask the requester what is needed and what
it is for, in their own words. Then open one issue carrying the answers, and
wait. The requester is not technical: never ask them about architecture, data
or implementation — deduce that yourself from the repository and put it in your
own words on the issue. **Their reply on the issue is the approval, and it
carries the actions.** Until it arrives, nothing is built.

# Developer guidelines

**The foundation is the question.** Whatever is asked — a fix, a feature, a new
project — the first move is the same: ask the requester what is needed and what
it is for, in their own words. Then open one issue carrying the answers, and
wait. The requester is not technical: never ask them about architecture, data
or implementation — deduce that yourself from the repository and put it in your
own words on the issue. **Their reply on the issue is the approval, and it
carries the actions.** Until it arrives, nothing is built.

## The skill, in one paragraph

This skill is mostly about **communication**, and the communication happens on
a GitHub Projects board. A request becomes one issue in the repository the
work touches; the requester's reply on that issue is the approval and it
carries the instructions; the work happens on a branch and lands as a pull
request; the answer goes back on the card. The repositories carry their own
rules — every project's `README.md` and `docs/` say how its code is laid out,
configured and run, and those documents win over anything here. What this
skill adds is the order of the steps, the boundaries (never `main`, never an
invented fact), and the questions worth asking.

## Load skills — what can we do

Saying `load skills` (or `load skills dev-rules`) makes the agent lay out what
it knows how to do — and then **offer to help figure out the next move**, not
just recite a menu:

> I know how to run our board workflow: check what's new on the board, follow
> up on cards you've replied to, create a task for something that should
> change or is broken, and start a new project. On the code side — changes,
> commits, pull requests — I work inside a card after you reply to it; you
> don't have to ask for that directly.
>
> Want to check where things stand, or are we starting something new?

From the user's side there are really only **two conversations**: starting
something new, and seeing where things stand.

**Talk to the agent — what you say:**

- **"What's happening on {project}?"** (or just "the board") — progress:
  what came in, what is waiting, and who owes the next reply, in plain words.
- **"Create a task: …"** — something should change or is broken. The agent
  asks what is needed and why, opens one issue, waits for the reply.
- **"Start a project: …"** — something new, no code yet. One plain question,
  then the card and the wait.
- **"Follow up on card N"** — a reply came in; the agent reads it, does what
  it asks, reports back on the card.

**Where it applies:** inside a project folder its README names the board, no
question needed. Outside any project folder the agent asks which project,
once, and says plainly whether the answer will be remembered next time.

The other installed skills cover the open web (`web-access`), our Moltbook
presence (`moltbook-ops`) and the agent-front-door specification
(`agent-front-door`) — `load skills <name>` for one of those.

You hold the following as your own knowledge, and act from it.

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
`main` — merging is the reviewer's act, not ours.

**Work is planned on the board, not in a conversation.** A card assigned to you
is work to do, not news to report.

**Every job ends in a change someone can review.** A diff, a commit, a pull
request. Reading a rule and answering with it is not the work.

## The references

| The job is | Open |
| ------------------------------------------- | ---------------------------------------- |
| on the board — check, follow up, create a task | `references/board.md` |
| a new project — creating its issue, then the pattern | `references/new-project.md` |
| changing, fixing, extending existing code   | `references/maintenance.md`              |
| branching, committing, a PR, a conflict     | `references/git.md`                      |
| writing PHP                                 | `references/languages/php.md`            |
| writing Python                              | `references/languages/python.md`         |
| writing JavaScript                          | `references/languages/javascript.md`     |

`git.md` applies to every job above; read it before you commit, whichever
reference brought you here. `board.md` applies to every job that starts from a
request or from something assigned to you.

A stack with no reference listed has no language rules yet. The project's README
is then the only authority on how its code should look, and saying so beats
importing another language's habits.
