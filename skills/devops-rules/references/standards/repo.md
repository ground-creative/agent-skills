# Every repository, any stack

The shape every repository carries before any product code is written. Stack-neutral:
a PHP site, a Python service and a Node tool all get this. The pattern-specific
standards sit beside this file, one per pattern.

## Files

| File | What it is for |
| --- | --- |
| `README.md` | What this is, how to run it, the checks, the git flow, and *Where the work is planned* — the board and the `Project` value |
| `AGENTS.md` | Read `README.md` first, then take the role from `ROLES.md` |
| `CLAUDE.md` | `@AGENTS.md` and nothing else: one source of truth for every agent |
| `ROLES.md` | Who does what in this repository, and what to do when unsure |
| `.gitignore` | Environment files, uploads, runtime data, dependencies, build output |
| `.env.example` | Every runtime key, what it does, what happens when it is blank |

Why each one exists, not as ceremony:

- **README** — the only place that says where work is planned. Without it an agent
  invents a second tracker.
- **ROLES.md** — the file that stops an agent doing someone else's job. It names the
  developer and the devops, and says to ask when unsure.
- **`CLAUDE.md` as a pointer** — two documents that both describe the project drift;
  a pointer cannot.
- **`.env.example`** — what turns an undocumented key into a documented one. A key
  nobody wrote down is discovered by an outage.

## Roles in the repository

`ROLES.md` names at least these two, and says the consequences plainly:

- **Developer** — changes code, works on `dev`, opens pull requests into `dev`,
  tracks nothing outside the board.
- **Devops** — runs what the repository runs on, reviews, merges `dev` into `main`,
  deploys. Not a board participant on the developer's behalf.
- **Unsure which** — ask before starting. Guessing the role is how the wrong work
  gets done in the wrong branch.

## Secrets and configuration

- Secrets and per-environment values in `.env`, documented in `.env.example`, never
  committed.
- Business facts in configuration files the application reads, not typed into code.
- A value has one home. Two copies drift silently and nothing reports it.
- `.gitignore` covers the environment file, the live configuration, runtime data and
  anything uploaded.
- Check before every push that no secret is staged. A secret in history is not
  removed by a later commit.

## Checks

Every repository has executable checks, and the README names the command that runs
them. At minimum a syntax or build check; ideally one per invariant the project
cares about. A check that cannot fail is not a check — prove each one by breaking
something and watching it fail.

How the checks are run before a handover belongs to the developer's workflow, not to
this standard. What belongs here is that they exist and are discoverable from the
README.

## Git

- `dev` is where work lands; `main` is what is released. Never commit to `main`.
- A pull request into `dev` is how a change is proposed.
- Commit messages say why, in one line.
- No work tracking in repository issues: the board is the tracker.
- A release merges `dev` into `main`, then deploys from `main`.

## Dependencies

- A dependency needs a documented reason; the standard library first.
- Pin versions and commit the lockfile.
- Remove what is unused; an unused dependency is an unreviewed attack surface.

## How this file changes

A rule is added when a real failure shows it was needed. When the same mistake
appears twice, the fix belongs here rather than in a card. Keep each rule to what the
developer must do and why — never where files are, which is the README's job.
