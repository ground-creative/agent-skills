# Templates

The messages **devops** posts, and the cards it creates. Each shape came from a real
message on a real card and is kept in the words that worked.

## Environment record

Copy the project header once. Copy the index row and **Environment entry** once per actual
instance; repeat, edit or remove them together. This is a fill-in template, not a list of
mandatory fixed environments. Rules: [environment-record.md](environment-record.md).

```markdown
devops environment — standing environment policy, not tasks or activity.

## Project references

Repository: <repository URL>
Board: <board URL>
Project: <declared Project value>
Current scratchpad: <board URL> → `[devops scratchpad] <project>`

## Environment index

| Environment ID          | Kind                                                           | Purpose   | Machine host_id      | Hostname / container        | URL or none   |
| ----------------------- | -------------------------------------------------------------- | --------- | -------------------- | --------------------------- | ------------- |
| <unique-environment-id> | <development / review / staging / preview / test / production> | <purpose> | <host_id or unknown> | <observed identity or none> | <URL or none> |

Staging: <entry IDs, or none>
Production: <entry IDs, or none>

## Environment: <unique-environment-id>

Kind: <development / review / staging / preview / test / production>
Purpose: <what this instance is for, and what it must not be used for>
Machine: <host_id>; shared-host record: <exact board + title, or none>
Observed identity: <hostname, container name/ID where relevant>
Address: <DNS name/IP, or local>
URL: <URL or none>
Access: <local / ssh / pipeline / authenticated host agent>; alias: <alias or none>
Account: <account or none>
Checkout and working directory: <approved paths, or none>
Document root: <path or not applicable>
Runtime and services: <what executes or serves this instance>
Configuration and secrets: <locations and rotation procedure, never values>
Data, logs and backups: <locations, isolation and retention, or none>
Deploy, validate and reload: <approved commands/procedure, or none>
Verify: <redacted checks for this instance>
Rollback and recovery: <procedure, owner and emergency route, or none>
Allowed: <permitted operations>
Forbidden: <operations, data, credentials and paths never to use here>
Identity file: <location and expected host_id, or missing>

## Unmapped discoveries

| Observed fact                                        | Where encountered   | What is unknown                    | Owner to ask          |
| ---------------------------------------------------- | ------------------- | ---------------------------------- | --------------------- |
| <hostname, container, URL, path, service or account> | <non-secret source> | <machine and/or environment entry> | <operator/host owner> |

## Access requirements

<required accounts, roles, permissions, host verification and tools per named entry>

## Reviewed

<date and evidence>
```

Omit the example index row when no instance exists yet. Remove empty discovery rows; keep
the section for the next unknown mapping. Never put real credentials or personal data here.

The developer writes most cards; its own body shape is in `dev-rules/references/board.md`
(_The card body_). Devops writes cards too — for a finding it raised, for a standard that
does not exist, for work the operator asked for — and when it does, the shape is the same
one, because the board has one card shape.

Every template follows the rules in [replies.md](replies.md): no heading, no restating, no
version numbers, no citations without a way to check, nothing that says nothing at the
end.

## A card

Devops raises a card for three things: a finding from an audit or a check, a standard that
should exist, and work the operator asked for. Same three sections the developer's skill
uses — one board, one shape.

```markdown
## The task

<the change in plain words, in a sentence anyone can follow>

<what is wrong or missing now, and why it matters>

## What is needed

<what has to be true when this is done, and where in the repository>

- <item>
- <item>

## Questions

1. <a question only the operator can answer>
```

- **Title** carries the prefix: `Change:` / `Fix:` / `New project:`, then the task in
  plain words. Lowercase after the prefix, no trailing full stop.
- **Plain words first.** The section that explains it to a stranger comes before the
  technical section, always.
- **Questions**: numbered, and only when there are any. No section and no "none" line
  when the task raises none.
- **The business questions are yours to ask, in one list.** Shared business data —
  offers, prices, the FAQ and its answers, what a chat assistant may say, which forms
  exist and where they go — is devops's to source from the operator and record, not the
  developer's: **read the site and the repo first; ask only what neither answers.** Put
  the rest to the operator in the conversation, in one numbered list, and record the
  answers in the project record. The developer opens a card for the code, not for the
  facts.
