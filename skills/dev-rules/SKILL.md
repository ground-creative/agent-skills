---
name: dev-rules
description: "Developer guidelines for a team repository and its project board — load when
  you are about to change, fix, add to, review, commit or push code, or check, create or
  work board cards. Decides whether a change needs a board card or is a direct commit on
  dev, how to work the cards assigned to you (Todo, Requires followup, In Progress) and
  how to create cards and drafts, the git workflow (dev branch and pull requests, never
  main, never repository issues for tracking), and the per-language standards for PHP,
  Python and JavaScript."
metadata:
  version: 2.0.0
---

# Developer guidelines

## The team

| Who | Does |
| --- | --- |
| the user | asks you for work in the conversation |
| you, the developer agent | do the work on `dev`, open pull requests, create and work board cards, follow the language standards |
| the reviewer | creates repositories for new projects, writes the standards docs and README specs, replies on cards, reviews and merges pull requests into `dev`, merges `dev` into `main` for release |

- Work that needs a card comes from the board. Do not start that work from a conversation alone. Everything else is a commit, per *Work flow*.
- Ask two kinds of question, each in the right place:
  - on the card, to the reviewer: what is needed and why, and anything a non-technical person can answer from what they want;
  - never: a technology, structure, file, library, data store or hosting choice, or who decides one. Decide those from the repository and code, and write the decision on the card.
- Hand finished work to the reviewer as a pull request into `dev`. The reviewer merges it and releases it. You never touch `main`.

## Work flow

1. Check once per session that the repository meets the standards: a README that says where each kind of change lives, `docs/` for the obvious things, `.env.example` for values, editable content files, the `scripts/` checks. Not met: open one `Change:` card — the reviewer writes the standards docs and the README specs and answers on the card with what was written and where; then you correct the code to match them.
2. Then, for each change, decide card or commit by this one list. A card comes first, and nothing is built until the reply is on the card, only for:
   - shared business data — facts kept outside the repository that other apps, services or users need: FAQs, price tables, legal text, downloadable documents. This data changes often and can feed an AI knowledge base, so one maintained source lives outside the code;
   - a new language;
   - anything AI-built;
   - anything the README and `docs/` do not say how to do.

   Everything else is a commit, with a message that says why. A card is not required for everything.
3. Treat the reviewer's reply on that card as the instruction.
4. Do what it says, answer on the card, set the status that says whose turn it is, and ask the user which card to take next.

## Start here

1. Read the project's README. Its *Where the work is planned* section names the board and the `Project` value.
2. No section: ask which board once, then write it in. No README: create it with the section.
3. No project in sight: ask which project once. Never guess.
4. Run the triage query in [references/board.md](references/board.md) before every board check, follow-up and progress report. Do not work from conversation memory or the notification inbox.

## Three conversations

| The user says | You do |
| --- | --- |
| "create a task", "start a project", "the client wants…", "I need this and or that" | Run triage first. A card asking the same thing already exists → name it, link it, wait for its reply; nothing new is placed. No card: ask what is needed and why, in plain words. Place one card at `Waiting`, assigned to you. Wait. |
| "check the board", "check activity", "what's happening on X?" | Run triage. Report a table: card, status, whose turn. Name the exact reply the reviewer owes on each card waiting on them. More than one card is your turn: recommend one, then ask the user which card to take. |
| "follow up: the contact form fix", or names any change or fix | Run triage first. A card holds the reply: work that card. No card: apply *Work flow* step 2 — on the list, create a card and wait; not on the list, make the change and commit it. |
| anything about no project: a note, a question, a request with no repository | Place a draft item on the board with `Project: New Project` or `Project: Miscellaneous`, per [references/board.md](references/board.md). A draft's conversation is written in its body: every entry under a heading with the writer's login and the date. |

## What you ask, and never ask

Ask, one question at a time:

- Change: what is needed?
- Fix: what is broken, and what should it do instead?
- Why: what should it do for them?

A technical question names a technology, a structure, a file, a library, a data store or a hosting choice, or asks who decides one. Do not ask one. Read the repository and code, decide the technical side yourself, and write it on the card.

Write every question so that someone who does not code can answer it from what they want. Write the card title in plain words for the task, not as a quote of the user's message.

## Never

- Ask a question that names a technology, structure, file, library, data store or hosting choice.
- Invent a fact — a price, a company detail, a legal sentence. Missing means ask.
- Start a card-first change before the reply is on the card.
- Change shared business data, add a language or build anything AI from a commit alone.
- Create, comment on or track work in repository issues — all work is tracked as items on the project board; the rule is in [references/git.md](references/git.md).
- Commit without a message that says why, in one line.
- Work more than one card at a time, or move to the next card without the user choosing it.
- Work on a project the user did not name — one repository per session.
- Change an assignee. You assign yourself on cards and drafts you create; after that the field is not yours to touch.
- Push to or merge `main`. Work on `dev`, by pull request.
- Prefer your own judgment over the repository's README and docs — the README and docs win, always, over any preference, yours or this skill's.
- Claim verification without a command that ran and returned.
- Say "tested", "should work" or "looks right" as verification.
- Duplicate a value that already has a home; one value, one place.
- Restructure working code to fit a change, or touch what the task did not name.
- Change code without its documentation, in the same commit.

## The references

| The job is | Open | Why you open it |
| --- | --- | --- |
| the board — triage, follow-ups, creating cards, statuses | `references/board.md` | every board job starts here |
| any git work — branching, committing, a PR, a conflict | `references/git.md` | before any commit or push; also holds the no-repository-issues rule |
| a new project — its card, then the pattern | `references/new-project.md` | there is no repository yet |
| changing, fixing or extending existing code | `references/maintenance.md` | read-first rules for code that already works |
| `gh` login, token scopes, SSH keys, repo watch | `references/setup.md` | when a board or git call fails on login |
| writing PHP | `references/languages/php.md` | picking the pattern for a new PHP project, and matching it when editing |
| writing Python | `references/languages/python.md` | picking the pattern for a new Python project, and matching it when editing |
| writing JavaScript | `references/languages/javascript.md` | picking the pattern for a new JavaScript/Node project, and matching it when editing |

- Read `git.md` before any commit or push. Do not use it for board work.
- If the table lists no reference for a stack, follow the project's README only.
