# Every repository, any stack

The shape every repository carries. Stack-neutral: a PHP site, a Python service and a
Node tool all get this. The pattern-specific standards sit beside this file, one per
pattern.

## This applies to every repository, not just new ones

A new repository is born with these files. An existing one gets them too — a
repository without them is not exempt, it is unfinished.

Retrofit order, because a repository in use cannot be rewritten in one commit:

1. **`AGENTS.md`** first — the entry point, with the board declared in it. That one
   block stops an agent inventing a second tracker. See the spec below; this is the
   file most often left as a one-liner.
2. **`ROLES.md`** — who does what here, by skill. Even if the answer is "one person
   does everything", say so; the next agent needs to know.
3. **`README.md`** — what the project is and how to run it, with no _Where the work is
   planned_ section: the board is not a README fact and does not belong in it.
4. **`CLAUDE.md`** — the pointer. One line, `@AGENTS.md`.
5. **`.gitignore`** and **`.env.example`** — check, do not assume. An environment
   file that was never committed is still a key nobody documented.
6. **`docs/GUIDELINES.md`** — the pattern standard copied verbatim: for a
   server-rendered site, [site.md](site.md) as the file's content. Add one short
   `## This repository` section only where this repository differs. Never write a
   standard of your own and never copy one from another repository — universal rules
   have one home, this skill, and the copy in the repo must be the same file.

Add each in its own commit with the reason. A retrofit that arrives as one giant
commit cannot be reviewed, and an unreviewed standard is a document nobody follows.

## Files

| File                 | What it is for                                                                                                                    |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `AGENTS.md`          | The entry point, and **the only home of the board**: the URL and the `Project` value, the branches, the checks, what not to touch |
| `ROLES.md`           | Who does what here, by skill — and no board link                                                                                  |
| `README.md`          | What this is, how to run it, the checks, the directory map. No agent instructions                                                 |
| `CLAUDE.md`          | `@AGENTS.md` and nothing else: one source of truth for every agent                                                                |
| `.gitignore`         | Environment files, uploads, runtime data, dependencies, build output                                                              |
| `.env.example`       | Every runtime key, what it does, what happens when it is blank                                                                    |
| `docs/GUIDELINES.md` | The pattern standard ([site.md](site.md) for a site), copied verbatim, plus `## This repository` where it differs                 |

## docs/GUIDELINES.md — the copy, not a new standard

The pattern standard in this skill is the one home of every-site rules; the repo keeps
a copy so the developer can read the rules beside the code. That makes it a copy, and
a copy is not edited to taste:

- **Copy the pattern file** — `cp` it to `docs/GUIDELINES.md`. No rewrite, no
  reordering, no summary.
- **`## This repository`** at the end holds only what this repo does differently:
  names of the directories that hold views, text and data, the escaping helper, the
  config file, the checks. Ten lines, not a new rule book.
- **Not the README.** The stack, the directory tree, how to run it, the check
  commands: the README owns the _where_.
- **Not another repository.** Another repo's guidelines are not the source and not a
  model. The source is this skill's pattern file.
- When the pattern file changes, the repo copy is updated from it.

## AGENTS.md — the entry point, not a signpost

`AGENTS.md` is what an agent reads when it lands in the repository knowing nothing. A
one-line pointer to `ROLES.md` wastes it: the agent then reads three other files and
still has to guess.

Write it for a competent stranger. Leave out what does not apply; do not pad it with
what the README says better.

**What goes in:**

- **What this repository is** — one or two sentences. Not the marketing description:
  what a person changing code needs to know it is.
- **Read first** — the order: `ROLES.md`, then the document owning the part being
  changed. Point, do not copy.
- **Which role you are** — and the consequence of getting it wrong. "Changing code?
  You are the developer: load the developer rules, work on `dev`, never track work in
  issues."
- **Where work is planned** — the board URL and the `Project` value, or an explicit
  boardless declaration, in a block of its own. State that board-backed issues are cards
  and unlinked standalone issues are not a second tracker. This is the only place in the
  repository that names a board; a second copy in the README or `ROLES.md` is a defect,
  because the two drift and nobody notices. An agent that has only read `AGENTS.md` must
  know that before it opens an issue.
