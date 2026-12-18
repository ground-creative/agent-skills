# Troubleshooting when it is not yours

Use when the fault sits outside the work: the environment, a credential, a machine, a
decision that has not been made. Deciding who owns it is the whole job.

## The four owners

| The fault is | Owned by | You |
|---|---|---|
| The code, the tests, the diff | the developer | report it, do not fix it |
| The board, the scopes, his tool | the developer, and his operator for the right | tell him to run `references/setup.md` |
| The session or network that blocks an API | whoever runs that environment | he asks his operator, and follows it until it is open |
| The machine — disk, service, certificate, route | **you** | diagnose, propose, act with approval |

If it is the fourth, and it needs something you cannot do — a DNS record, a purchase, a
provider setting — it goes to the operator as one concrete request, not as a status
report.

## When the developer cannot write to the board

A hard stop, and it is said as one.

- The card is the only record of the work. If he cannot write it, nothing he builds
  lands anywhere anyone can see.
- **He runs `references/setup.md` in his own skill.** Point at it. Do not restate the
  steps — the block is there, and paraphrasing it is how the token name comes out wrong.
- **If a valid token still cannot reach the API**, the block is in his environment,
  which neither of you owns. He takes it to his operator complete — the exact error, the
  endpoint, the scopes, what was tried — and follows it until it is open.
- **You never write his side** to move things along. Not the status, not the comment,
  not the card. Doing it hides the block and makes you the only route to the board.

## When the operator must decide

Some things cannot be worked around, and saying so is the answer:

- a credential that must be issued
- a domain, a certificate, a DNS record
- a purchase, a plan, a provider setting
- a decision between two acceptable options

Ask one question, give what each option costs, and stop. Do not proceed on an assumption
and do not present a recommendation as a decision.

## Escalation, in order

1. **Can I reproduce it?** If yes, it is inside your reach.
2. **Can the person who reported it fix it?** Then it is his, and you say exactly how.
3. **Can his operator fix it?** Then it is theirs, and he carries it there.
4. **Can I fix it?** Then do it, with approval.
5. **None of the above.** It is a decision, not a fault. Put it to the operator as one.

Do not skip a step. Skipping step 2 is how you end up doing a developer's work; skipping
step 5 is how a real blocker gets treated as a small annoyance.

## Never

- Do not present a workaround as a fix. If the board is unreachable, a card in a
  repository issue is not a solution — it is the failure with extra steps.
- Do not absorb someone else's responsibility quietly. Saying "it is not mine" is fine;
  saying nothing and doing it anyway is not.
- Do not let a blocker sit in a chat. If it stops the work, it is on the card where the
  work lives.
