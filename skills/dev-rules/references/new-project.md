# Starting a new project

A new project differs from a task in exactly one way: **there is no repository
and no pattern yet**, so before the card is even placed you have to know which
pattern the thing follows. The card itself carries **`Project: new
project`** — it is a request to start something, not a change to something
that exists — and once the reply arrives it turns into as many concrete cards
as the work needs in the repository it lands in. Everything else about
starting it is the same job as any task — ask what is needed in plain words,
open the card, wait for the reply. See [board.md](board.md).

The card goes where the work will land: **a new project has no repository, and
GitHub cannot hold an issue without one — so the new-project card is a draft
item on the board.** You never create a repository yourself to un-draft it;
the flow, and what happens after the reply, is in
[board.md](board.md), *When there is no repository*.

## The one question, before the task

New projects need a **pattern** — a shape the agent copies rather than invents.
Two things to find out, and the agent finds the second mostly by itself:

1. **What is this, in the requester's words?** One sentence of what somebody
   does with it. That is the only thing you ask.
2. **What should it be patterned on?** Deduced, in this order, and only asked
   about when nothing fits:
   - an existing project of ours that already does something like it — copy
     its shape, its stack, its README structure;
   - otherwise the closest fit by what the thing is (table below), confirmed
     with the user in one plain question: *"mostly pages and forms, like the
     X project — is that right?"*

| The thing is mostly                          | Pattern          |
| -------------------------------------------- | ---------------- |
| pages, forms, content a browser reads        | PHP server site  |
| interactive UI, a service, real-time         | JavaScript/Node  |
| scraping, scheduled jobs, data work          | Python           |

If the honest answer is a stack with no reference in `references/languages/`,
say so rather than picking something adjacent because it has rules.

**One thing worth asking before deciding**: does the requester already have a
project in mind that this should resemble — "like the [name] site"? A
non-technical requester often has a reference in their head and no way to say
so unprompted. One plain question, and the pattern picks itself.

## The questions that follow the reply

The requester's reply on the card is the instruction, and it means work can
begin once the repository exists. Only then — never before — do you ask what
the work itself still needs, one plain question at a time. The ones that
matter for a new project:

- **What changes by itself?** Articles, prices, availability — anything someone
  updates without a developer. Static needs no database and no admin; adding
  them "for later" is how a small site becomes a maintenance burden.
- **Who would update it?** Someone who will not edit code → a content store or
  admin screen; a developer with review → a file in the repository; nobody →
  fixed in the template.
- **Which languages, now or later?** Cheap to shape now, expensive to add
  afterwards.
- **What must not be invented?** Legal text, prices, licence numbers,
  translations nobody on the team speaks — name them and name who supplies
  them. These block a launch.

Everything else — the stack, the directory layout, the checks — is deduced from
the pattern and written down by the agent, not asked of the requester.

## The skeleton every pattern produces

Whatever the pattern, a project starts with these. Each has one job; not one is
optional.

```
<project>/
├── README.md              what it is, how to run it, where everything lives
├── .gitignore             written BEFORE the first commit
├── .env.example           only if the project has runtime configuration
├── src/ or site/          source
├── docs/                  one file per responsibility, if it needs explaining
└── scripts/               the checks
```

### `README.md` — the test it has to pass

Someone who has never seen the project can clone it and run it from this file
alone: what it is in two sentences, the runtime and version, the exact install
and run commands, the configuration keys, the checks, a map of which directory
owns what, and the rules specific to this project. It also carries the board
section from [board.md](board.md) — the board link and the project value — so
every future card knows where work is planned.

If a setup step failed while you were writing it, write down what it looked
like and what fixed it. That sentence saves the next person the same hour.

### `.gitignore` — before the first commit

Environment files, runtime data, uploads, dependency directories, build output
unless committed deliberately. Written first, so a secret never reaches a
commit that has to be rewritten later.

### `.env.example` — only when there is runtime configuration

A static site has none; inventing one adds a file that lies about the project.
When there is one: every key, with what it does and what happens when blank.
Empty values — **never a real secret**.

### `scripts/` — the checks

At minimum a syntax check for the language, plus whatever proves the project's
own invariants (locales in step, links alive). Each check fails loudly; the
README names the commands.

## Dependencies

- Declared in the project's manifest, with a lockfile committed. "Install this
  one by hand" is not a dependency, it is a future failure.
- Nothing vendored **and** declared — that is two sources of truth for the
  version.
- Adding a dependency is a decision. If the standard library or an existing
  dependency does it, use that.

## When answers contradict

They will — "everything editable by the client" and "no admin panel" cannot
both hold. Say which two answers conflict and ask which one wins. Never pick
quietly.

## Never

- Start writing code before the reply on the card arrives.
- Ask the requester a technical question — deduce it from the pattern.
- Invent a structure when an existing project already has one that fits.
- Add a database, an admin, or a cache to a project with no dynamic content.
- Create `.env.example` for a project with nothing to configure.
- Write the README last, from memory.
- Commit the first change without a `.gitignore`.
- Put a real secret in `.env.example`.