- **The rules that are easy to break** — the three or four invariants of _this_
  repository: where secrets live, what must never be committed, which branch you
  write, what must be regenerated after a change, which directory is generated and
  must not be hand-edited.
- **The commands a person actually runs** — the checks, running it locally, building
  if there is a build. Exact strings, copy-pasteable.
- **What not to touch** — generated files, vendored dependencies, and the standard
  document itself, which is a reviewed change rather than an incidental edit.
- **What is surprising here** — the local quirk that costs an hour: a generated
  directory committed on purpose, two places a list must agree, a service that needs
  a restart, a test that only passes one way. This section is worth more than the rest
  and is the one everyone forgets.
- **Where the standard lives** — the file that says how code here must be written,
  and what to do when a change is not covered by it.

**What does not go in:**

- The file tree — the README has it.
- Rules duplicated from the standard: a copy drifts, a pointer does not.
- Machine-specific paths or commands. Those belong to the deployment, not the
  repository.
- Anything that will be false in a month — dates, counts, status, "currently
  migrating to…". Those belong on the board.

**Size:** a page. If it needs more, the detail belongs in the document it points to.

## Merge guidelines — what must be checked before a PR merges

Every repository declares what must be true before a pull request can merge. These are
the repo's own merge guidelines, and they live in `AGENTS.md` under "The rules that are
easy to break" or in a dedicated `docs/MERGE-GUIDELINES.md` referenced from `AGENTS.md`.

**The template.** Copy this into the repository and adapt it:

```markdown
## Merge guidelines

A pull request may merge only when all of these hold:

1. **Scope.** The diff contains only what the card asked for. Anything outside
   scope goes back.
2. **Checks.** The repository's own checks pass on this commit. Run them, read
   the output, do not assume.
3. **Standards.** The change matches `docs/GUIDELINES.md`. Cite the rule it
   breaks if it does not.
4. **Behaviour.** Verified where it will run, in every locale the product
   publishes. Not on a local server, not on a colleague's machine.
5. **Documentation.** Any new config key, route, helper or workflow is documented
   in the same change.
6. **No secrets.** No credentials, keys or personal data in the diff.
7. **Board.** The card is answered and the status reflects whose turn it is.

If any of these does not hold, the PR does not merge. Return the specific fault
to the developer.
```

Adapt the list to what this repository actually needs. Add repo-specific checks
where they matter: a generated bundle must be rebuilt, a locale file must have
matching keys in every language, a config change must be reflected in `.env.example`.

**Where it lives.** `AGENTS.md` under "The rules that are easy to break" is the
default home. If the list is long, put it in `docs/MERGE-GUIDELINES.md` and point to
it from `AGENTS.md`. One home, not both.

**Who maintains it.** Devops. The developer proposes changes to it as a card and a
pull request; devops reviews and merges.

## Commit and push guidelines — what must be true before code lands

Every repository declares what must be true before a commit or push lands on a branch.
These are the repo's own commit/push guidelines, separate from merge guidelines. They
live in `docs/COMMIT-GUIDELINES.md` or as a section in `docs/DEVELOPMENT.md`.

**The template.** Copy this into the repository and adapt it:

```markdown
## Commit and push guidelines

A commit or push may land on a branch only when all of these hold:

1. **Lint.** The code lints clean in the serving runtime. Run the linter, read
   the output.
2. **Checks.** The repository's own checks pass locally. Not "they passed on my
   machine" — run them here.
3. **Scope.** The change contains only what the task asked for. No drive-by edits.
4. **Documentation.** Any new config key, route, helper or workflow is documented
   in the same commit.
5. **No secrets.** No credentials, keys or personal data in the diff.
6. **Generated files.** If the repo has generated files, they are regenerated,
   not hand-edited.
7. **Branch.** The commit lands on the working branch, never on `main` directly.

If any of these does not hold, the commit does not land. Fix it first.
```

