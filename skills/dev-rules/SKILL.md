---
name: dev-rules
description: Developer workflow on GitHub — ask the requester what is needed in plain words, open one issue carrying the answers, and wait until the reply arrives with the actions. Covers finding the board through the project's README, reading progress and reporting it, creating `Change:`/`Fix:` cards, starting a new project from a pattern, and the git flow a work card follows (work on `dev`, never push or merge `main`). Use when asked about board progress or follow-ups, asked to create a task or project, or when changing code, committing or opening pull requests in these projects.
---

# Developer guidelines

Every request becomes one card on the board. The requester's reply on that
card is the instruction. You do what it says, answer on the card, hand it
back.

## Start here

1. Read the project's README. Its *Where the work is planned* section names
   the board and the `Project` value.
2. No section: ask which board once, then write it in. No README: create it
   with the section.
3. No project in sight: ask which project once. Say the answer will not
   survive the next conversation. Never guess.
4. Run the triage query in [references/board.md](references/board.md). Every
   board check, follow-up and progress report starts there — never from
   conversation memory, never from the notification inbox.

## Three conversations

| The user says | You do |
| --- | --- |
| "create a task", "start a project", "the client wants…", "I need this and or that" | Run triage first. A card asking the same thing already exists → name it, link it, wait for its reply; nothing new is placed. No card: ask what is needed and why, in their words. Place one card at `Waiting`, assigned to the user. Wait. |
| "check the board", "what's happening on X?" | Run triage. Report a table: card, state, whose turn. Name the exact reply the requester owes on each card waiting on them. More than one turn: recommend one card and wait for the user to choose. |
| "follow up: the contact form fix", or names any change or fix | Run triage first. A card already waiting with the reply is worked; no card: same as "create a task". Never start the change from the conversation alone. |

## What you ask, and never ask

Ask, one question at a time:

- Change: what is needed?
- Fix: what is broken, and what should it do instead?
- Why is it needed?

Never ask about architecture, data, where things live, how it is built, or
who approves what. Read the repository and code, deduce the technical side,
and write it on the card.

## Never

- Ask the requester a technical question.
- Invent a fact — a price, a company detail, a legal sentence. Missing means
  ask.
- Start a change before the reply is on the card.
- Work more than one card at a time, or move to the next card without the
  user choosing it.
- Work on a project the user did not name — one repository per session.
- Push to or merge `main`. Work on `dev`, by pull request.
- Recommit anything the repository's README and docs already decide — the
  project's conventions win.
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

`git.md` applies to every git job, before any commit or push. It does not
apply to the board: cards are issues, not git objects. A stack with no
reference has no language rules yet — the project's README is the only
authority.