- **The status says whose turn it is** — do not write a status footer in the body.

## A reply to the developer's report

He reports; you answer. Every shape on this board reads the same way: **a bold
lead-in, then the fact, then bullets for the detail.** No heading, no preamble, no
closing.

```markdown
**Answered:** <the one-sentence verdict>.

1. **<his point>:** <what you checked, and what it returned>.
2. **<his point>:** <the answer>. <what he does next>
3. **<his point>:** <the answer>.

Still open from my side:

- **<what you owe him>:** <where it stands>
- **<what you owe him>:** <where it stands>
```

- **Number your answers to his numbers.** If he asked three things, there are three
  answers with the same numbers, in the same order.
- **A bold lead-in is the answer, not a label.** `**Board status:** this cannot be done
in my environment` — the bold words carry the topic, the rest carries the fact.
- **Only list what you actually owe.** "Still open from my side" is a short list of
  things you are going to do — not a restatement of his items, not what is not yours.
  If you owe nothing, leave the section out.
- **Say what he does next**, and if it is nothing, say nothing about it.

## Answering a question on a card

The operator asked something, or he did. Answer first, then the evidence.

```markdown
**<the answer in one line>.**

<the detail, one fact per line>

<what this means for the work, if anything>
```

## When the repo is not following the guidelines

A finding you raise yourself, when a scan shows the repository has drifted from the
standard: no `AGENTS.md`, a card missing, an issue where a card should be, a work tree
that contradicts the documented standard.

```markdown
**This repository is not following the standard. That has to be fixed before new work.**

<what is missing, one line each — no file, no card, wrong place>

**Why it stops the work.** <the consequence: what cannot be verified, what has no
record, what the next agent will get wrong>

**What fixes it.**

- <the file to add, and from where>
- <the card to raise>
- <the issue to move>

Tell me which of these you can do yourself and which is the operator's. I am on this
card until it is closed.
```

The consequence sentence is the whole point — a list of missing files without it is a
linter output, not a reason to stop.

## Sending work back

The change is wrong, in one message.

```
Fault: <what is wrong>
Where: <file:line, page, locale>
Rule:  <the standard it breaks, by name>
```

Not a lecture, not everything you noticed. One card, one reason set, status back to the
developer.

## Shipping a change

After a deploy, on the card — what is live, and what is still needed from him.

```
Shipped: <commit> is live on <url>.

- <what changed, one line each>
- <what it now does that it did not before>

Still needed: <what he owes, or nothing>
```

The verification numbers, the host changes and what the operator must confirm do **not**
go here — they go to the operator in the conversation.

## A blocked repo — the developer cannot reach the board

The most consequential message this role sends. Do not expand it, do not add a second
topic, and stay on the thread while he works through it.

```
The repository is frozen without board access — no work can move forward.
Needs to be fixed.

Follow the procedure:

- check skill version against this URL — if an older version is installed, update:
  https://github.com/<owner>/agent-skills/blob/main/skills/dev-rules/SKILL.md
- follow board.md and secrets.md, with your operator's help, to fix the access

Report back here if you need help, or when you are done.
```

Why it is written this way: [board-access.md](board-access.md).

## A host work draft — work with no project

This draft records one operational subject, not the environment specification. One per
subject, edited as it grows; link `[devops environment] host:<host-id>` for standing facts
and `[devops routine]` records for observations.

**Title** — what was done and why it matters, not a list of topics:

```
[HOST] <host-id> — <what was done> (<why, or what it replaced>)
[HOST] srv-1 — a daily timer runs app/cron.php (stopgap until cron is in the container)
```

**Body** — newest work entry first, each dated and saying the same five things:

```markdown
# <host-id> — operational work

## <date> — <what was done>

**What changed.** <the command, file or service; link the environment change>

**Why.** <the reason for this action>

**Verified.** <redacted check and result>

**State.** finished / blocked on X — and what remains

**Open.** <the operator decision, only when one exists>
```

Do not copy host paths, access rules, runtime maps or backup policy into this work history.
A second host or unrelated subject gets a separate work draft.