Adapt the list to what this repository actually needs. Add repo-specific checks
where they matter: a locale file must have matching keys in every language, a
config change must be reflected in `.env.example`, a generated bundle must be rebuilt.

**Where it lives.** `docs/COMMIT-GUIDELINES.md` is the default home. If the repo
has `docs/DEVELOPMENT.md`, it can be a section there instead. One home, not both.

**Who maintains it.** Devops. The developer proposes changes to it as a card and a
pull request; devops reviews and merges.

## ROLES.md — who does what, and the consequence

The file that decides the role, by the skills the agent has. **A template to add if not
present** — copy it as a starting point, then customize it for this repository. Roles
can differ per repo; a one-person project and a team project have different needs.

```markdown
# Roles

Which job you have is decided by which skill you carry, not by taste.

| You have       | You are       | You do                                                                                                                  |
| -------------- | ------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `dev-rules`    | **Developer** | Change code on `dev` (direct commit for ordinary work, branch PR into `dev` when review is needed), answer on the card. |
| `devops-rules` | **Devops**    | Review, merge, deploy, verify, run the board. Never author product code.                                                |

## Both skills loaded

Ask which job this is, then remove the other skill. One task, one role — a session
with both is a session that will do the wrong one of them.

## No skill loaded

Say so and ask for the one that fits the job. Do not start work without it: the board,
the branches and the review all depend on knowing which side you are on.

## Before you start

When `AGENTS.md` declares a board, your role needs board access. Follow [board.md](../board.md)
to verify identity and authorization, then prove it with one write — a status, not a read.
For credential recovery, follow [secrets.md](../secrets.md). An explicitly boardless project
uses commits and operator reports instead.

If board-backed work cannot be written to the board, **no board-dependent work moves
forward**. The card is the only record of that work: without it nothing says who owns it
or what happens next. Fix access first — the board and secret procedures, then your
operator. Report the block to your operator and on the relevant card when accessible;
never create a standalone issue for it.

Check your skill is current before you start. An old skill is an old instruction.

## Read next

`AGENTS.md` in this repository says where the board is, which branch you write, and
where the standard for a change lives. Read it before your first change.
```

Nothing else. **No board link** — the board is declared in `AGENTS.md`. `ROLES.md` is
identical in every repository, which is what makes it copy-paste; a board line would
make it the one file that has to be edited per project, and the second place the board
is written.

**Why the access block is in the repository as well as in the skill.** Every session
reads this file; the skill is the thing that goes stale. A session that has opened
`ROLES.md` has already been told, in the repo's own words, that it cannot start without
the board — so the rule survives an agent running an old skill.

The reasons this is written as a table of skills and not of people:

- An agent knows what it has loaded. It does not know what a title means.
- One file serves every repository, so there is one place to change when the skills
  change.
- "Both loaded, ask and remove one" is the rule that prevents the agent deciding it is
  both the author and the reviewer of the same change.
- "None loaded, ask" is the rule that prevents work starting with no board and no
  branch discipline.

On board-backed projects, both roles read the board. The developer reads their own cards
and answers on them; devops reads every card, reviews, merges and records operational
completion. Neither role works from memory. Boardless projects use commits and reports.

## CLAUDE.md — a pointer, never a copy

```
@AGENTS.md
```

That is the whole file. Two documents describing the same repository drift apart, and
nothing tells you when they did. One entry point, imported.

## README.md — what a person needs to start

Write it for someone who has never seen the repository. From this file alone they must
be able to understand, clone, install, configure, run and verify the project. Use the
following order. Combine headings in a small project; omit only the optional subjects
that genuinely do not apply, never a step in the normal setup path.

1. **What this is** — the purpose in two sentences, why it is useful and who it is for.
   Add important limitations only when they affect that reader's decision to use it.
2. **Requirements** — supported platforms, runtime and tool versions, and external
   services the reader must install or be able to reach. Point to dependency manifests;
   do not reproduce their complete contents.
3. **Installation** — numbered steps from cloning through dependency installation. Give
   exact, copy-pasteable commands and the directory from which to run them. Explain every
   non-obvious step and include a command or observable result that proves installation
   succeeded. Present one normal path first; put platform variants or advanced installs
   after it or in linked documentation.
