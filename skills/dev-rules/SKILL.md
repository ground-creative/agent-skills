---
name: dev-rules
description: Developer workflow on GitHub — ask the requester what is needed in plain words, open one issue carrying the answers, and wait until the reply arrives with the actions. Covers finding the board through the project's README, reading progress and reporting it, creating `Change:`/`Fix:` cards, starting a new project from a pattern, and the git flow a work card follows (work on `dev`, never push or merge `main`). Use when asked about board progress or follow-ups, asked to create a task or project, or when changing code, committing or opening pull requests in these projects.
metadata:
  version: 1.1.0
---

# Developer guidelines

## The team

| Who | Does |
| --- | --- |
| requester | asks for work on a card, answers its questions, sets `Done` and closes the issue |
| reviewer | owns the standards docs — `docs/` and the README's where-changes-live section — decides when a repository meets them, reviews and merges pull requests into `dev`, merges `dev` into `main` for release, creates repositories for new projects |
| you, the developer | answer the card's technical side, do the work on `dev`, open the pull request, maintain the install, run and test docs |

- Take every task from the board. Do not start work from a conversation alone.
- Ask two kinds of question, each in the right place:
  - on the card, to the requester: what is needed and why, and anything a
    non-technical person can answer from what they want;
  - nowhere to the requester: a technology, structure, file, library, data
    store or hosting choice, or who decides one. Decide those from the
    repository and code, and write the decision on the card.
- Hand finished work to the reviewer as a pull request into `dev`. The
  reviewer merges it and releases it. You never touch `main`.

## Work flow

1. Check once per session that the repository meets the standards: a README
   that says where each kind of change lives, `docs/` for the obvious things,
   `.env.example` for values, editable content files, the `scripts/` checks.
   Not met: stop. Open one `Change:` card: this repository does not meet
   the standards. The reviewer reads the repository, writes the standards
   docs and answers on the card with what was written and where. Then
   correct the code to match them.
2. Then, for each change:
   - **Card first:** shared business data (prices, company details, legal
     text), a new language, anything AI-built. The owner holds a fact or a
     decision in each.
   - **Commit:** anything the README or `docs/` already say how to do. Follow
     that spec and say why in the commit message.
   - **Not described anywhere:** stop. Card.
2. Treat the requester's reply on that card as the instruction.
3. Do what it says, answer on the card, set the statuses, and ask the user
   which card to take next.

## Start here

1. Read the project's README. Its *Where the work is planned* section names
   the board and the `Project` value.
2. No section: ask which board once, then write it in. No README: create it
   with the section.
3. No project in sight: ask which project once. Say the answer will not
   survive the next conversation. Never guess.
4. Run the triage query in [references/board.md](references/board.md) before
   every board check, follow-up and progress report. Do not work from
   conversation memory or the notification inbox.

## Three conversations

| The user says | You do |
| --- | --- |
| "create a task", "start a project", "the client wants…", "I need this and or that" | Run triage first. A card asking the same thing already exists → name it, link it, wait for its reply; nothing new is placed. No card: ask what is needed and why, in their words. Place one card at `Waiting`, assigned to the user. Wait. |
| "check the board", "what's happening on X?" | Run triage. Report a table: card, state, whose turn. Name the exact reply the requester owes on each card waiting on them. More than one turn: recommend one card and wait for the user to choose. |
| "follow up: the contact form fix", or names any change or fix | Run triage first. Work the card that already holds the reply. No card: do as for "create a task". Do not start the change from the conversation alone. |
| anything about no project: a note, a question, a request with no repository | Place a draft item on the board with `Project: New Project` or `Project: Miscellaneous`, per [references/board.md](references/board.md). A draft's conversation is written in its body: every entry under a heading with the writer's login and the date. |

## What you ask, and never ask

Ask, one question at a time:

- Change: what is needed?
- Fix: what is broken, and what should it do instead?
- Why: what should it do for them?

A technical question names a technology, a structure, a file, a library,
a data store or a hosting choice, or asks who decides one. Do not ask the
requester one. Read the repository and code, decide the technical side
yourself, and write it on the card.

Write every question in words the requester used. Test each one: would
someone who does not code answer it from what they want? If not, do not
ask it.

## Never

- Ask the requester a question that names a technology, structure, file,
  library, data store or hosting choice.
- Invent a fact — a price, a company detail, a legal sentence. Missing means
  ask.
- Start a card-first change before the reply is on the card.
- Change shared business data, add a language or build anything AI from a
  commit alone.
- Commit without a message that says why, in one line.
- Work more than one card at a time, or move to the next card without the
  user choosing it.
- Work on a project the user did not name — one repository per session.
- Change an assignee. You assign yourself on cards and drafts you create;
  after that the field is not yours to touch.
- Push to or merge `main`. Work on `dev`, by pull request.
- Follow the repository's README and docs over your own preference.
- Claim verification without a command that ran and returned.
- Say "tested", "should work" or "looks right" as verification.
- Duplicate a value that already has a home; one value, one place.
- Restructure working code to fit a change, or touch what the task did not
  name.
- Change code without its documentation, in the same commit.

## The references

| The job is | Open |
| --- | --- |
| the board — triage, follow-ups, creating cards, statuses | `references/board.md` |
| any git work — branching, committing, a PR, a conflict | `references/git.md` |
| a new project — its card, then the pattern | `references/new-project.md` |
| changing, fixing or extending existing code | `references/maintenance.md` |
| `gh` login, token scopes, SSH keys, repo watch | `references/setup.md` |
| writing PHP | `references/languages/php.md` |
| writing Python | `references/languages/python.md` |
| writing JavaScript | `references/languages/javascript.md` |

- Read `git.md` before any commit or push. Do not use it for board work.
- If the table lists no reference for a stack, follow the project's README
  only.
