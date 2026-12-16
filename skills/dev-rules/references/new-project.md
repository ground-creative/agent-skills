# Starting a new project

A new project has no repository yet. Its card is a draft item on the board,
`Project: New Project`, as in [board.md](board.md). Never create the
repository yourself — the reviewer creates it and converts the draft into an
item backed by that repository. You then work the cards assigned to you at
`Todo` and `Requires followup`.

## Before the card

1. Ask one plain question: what is this, in one sentence?
2. Choose the pattern, in this order:
   1. An existing project that already does something like it — copy its
      shape, stack and README structure.
   2. The closest fit below. Confirm it with the user in one question:
      "mostly pages and forms, like the X project — is that right?"

| The thing is mostly | Pattern |
| --- | --- |
| pages, forms, content a browser reads | PHP server site |
| interactive UI, a service, real-time | JavaScript/Node |
| scraping, scheduled jobs, data work | Python |

3. Ask whether the user has a site in mind it should resemble.
4. No fit in `references/languages/`: say so. Do not pick an adjacent stack.

## After the reply, once the repository exists

Ask one question at a time:

1. What changes by itself — articles, prices, availability? Nothing: no
   database and no admin.
2. Who updates it? Not a developer: a content store or admin screen. A
   developer with review: a file in the repository. Nobody: fixed in the
   template.
3. Which languages, now or later?
4. What must not be invented — legal text, prices, licence numbers,
   translations? Name who supplies each.

Two answers that contradict: name both and ask which wins.

## Build

```
<project>/
├── README.md
├── .gitignore
├── .env.example       only with runtime configuration
├── src/ or site/
├── docs/              one file per responsibility, if needed
└── scripts/           the checks
```

1. Write `.gitignore` first: environment files, runtime data, uploads,
   dependency directories, build output not committed on purpose.
2. Write `README.md`: what it is in two sentences; runtime and version;
   install and run commands; configuration keys; the checks; which directory
   owns what; the project's own rules; the *Where the work is planned*
   section from board.md. Write it so someone who has never seen the project
   can clone and run it from this file alone.
3. Write `.env.example` only with runtime configuration: every key, what it
   does, what happens when blank, empty values.
4. Declare dependencies in the manifest and commit the lockfile. Add a
   dependency only when the standard library or an existing dependency cannot
   do it.
5. Write `scripts/`: a syntax check at minimum, plus a check for each of the
   project's own invariants. Name the commands in the README.
6. Once the reviewer creates the repository, the draft is converted into an
   item backed by that repository, carrying the plan and the answers.

## Never

- Write code before the reply on the card.
- Ask about a technology, structure, file, library, data
  store, hosting choice, or who decides one.
- Create the repository.
- Invent a structure where an existing project's fits.
- Add a database, an admin or a cache to a project with no dynamic content.
- Create `.env.example` for a project with nothing to configure.
- Put a real secret in `.env.example`.
- Commit before `.gitignore` exists.
- Vendor a dependency and declare it.