4. **Configuration**, when runtime configuration exists — show how to create the local
   environment file from `.env.example`, including its filename and location. Explain
   which values the reader must obtain or choose locally, how the application loads the
   file, and whether a restart is needed. Point to `.env.example` for every key's purpose
   and blank behaviour instead of maintaining a second key table. Never provide a real
   secret or ask the reader to paste one into chat or an issue.
5. **Run and quick start** — the exact start command and the URL, output or other result
   the reader should see. For a library, API or CLI, add the smallest useful working
   example. Explain how to stop or restart the local application where that is not
   obvious.
6. **Checks and tests** — the exact commands for the complete check suite and, where
   useful, individual tests, syntax checks, linting and builds. State required services,
   fixtures or configuration. A badge is not a substitute for a local command. Detailed
   test matrices, coverage policy and debugging procedures belong in linked documentation.
7. **Development** — the normal local workflow, development mode and how to verify a
   change. State which branch receives work and what `main` means here. Link detailed
   contribution instructions; do not copy their policy into the README.
8. **Directory map** — what owns application code, tests, scripts, configuration and
   documentation. Identify generated or vendored directories that must not be edited.
9. **Common operations**, when needed — migrations, asset builds, imports, generated
   files, caches or scheduled tasks. Include the routine command; link a runbook for a
   long or risky procedure.
10. **Documentation and support** — what to read next, linking `AGENTS.md` and the
    standard. Link user, architecture, deployment, troubleshooting and contribution
    documentation where those exist. Say where to get help, report bugs and privately
    report a vulnerability.
11. **License and project information** — the license, and maintainers or support status
    where useful. Link the changelog rather than copying release history.

Keep one working setup and verification path in the README even when a documentation
site exists. Move exhaustive usage or API references, advanced configuration, detailed
contributor and testing guides, design decisions, deployment and release procedures, and
long FAQs into their own documents. Link them; never maintain two copies.

Every command must name something the repository actually provides. Verify documented
setup and check commands when changing them, and update the README in the same change as
a new requirement, configuration key, command or required step. Do not document planned
behaviour as though it works.

**Not** the board, role assignments or agent instructions. Work is planned by agents, so
its location is declared in `AGENTS.md`. Temporary status, task lists and migration notes
also do not belong here.

## Why each one exists, not as ceremony

- **AGENTS.md** — the only place that says where work is planned. Without it an agent
  invents a second tracker. It is also the difference between an agent that starts
  correctly and one that reads four files and still guesses.
- **ROLES.md** — the file that stops an agent doing someone else's job. Same file
  everywhere, so it is copied rather than written.
- **README** — what a person needs to clone and run the project. Agents get their
  instructions from `AGENTS.md`.
- **`CLAUDE.md` as a pointer** — two documents that both describe the project drift; a
  pointer cannot.
- **`.env.example`** — what turns an undocumented key into a documented one. A key
  nobody wrote down is discovered by an outage.

## The retrofit check

Run this against any repository, new or old, and record the date:

| Present                                                                   | If missing                                           |
| ------------------------------------------------------------------------- | ---------------------------------------------------- |
| `AGENTS.md` with a board or explicit boardless declaration and the quirks | build it from the list above                         |
| `ROLES.md` naming the roles, with no board line                           | write it, including "one person does all"            |
| README with no agent instructions                                         | move any board or role text into `AGENTS.md`         |
| `CLAUDE.md` exactly `@AGENTS.md`                                          | replace whatever is there                            |
| `.gitignore` covering env, data, uploads, build output                    | fix before the next commit                           |
| `.env.example` matching the keys the code reads                           | derive it from the code                              |
| `docs/GUIDELINES.md` copied from the pattern standard and its checks      | copy [site.md](site.md) in; add `## This repository` |

A repository missing more than two of these needs a dedicated standards change. On a
board-backed project that is its own card; on a boardless project it is a separately
reviewed change, not part of unrelated work.
