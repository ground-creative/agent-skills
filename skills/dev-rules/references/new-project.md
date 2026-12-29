# Starting a new project

A new project has no repository yet. Its card is a draft item on the board,
`Project: New Project`, created with `board_create_draft` using the fixed Create format in
[card-formats.md](card-formats.md) and `assignee: "self"`. Never create the repository
yourself — DevOps creates it and converts the draft into a repository-backed item.
You then work the cards assigned to you at `Todo` and `Requires followup`.

Read an assigned follow-up draft through `board_draft_read`; answer all of its questions and
reply through `board_draft_reply`. MCP owns the dated/authored section and signature. Do not
edit the draft body or status manually.

## Before the card

1. Ask **one plain question**: what is this, in one sentence?
2. Choose the pattern:
   1. An existing project that already does something like it — copy its
      shape, stack and README structure.
   2. The closest fit below. Confirm with the Operator in one question:
      "mostly pages and forms, like the X project — is that right?"

| The thing is mostly                   | Pattern             |
| ------------------------------------- | ------------------- |
| pages, forms, content a browser reads | PHP server site     |
| interactive UI, SPA, browser scripts  | JavaScript (client) |
| services, APIs, scheduled jobs, CLI   | Node                |
| scraping, scheduled jobs, data work   | Python              |

3. Ask whether the Operator has a site in mind it should resemble.
4. No fit in `references/languages/`: say so. Do not pick an adjacent stack.

## After the Reviewer creates the repository

Reviewer/Devops creates and owns `AGENTS.md`, `ROLES.md`, `CLAUDE.md`, the standards and
the README specification. You implement to match them. You maintain implementation
documentation required by your changes, but do not author or replace those specifications.

## Build (Reviewer creates repo and specifications; you implement to match)

```
<project>/
├── AGENTS.md           Reviewer: board or boardless declaration, branches and constraints
├── ROLES.md            Reviewer: copied role standard
├── CLAUDE.md           Reviewer: @AGENTS.md only
├── README.md           Reviewer specification; links AGENTS.md, never duplicates its board block
├── docs/GUIDELINES.md  Reviewer: copied pattern standard plus repository differences
├── .gitignore
├── .env.example        only with runtime configuration
├── src/ or site/
└── scripts/            the checks
```

1. Confirm `AGENTS.md` declares the board URL and `Project` value, or the explicit
   boardless choice, before implementation begins. Do not recreate that block in the README.
2. Write `.gitignore` first: environment files, runtime data, uploads,
   dependency directories, build output not committed on purpose.
3. Update implementation-facing README details only within the Reviewer's specification:
   runtime and version, install and run commands, configuration keys, checks and directory
   ownership introduced by your change. Follow its specified section order and depth.
   Where it requires self-contained setup, explain each clone, install, configuration,
   start and verification step rather than reducing setup to unexplained commands.
   Link `AGENTS.md`; do not duplicate its board block.
4. Write `.env.example` only with runtime configuration: every key, what it
   does, what happens when blank, empty values. Follow [secrets.md](secrets.md).
   Document the workflow it supports in the README: how to create the local file from
   the example, its name and location, which values the reader supplies locally, when
   to restart or reload, and how to validate without displaying values. Keep each key's
   description and blank behaviour in the example, not a second README table.
5. Declare dependencies in the manifest and commit the lockfile. Add a
   dependency only when the standard library or an existing dependency cannot
   do it.
6. Write `scripts/`: a syntax check at minimum, a redacted configuration check, a secret
   scan for tracked content and build context, and a check for each project invariant.
   Use synthetic credentials in tests, never copied production values. Name the commands
   in the README.

## Never

- Write code before the Reviewer's reply on the card.
- Ask the Operator about a technology, structure, file, library, data
  store, hosting choice, or who decides one.
- Create the repository.
- Invent a structure where an existing project's fits.
- Add a database, an admin or a cache to a project with no dynamic content.
- Create `.env.example` for a project with nothing to configure.
- Put a real secret in `.env.example`.
- Commit before `.gitignore` exists.
- Print a real configuration or secret value while checking, testing or reporting.
- Vendor a dependency and declare it.
