# Every repository, any stack

The shape every repository carries. Stack-neutral: a PHP site, a Python service and a
Node tool all get this. The pattern-specific standards sit beside this file, one per
pattern.

## This applies to every repository, not just new ones

A new repository is born with these files. An existing one gets them too — a
repository without them is not exempt, it is unfinished.

Retrofit order, because a repository in use cannot be rewritten in one commit:

1. **`README.md`** first — if it has no *Where the work is planned* section, add it.
   That one section stops an agent inventing a second tracker.
2. **`ROLES.md`** — who does what here. Even if the answer is "one person does
   everything", say so; the next agent needs to know.
3. **`AGENTS.md`** — the entry point, built from the repository's reality. See the
   spec below; this is the file most often left as a one-liner.
4. **`CLAUDE.md`** — the pointer. One line, `@AGENTS.md`.
5. **`.gitignore`** and **`.env.example`** — check, do not assume. An environment
   file that was never committed is still a key nobody documented.
6. **`docs/GUIDELINES.md`** or its equivalent — the standard the code is held to.
   Write it from what the code already does where that is right, and from what it
   should do where it is not.

Add each in its own commit with the reason. A retrofit that arrives as one giant
commit cannot be reviewed, and an unreviewed standard is a document nobody follows.

## Files

| File | What it is for |
| --- | --- |
| `README.md` | What this is, how to run it, the checks, the git flow, and *Where the work is planned* — the board and the `Project` value |
| `AGENTS.md` | The entry point: what an agent must know before touching this repository |
| `CLAUDE.md` | `@AGENTS.md` and nothing else: one source of truth for every agent |
| `ROLES.md` | Who does what here, and what to do when unsure |
| `.gitignore` | Environment files, uploads, runtime data, dependencies, build output |
| `.env.example` | Every runtime key, what it does, what happens when it is blank |

## AGENTS.md — the entry point, not a signpost

`AGENTS.md` is what an agent reads when it lands in the repository knowing nothing. A
one-line pointer to `ROLES.md` wastes it: the agent then reads three other files and
still has to guess.

Write it for a competent stranger. Leave out what does not apply; do not pad it with
what the README says better.

**What goes in:**

- **What this repository is** — one or two sentences. Not the marketing description:
  what a person changing code needs to know it is.
- **Read first** — the order: `README.md`, then `ROLES.md`, then the document owning
  the part being changed. Point, do not copy.
- **Which role you are** — and the consequence of getting it wrong. "Changing code?
  You are the developer: load the developer rules, work on `dev`, never track work in
  issues."
- **Where work is planned** — the board and the project value, or explicitly "no
  board here; the README says how work is tracked".
- **The rules that are easy to break** — the three or four invariants of *this*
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

## ROLES.md — who does what, and the consequence

The file that decides the role, by the skills the agent has. It is the same file in
every repository; only the board line differs. This is the whole mechanism — nothing
else has to detect a role:

```markdown
# Roles

Which job you have is decided by which skill you carry, not by taste.

| You have | You are | You do |
| --- | --- | --- |
| `dev-rules` | **Developer** | Change code on `dev`, open pull requests into `dev`, answer on the card. |
| `devops-rules` | **Devops** | Review, merge, deploy, verify, run the board. Never author product code. |

## Both skills loaded

Ask which job this is, then remove the other skill. One task, one role — a session
with both is a session that will do the wrong one of them.

## No skill loaded

Say so and ask for the one that fits the job. Do not start work without it: the board,
the branches and the review all depend on knowing which side you are on.

## The board

Both roles use the same board. Read your own cards through it, and report through it.

Board: <board URL>
Project: `<Project value>`
```

The reasons this is written as a table of skills and not of people:

- An agent knows what it has loaded. It does not know what a title means.
- One file serves every repository, so there is one place to change when the skills
  change.
- "Both loaded, ask and remove one" is the rule that prevents the agent deciding it is
  both the author and the reviewer of the same change.
- "None loaded, ask" is the rule that prevents work starting with no board and no
  branch discipline.

Both roles read the board. The developer reads their own cards and answers on them;
devops reads every card, reviews, merges and closes. Neither role works from memory.
## CLAUDE.md — a pointer, never a copy

```
@AGENTS.md
```

That is the whole file. Two documents describing the same repository drift apart, and
nothing tells you when they did. One entry point, imported.

## README.md — what a person needs to start

- What the project is, in two sentences.
- How to run it, with versions and dependencies.
- The checks, named as commands.
- The directory map: what owns what.
- The git flow: which branch work lands on, what `main` means here.
- **Where the work is planned** — the board and the `Project` value, or the
  alternative if this repository is not on the board.
- What to read next, linking the standard and the pattern documents.

Written so someone who has never seen the repository can clone and run it from this
file alone.

## Why each one exists, not as ceremony

- **README** — the only place that says where work is planned. Without it an agent
  invents a second tracker.
- **AGENTS.md** — the difference between an agent that starts correctly and one that
  reads four files and still guesses. The quirks section is the part that saves the
  hour.
- **ROLES.md** — the file that stops an agent doing someone else's job.
- **`CLAUDE.md` as a pointer** — two documents that both describe the project drift; a
  pointer cannot.
- **`.env.example`** — what turns an undocumented key into a documented one. A key
  nobody wrote down is discovered by an outage.

## The retrofit check

Run this against any repository, new or old, and record the date:

| Present | If missing |
| --- | --- |
| README with *Where the work is planned* | add the section first |
| `ROLES.md` naming the roles | write it, including "one person does all" |
| `AGENTS.md` longer than a pointer, with the quirks | build it from the list above |
| `CLAUDE.md` exactly `@AGENTS.md` | replace whatever is there |
| `.gitignore` covering env, data, uploads, build output | fix before the next commit |
| `.env.example` matching the keys the code reads | derive it from the code |
| the standard document and the checks it names | write it from what the code does |

A repository missing more than two of these gets a card of its own; it cannot be
retrofitted inside an unrelated change.
