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
| a new project — the questions, then the pattern | `references/new-project.md` |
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
