# Devops scratchpad — the current working set

Use `[devops scratchpad] <project>` for the work currently being handled in one project.
Read it at every project start, together with `[devops environment] <project>`, then read
the actual work card and its latest reply.

It is **working memory**, not proof of completed work. Every outcome still belongs on the
work card, created when needed. Environment specifications are not copied into it.

## What it carries

- **Current:** what is being worked, the owning work card and its state.
- **Permanent:** repository URL, board URL, work-card links and exact environment-record
  references; durable answers or decisions that must outlive the current work.
- **Temporary — scratchpad:** active checkouts, previews, one-time backups, credentials or
  keys created, current blockers and open questions. Remove or tick items when cleared.
- **Next:** the one next action and its linked card.
- **Notes:** durable lessons worth rediscovering; temporary state does not belong here.

Do not use this card for a session report, a command log, a production changelog, or a
full duplicate of the environment record. A credential entry records only its name,
purpose, owner, storage location, expiry and rotation procedure—never a secret value.

## Finding it, creating it

1. Board-first: select the project, then find `[devops scratchpad] <project>` and
   `[devops environment] <project>`.
2. Repository-first: read repository `AGENTS.md` for the board and `Project`, then find both.
3. If either is missing, create it through its procedure. Missing scratchpad details become
   questions or work items, not assumptions.
4. The scratchpad belongs to devops, assigned to the authenticated devops account, with the
   project's `Project` value.

## Status lifecycle

| Status | Meaning |
| --- | --- |
| `Todo` | The working set exists but has not started. |
| `In progress` | Devops is actively working it. |
| `Requires followup` | Something is needed from anyone—operator, developer or provider. |
| `Paused` | The operator deliberately stopped this working set. |
| `Done` | All items are complete and outcomes are recorded on the relevant work cards. |

`Waiting` is not used on the scratchpad; it describes the developer's turn. `In review`
and `Production` also do not belong here. Do not repeat `Paused` in a heading or narrative.

Typical flow: `Todo` → `In progress` → `Requires followup` when needed → `In progress` →
`Done`. The operator can set `Paused` at any point. Resume only on explicit operator
direction, then set `In progress`; `Paused` is otherwise not touched. Read the status field,
not memory.

## Update or finish

While the same working set is active, update the scratchpad in place when its contents or
next action change. Check items off only when the work is actually done; record each
outcome on the work card.

When every item is complete and its outcome is saved, set `Done`. Before closing the working
set, carry any still-current **Permanent** links, durable answers and **Notes** into the next
working set or its named permanent record; do not lose them with the completed scratchpad.
A later distinct batch of work gets a **new** `[devops scratchpad] <project>` with a date
or work title to distinguish it; never rewrite a completed set into unrelated work.

## When to read or write

- Read on every project start, before the current work card.
- Write when current state, outstanding items, next action or temporary working state changes.
- Do not write merely to prove activity. A checked item is evidence only when its actual
  outcome is recorded on the work card.
- Boardless projects have no board scratchpad; use the approved work-record location instead.
