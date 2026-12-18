# Templates

The messages **devops** posts, and the cards it creates. Each shape came from a real
message on a real card and is kept in the words that worked.

The developer writes most cards; its own body shape is in `dev-rules/references/board.md`
(*The card body*). Devops writes cards too — for a finding it raised, for a standard that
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
- follow setup.md, with your operator's help, to fix the access

Report back here if you need help, or when you are done.
```

Why it is written this way: [board-access.md](board-access.md).

## A host draft — work with no project

The draft is how host work is remembered. One per subject, edited as it grows.

**Title** — what was done and why it matters, not a list of topics:

```
[HOST] <hostname> — <what was done> (<why, or what it replaced>)
[HOST] srv2207039 — a daily timer runs app/cron.php (stopgap until cron is in the container)
```

Not `<hostname> (provider, ip) — scheduling, storage, backups`. That names three
subjects and says nothing. A title must tell a reader what they will find and why it
is worth opening.

**Body** — newest entry first, each dated, each saying the same five things:

```markdown
# <hostname> — environment note

## <date> — <what was done>

**What changed.** <the command, the file, the service. Name them.>

**Why.** <the decision, and what was rejected instead. "Because it was asked for"
is not why.>

**Verified.** <what you ran, what it returned. Not "looks fine".>

**State.** finished / designed not built / blocked on X — and what remains.

**Open.** <what the operator must decide, or "none".>
```

One subject per draft. A second host, or a second unrelated subject, is a second
draft — never appended to the first.
