---
name: dev-rules
description: Rules for building and changing code in our projects — where files belong, how configuration and secrets are handled, how dependencies are declared, the git workflow (work on dev, never push main), and the per-language practice to follow. Use when starting a new project, adding or changing code in an existing one, creating a branch, committing, opening a pull request, resolving a merge conflict, or deciding where a value, a config key, a secret, a price or a piece of content belongs.
---

# Dev rules

How a change gets made in our projects. This skill carries the constraints, not a
tutorial: what a change must satisfy before it is finished, and what has to be true
of the repository it lands in.

## What this is for

The code here runs real websites and services with real users. Every rule below
exists so that what reaches them is correct, maintainable, and safe to change
later: structure a stranger can follow, values that live in one place, no invented
facts, and nothing reaching production unreviewed.

Where a rule feels inconvenient, that inconvenience is the price of one of those
four. Say so if it blocks the work — do not route around it.

## When this applies

- Writing or changing code in any project here.
- Starting a project, or deciding its structure before there is code.
- Committing, branching, opening a pull request, or facing a merge conflict.
- Deciding where a value, a config key, a secret or a piece of content belongs.

Near-misses, where this skill is not the answer:

- **Operating production** — deploying, servers, DNS, certificates, mail. Out of
  scope here; report what you need instead of doing it.
- **A tool's own usage** — how a library or API works is its documentation's job.
- **The task itself** — what to build arrives in the request. This skill says how
  it must be built, not what.

## The rules

**1. Work on `dev`. Never commit to `main`, never push `main`.** All work reaches
`main` through a pull request that someone else merges. If a push to `main` is
accepted, it is still a mistake. Details in [git.md](references/git.md).

**2. Read the project's README before changing anything.** Then the document it
links for the area you are touching. The project owns its own conventions; this
skill owns how work is done. If a project has no README explaining its structure,
raise that before adding code to it.

**3. Do not invent.** Facts, prices, legal text, translations, company details,
API behaviour, "it should work like this" — all of it. If the information is not
in the repository and not in these rules, ask. An invented fact is worse than a
gap, because the gap is visible.

**4. One value, one place.** Before typing a literal — a price, a rate, a phone
number, a threshold, a hostname, a limit — check whether it already exists. If it
does, read it from there. If it does not, give it one home and read it from there.
A second copy is a promise that the two will disagree later, with nothing to warn
you when they do.

**5. A change is not finished until its documentation is true.** If the structure,
a config key, a route, a helper, a component or a required step changed, the
document that owns it changes in the same commit. Implementation and documentation
disagreeing means the work is incomplete, not partially done.

## Which reference to open

The request picks the reference. Open one, not all of them.

| The work is                                        | Open                                                      |
| -------------------------------------------------- | --------------------------------------------------------- |
| starting something that has no code yet            | [new-project.md](references/new-project.md)              |
| changing, fixing or extending existing code        | [maintenance.md](references/maintenance.md)              |
| branching, committing, opening a PR, a conflict    | [git.md](references/git.md)                              |
| writing PHP                                        | [php.md](references/languages/php.md)                    |
| writing Python                                     | [python.md](references/languages/python.md)              |
| writing JavaScript                                 | [javascript.md](references/languages/javascript.md)      |

`git.md` is the exception to "open one": a commit is part of both other jobs, so
read it before you commit even when the work came from another reference.

**A project whose stack is not listed has no language rules yet.** Its README is
then the only authority on how the code should look — say that no language
reference exists rather than inventing one from another language's habits.

## How to check your own work

Before you say a change is done:

1. Read back your own diff. Does every changed line belong to this task?
2. Did you change anything you did not mean to — formatting, unrelated files,
   generated output?
3. Run whatever the project uses to check itself, narrowest first. The README or
   `scripts/` names them. A passing command is verification; "works on my
   machine" is not.
4. Is a value in the diff that also exists elsewhere? Fix that before committing.
5. Did the thing you changed have a document describing it? Update it.

## Never

- Commit or push to `main`.
- Invent a fact, a price, a translation, or the behaviour of an API you have not
  read.
- Commit a secret: `.env`, `config.php` with credentials, a key, a token, a
  password, a connection string. If one is already committed, say so — do not
  quietly remove it, because it is in the history either way.
- Duplicate a value rather than reading it from its home.
- Restructure working code to make your change easier. Make the smallest change
  that does the job.
- Bundle an unrelated fix into a change. Finish, then raise it separately.
- Describe what you would do instead of doing it. A summary of the rules in this
  skill is not a completed task.
- Guess at a merge conflict in code you did not write. Follow
  [git.md](references/git.md).
