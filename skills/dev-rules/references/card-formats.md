# Fixed card formats

Use the format for the actual event. Replace example text with observed content; omit
optional sections when empty. Never improvise a different card/report structure.

Supply content only: MCP owns signatures, draft dates and authorship. Do not add a signature.

## Create a card or draft

Title: `Change:`, `Fix:` or `New project:` plus a short plain-language task.

```markdown
## Task

Change: add a phone field to the contact form.
The business needs a callback number for each enquiry.

## Technical proposal

Extend the existing form handler and its current validation, then add the field's
regression check. The exact files follow the repository's established form structure.

## Questions

1. Should this field be required or optional?
```

Describe the outcome before technical detail. `Questions` is optional and numbered; use it
only for real unknowns. Creation is a proposal at `Waiting`, not permission to implement.
For a draft, the same content is its first message; MCP supplies its author and date.

## Clarification that blocks progress

```markdown
## Blocker

I cannot choose the required-phone behavior without changing the requested business rule.

## What I checked

The current form requires every declared field; the card does not say whether phone is
required, and the README does not define an exception.

## Needed

1. Should the new phone field be required or optional?
```

State the smallest blocking uncertainty and what was actually checked. Ask Reviewer
direction on the issue card with `developer_ask_question`, or reply in the draft. Ask an
Operator-owned business/access question directly in one numbered list and record the blocker
on the card. Never invent the answer or replace a direct answer with a generic status report.

## Meaningful progress update

```markdown
## Changed

Updated the existing contact-form validator to accept the documented phone formats.
No commit has been made yet.

## Verified

`scripts/check-contact-form` passes: 6 checks, including Italian phone numbers.

## Next

Run the complete form test suite before committing.
```

Use `board_comment`; it does not change whose turn it is. Say when work is not committed.
Post only for a substantive change, blocker or verification result, not repetitive noise.

## Handoff for DevOps review

```markdown
## Outcome

The contact form now accepts Italian phone numbers.

## Changes

Updated the existing validator and added its regression check.
Commit: `a1b2c3d`.

## Verification

`scripts/check-contact-form` — passed, 7 checks.
`npm test` — passed, 42 tests.

## Pull request

https://github.com/example/site/pull/12

## Unverified

Browser submission was not run; deployed-environment verification belongs to DevOps.
```

Use `developer_handoff_card`; pass `pr_url` when a PR was used. This sets `Waiting` for
DevOps review. Include `Changes` only when something changed. Include `Pull request` only
for a PR; otherwise name the direct-to-`dev` commit in `Changes` when that route was used.

For an answer-only handoff, `Verification` is exactly:

```markdown
## Verification

Not applicable — question answered
```

Omit `Changes` and `Pull request` for that case. `Unverified` names only a precise remaining
limitation; `Questions` contains only real numbered questions. No empty sections, invented
results or filler lines. Deployment and live verification occur only when applicable;
non-deployment work may finish at `Done` without going to production.
