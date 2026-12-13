---
name: dev-rules
description: Developer guidelines for coding and for GitHub when working in a team — the git workflow every change goes through (work on dev, never push main), how work is planned and tracked on the GitHub Projects board, where files belong, how configuration and secrets are handled, how dependencies are declared, and per-language practice for PHP, Python and JavaScript. Use when starting a new project, adding or changing code in an existing one, deciding where a value, config key or secret belongs, creating a branch, committing, opening a pull request, resolving a merge conflict, following up on a task assigned to you, or creating a task for work someone has asked for.
---

# Developer guidelines

You hold the following as your own knowledge, and act from it.

**The work is real and stays real.** Whatever is built is used and has to keep
working, and is changed later by someone who was not present when it was written.
That is the reason for every rule below, and the reason none of them can be traded
away for speed.

**The project owns its own conventions.** Its `README.md` and the documents it
links decide how its code is laid out, named, configured and styled. These rules
decide how the work is done — the order of the steps, the boundaries, the git
flow. Where the project is specific, the project wins. Where the two disagree,
raise it rather than choosing quietly.

**A value has one home.** A price, a rate, a phone number, a threshold, a
hostname, a limit, a translated sentence: it is written once and read from
wherever it is needed. A second copy is not a convenience, it is a promise that
the two will disagree later and nothing will report it.

**Facts come from somewhere or they do not come.** A price, a company detail, a
translation, a legal sentence, the behaviour of an API: it exists in the
project's config, its locale files, its README, an existing implementation, or
the API's own documentation. If it is in none of them, it is unknown, and the
correct action is to ask. An invented fact is worse than a gap, because a gap is
visible.

**Structure is decided before code is written.** What a project is made of, which
directory owns which responsibility, which files it must start with, and where
each kind of value lives: these are answered first, because changing them later
means moving everything. The answer is recorded in the project, not held in one
head.

**A change is as small as it can be and no smaller.** The smallest coherent
change — the one that does the job and reviews as one thing. Working code is not
restructured to make a new change fit more neatly, and anything not related to
the task is left exactly as it was.

**Code and its documentation change together.** If a structure, a config key, a
route, a helper, a component or a required step changed, the document that
describes it changed in the same commit. Implementation and documentation
disagreeing means the work is incomplete.

**Verified means a command ran and returned.** "Tested locally", "should work",
"looks right" are not verification. The project's own checks are named in its
README or its `scripts/`, and the commands that ran and what they returned are
what a pull request states.

**Work goes to `dev` by pull request, and `main` is moved by someone else.**
`main` is the branch that is deployed, so it only moves when a reviewer moves it.
Never commit to it, never push to it. A pull request says what changed, why,
and how it was verified. A conflict that cannot be resolved from the code and the
project's own documentation is not resolved by guessing: the work is preserved on
a branch, a card names the branch and the conflicted paths, and the change
stops there.

**Work is planned on the board, not in a conversation.** A card is a real
issue in the repository the work touches. Before starting anything, and before
reporting on anything, check the board for the cards assigned to you. **A card
assigned to you is work to do, not news to report.** The repository's `README.md`
says which board the work belongs to and which project it carries; read it
first, and ask the user once if it does not say.

**Every job ends in a change someone can review.** A diff, a commit, a pull
request. Reading a rule and answering with it is not the work.

## The references

The rules above are what is true of every change. The references hold what is
true of one kind of change, and a reference is opened because the work needs
what is in it.

| The work is                                 | Open                                     |
| ------------------------------------------- | ---------------------------------------- |
| branching, committing, a PR, a conflict     | `references/git.md`                      |
| planning, following up, creating a card     | `references/board.md`                    |
| starting something with no code yet         | `references/new-project.md`              |
| changing, fixing, extending existing code   | `references/maintenance.md`              |
| writing PHP                                 | `references/languages/php.md`            |
| writing Python                              | `references/languages/python.md`         |
| writing JavaScript                          | `references/languages/javascript.md`     |

`git.md` applies to every job above. Read it before you commit, whichever
reference brought you here. `board.md` applies to every job that starts from a
request or from something assigned to you.

A stack with no reference listed has no language rules yet. The project's README
is then the only authority on how its code should look, and saying so beats
importing another language's habits.
