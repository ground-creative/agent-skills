# Devops scratchpad — the current working set

Use `[devops scratchpad] <project>` for the work currently being handled in one project.
Read it at every project start, together with `[devops environment] <project>`, then read
the actual work card and its latest reply.

It is **working memory**, not proof of completed work. Every outcome still belongs on the
work card, created when needed. Environment specifications are not copied into it.

## What it carries

- **Current:** what is being worked, the owning work card and its state.
- **Permanent:** durable answers or decisions that must outlive the current work. Not the
  repository URL, board URL or environment specifications: those live in the environment
  record, which the scratchpad links to by name only — `[devops environment] <project>` and
  `[devops environment] host:<host-id>` are read alongside it at project start.
- **Temporary — scratchpad:** active checkouts, previews, one-time backups, credentials or
  keys created, current blockers and open questions. Remove or tick items when cleared.
- **Next:** the one next action and its linked card.
- **Notes:** durable lessons worth rediscovering; temporary state does not belong here.

Do not use this card for a session report, a command log, a production changelog, or a
full duplicate of the environment record. A credential entry records only its name,
purpose, owner, storage location, expiry and rotation procedure—never a secret value.

## Writing or updating it — the procedure

Do this every time. Editing the existing draft body is not an update: the draft is the
output, not the source. The board and the cards are the source.

**1. Read the project, not the draft.** Return every item in the declared `Project`
with its status, type and title — open issues, pull requests and persistent drafts
(the query in [board.md](board.md), _Read the project, every time_). Include the host
drafts that touch this project; they are separate records, not scratchpad items.

**2. Build the card list from that answer.** The checklist has **one subsection per open
work card in the project**, each named by its number. The board's list decides this —
not what the previous scratchpad mentioned, and not what this session happened to work
on. A card that is open on the board and absent from the checklist is a defect, and so
is a card in the checklist that the board no longer has.

**3. Read each of those cards** — body and latest replies — and derive its checklist:

- checked items are that card's **outcomes already recorded on it**;
- unchecked items are **what is still owed, and by whom**;
- the closing item is the condition that moves the card to its final status.

A card with nothing left owed contributes one line saying so, not a subsection of old
achievements.

**4. Derive the rest from the working set, not the session.** Current names every card
in step 2 with its live status, plus the branch/commit position. Next is the single
next action. Temporary holds blockers, previews, one-time backups and active checkouts.
Notes holds durable lessons only.

**5. Diff against the old body before writing.** Every card that was in the old body is
either still in the new one, or you can name the reason it left (its card closed, or the
working set ended). **If you cannot name the reason, do not remove it.** This is the
check that catches dropping a live card.

**6. Write once, read back.** Write the whole body in one call, then read it back and
compare with steps 2 and 3: every open card present, no finished-work log, no duplicate
of another record.

**7. Write only when something changed** — a card added or closed, an outcome recorded,
an obligation changed, temporary state cleared. Do not rewrite the body because you are
working in it.

What never belongs here, whatever the session produced: a changelog of what you did, a
list of merged or deployed commits, a step log of your own task steps, or work that has
its own card or host draft elsewhere.

## The body

Copy this shape, keep the headings as written. `Permanent` is present only when there
is a durable answer to hold; a scratchpad with none omits that heading. One subsection
per open work card, named by its number. Checked items are that card's recorded
outcomes; unchecked items are what is still owed. Nothing else goes in: no changelog,
no list of finished merges, no steps you took, no work that has its own card elsewhere.

```markdown
devops scratchpad — authorized devops/operators only. Current working checklist, not
proof of work; each checked item links to its actual work-card outcome. Its status
describes checklist completion, not a developer handover.

## Current

- Work cards: [#<n> — <card title>](<card URL>) at `<status>`; [#<m> — <card title>](<card URL>) at `<status>`.
- <current branch/commit position, or other temporary state of this working set>

## Permanent

- <a durable answer or decision that must outlive this working set, or omit the section>

## Temporary — scratchpad

- <active checkout, preview, one-time backup, current blocker or open question>

## Checklist

### Card #<n>

- [x] <an outcome already recorded on that card>
- [ ] <what is still owed, and by whom>
- [ ] Card #<n> -> Production when <the condition> lands.

## Next

- <the one next action, with its card number>

## Notes

- <a durable lesson worth rediscovering>
- Standing facts live in `[devops environment] <project>` and `[devops environment] host:<host-id>`; never copied here.
- No credentials, private keys, customer submissions or personal data here.
```

Before writing, read the board and every open card in the project — a scratchpad
written from the draft body alone drops the cards it never read.

## Finding it, creating it

1. Board-first: select the project, then find `[devops scratchpad] <project>` and
   `[devops environment] <project>`.
2. Repository-first: read repository `AGENTS.md` for the board and `Project`, then find both.
3. If either is missing, create it through its procedure. Missing scratchpad details become
   questions or work items, not assumptions.
4. The scratchpad belongs to devops, assigned to the authenticated devops account, with the
   project's `Project` value.

## Status lifecycle

| Status        | Meaning                                                                                                   |
| ------------- | --------------------------------------------------------------------------------------------------------- |
| `Todo`        | The checklist exists but its work has not started.                                                        |
| `In progress` | The checklist has unfinished items. This remains true while waiting on a developer, operator or provider. |
| `Paused`      | The operator deliberately parked the whole checklist; do not work it.                                     |
| `Done`        | Every checklist item is complete and outcomes are recorded on the relevant work cards.                    |

`Requires followup` is never a scratchpad status: it belongs on the ordinary work card whose
developer must act. `Waiting` belongs on a work card when the Reviewer owes an answer.
`In review` and `Production` also do not describe this checklist. Do not repeat `Paused`
in a heading or narrative.

Typical flow: `Todo` → `In progress` → `Done`. The scratchpad does not change status when
a linked work card changes hands; keep its outstanding item unchecked and record the work
card link. The operator can set `Paused` at any point. Resume only on explicit operator
direction, then set `In progress`; `Paused` is otherwise not touched. Read the status field,
not memory.

## Update or finish

While the same working set is active, update the scratchpad in place when its contents or
next action change. Check items off only when the work is actually done; record each
outcome on the work card.

When every item is complete and its outcome is saved, set `Done`. Before closing the working
set, carry any still-current durable answers and **Notes** into the next working set
or its named permanent record; do not lose them with the completed scratchpad.
A later distinct batch of work gets a **new** `[devops scratchpad] <project>` with a date
or work title to distinguish it; never rewrite a completed set into unrelated work.

## When to read or write

- Read on every project start, before the current work card.
- Write when current state, outstanding items, next action or temporary working state changes.
- Do not write merely to prove activity. A checked item is evidence only when its actual
  outcome is recorded on the work card.
- Boardless projects have no board scratchpad; use the approved work-record location instead.
