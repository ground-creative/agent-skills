# Starting a new project

Before any code exists, the questions decide whether the code is right. This file
is the asking, then the skeleton the answers produce.

The failure this prevents is building something well that should not have been
built that way: a structure invented on the spot, a value typed in two places, a
language chosen because it was first in mind.
## The order of the whole thing

A new project is the one kind of work that always needs a card. The card is
what carries the plan and the approval; see [board.md](board.md) for what a
card is and how it moves.

1. **The repository does not exist yet.** It has to, because the plan lives in
   the repository's issue tracker and the card is an issue in it. Ask who
   creates it and under which account — a repository is owned by a person or
   an organisation, and that is their decision, not yours.
2. **Clone it** once it exists. A new repository has no `dev` branch and no
   README. Both are created in the same first change — see [git.md](git.md).
3. **The README names the board**, under *Where the work is planned*. If it
   does not, ask which board, then write it down once.
4. **Ask the questions** below, one at a time, and write the answers down.
5. **Write the plan.** What the project is for and what it must achieve. Not
   how it will be built — see [board.md](board.md).
6. **Create the card** as an issue in the new repository, with the plan in the
   body, and every column set. `Status: Waiting`, assigned to whoever asked
   for it.
7. **Wait for approval.** The reviewer approves it or asks for changes, and
   says so in the card. Until then, nothing is built.

The repository is created before the plan, because the plan lives in it. The
plan is written before the work, because the work is the expensive part.
## Ask first, in this order

Do not begin until there is an answer to each. An answer you cannot get is itself
an answer — say which question is open and stop.

### 1. What is this, and what does it do?

One paragraph, in the requester's words. What somebody does with it. If the
answer is a list of pages or endpoints without a purpose, the purpose is still
missing.

### 2. What is dynamic?

Which parts change without a developer: articles, prices, availability, opening
hours, testimonials, stock. Everything else is static.

This decides more than anything else on the list — a static page needs no
database, no admin and no cache strategy, and adding them "for later" is how a
small site becomes a maintenance burden.

### 3. What has to be maintained, by whom, and how often?

For each dynamic part: who changes it, and what they would use. That answer picks
where it lives:

| The content is changed by                   | It belongs                                  |
| ------------------------------------------- | ------------------------------------------- |
| someone who will not edit code, without a deploy | a content store or admin screen              |
| a developer, with review                    | a config or content file in the repository   |
| nobody — it is fixed                        | a template or literal, once                  |

A price that a non-developer updates must not live in a source file, however
convenient. That is the rule behind rule 4 in the skill.

### 4. Which parts are multi-language?

Some parts, or everything? Which languages, now and later?

Multi-language decides the shape of the content layer before the first page is
written — whether copy lives in one file per language, how URLs are formed, how a
missing translation behaves. It is expensive to add afterwards and cheap now.

### 5. Which parts are shared knowledge?

Facts that another project also states: an address, a phone number, a company
registration, an opening-hours rule. Each gets one home, and every project reads
it from there. If the same fact exists in two repositories, one of them is wrong
and will stay wrong.

### 6. What must not be invented?

For this project specifically: legal text, prices, licence numbers, medical or
financial claims, translations into a language nobody on the team speaks. Name
them, and name who supplies them. These block a launch; better to know now.

### 7. What does it run on?

The stack. Default to what the project actually needs:

| The thing                                | Start with            |
| ---------------------------------------- | --------------------- |
| mostly fixed pages, some forms           | PHP                   |
| interactive UI, a service, real-time     | JavaScript/Node       |
| scraping, scheduled jobs, data work      | Python                |

Then the language reference in `references/languages/` carries the practice for
it. **If the honest answer is a stack with no reference there, say so** — do not
pick something adjacent because it has rules. A stack without rules is a decision
someone makes deliberately, not one that happens by drift.

### 8. How will anyone know it works?

The commands a person or a CI runs to check it. Name them now; they are hard to
retrofit and easy to skip forever. At minimum: syntax check, and whatever checks
the project's own invariants (locales in step, prices resolve, links alive).

## The skeleton the answers produce

Every project starts with these. Not one is optional, and each has one job.

```
<project>/
├── README.md              what it is, how to run it, where everything lives
├── .gitignore             written BEFORE the first commit
├── .env.example           only if the project has runtime configuration
├── src/ or site/          source
├── docs/                  one file per responsibility, if it needs explaining
└── scripts/               the checks from question 8
```

### `README.md` — the test it has to pass

A README is not done until **someone who has never seen the project can clone it
and run it** from that file alone. That means:

- What it is, in two sentences.
- Requirements: runtime and version, not "PHP" but "PHP 8.1 or newer".
- **How to install dependencies** — the exact command.
- **How to run it locally** — the exact command, and the URL.
- The configuration keys, or a link to where they are listed.
- The checks to run before finishing.
- A map of the project: which directory owns what.
- The rules that are specific to this project and are not obvious.

If a step failed while you were writing it, write down what it looked like and
what fixed it. That sentence saves the next person the same hour.

### `.gitignore` — before the first commit

Written first, so a secret never reaches a commit that has to be rewritten later.
At minimum: environment files, runtime data, uploads, dependency directories that
are reinstalled rather than committed, and build output unless the project
commits it deliberately.

### `.env.example` — only when the project has runtime configuration

A static site has none, and inventing an environment file to look professional
adds a file that lies about the project.

When there is one: every key, with a comment saying what it does and what happens
when it is blank. Empty values. **Never a real secret** — an example file with a
real key is a leak with a reassuring name.

State in the README which values are needed for the app to start at all, and
which are optional features that stay off when blank.

### `scripts/` — the checks from question 8

Each check answers one question and fails loudly. A check nobody runs is worse
than no check, because it suggests a guarantee that does not exist — so the README
names the commands and CI runs them.

## Dependencies

- Every dependency is declared in the project's manifest, with a lockfile
  committed. "Install this one by hand" is not a dependency, it is a future
  failure.
- The README states the minimum runtime version, and the manifest agrees with it.
- A dependency that is vendored into the repository instead of installed is
  ignored by git and installed by a documented command. Committing a vendored
  library and also declaring it is two sources of truth for its version.
- Adding a dependency is a decision. If the standard library or an existing
  dependency does it, use that.

## When the answers contradict each other

They will. "Everything must be editable by the client" and "no admin panel, we
have no budget" cannot both hold. That is not a thing to resolve by picking one
quietly — say which two answers conflict and ask which one wins.

## Never

- Start writing code before question 1 has an answer.
- Choose a stack because it is familiar when the answers point elsewhere.
- Add a database, an admin, or a cache to a project that has no dynamic content.
- Create `.env.example` for a project with nothing to configure.
- Write the README last, from memory, describing what you built rather than what
  is there.
- Commit the first change without a `.gitignore`.
- Put a real secret in `.env.example`.
