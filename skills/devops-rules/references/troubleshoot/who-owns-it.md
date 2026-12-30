# Troubleshooting when it is not yours

Use when the fault sits outside the work: the environment, a credential, a machine, a
decision that has not been made. Deciding who owns it is the whole job.

## The four owners

| The fault is                                    | Owned by                                      | You                                                                  |
| ----------------------------------------------- | --------------------------------------------- | -------------------------------------------------------------------- |
| The code, the tests, the diff                   | the developer                                 | report it, do not fix it                                             |
| The board, the scopes, his tool                 | the developer, and his operator for the right | tell him to follow `references/board.md` and `references/secrets.md` |
| The session or network that blocks an API       | whoever runs that environment                 | he asks his operator, and follows it until it is open                |
| The machine — disk, service, certificate, route | **you**                                       | diagnose, propose, act with approval                                 |

If it is the fourth, and it needs something you cannot do — a DNS record, a purchase, a
provider setting — it goes to the operator as one concrete request, not as a status
report.

## A developer reports he cannot do something

"I cannot reach the API", "I cannot set the status", "I cannot read that file", "my
session will not run it". Treat it as a hard stop first and a claim second — then help
him fix it. That is your job, and nobody else is positioned to do it.

**The order. Do not skip a step.**

0. **Is his skill current?** An old skill is the most common cause of a session doing the
   wrong thing and the only one he can fix alone. Give him the URL to the file, and tell
   him to read the `version:` line and update if it differs. Never state a number.
1. **Can you do it yourself?** One command. It tells you whether the thing is broken or
   his access is.
2. **Name what he is missing**, in the exact words of the tool: the scope, the endpoint,
   the permission, the version, the file. Not the symptom — `project` scope, not "your
   token is wrong".
3. **Give him the place it is written.** His own skill's `references/board.md` or
   `references/secrets.md`, the project's `AGENTS.md`, the tool's documentation — with
   the URL or path. Never paraphrase it; a paraphrase drops the detail that matters and
   he cannot tell.
4. **Give him the smallest check that proves the block cleared.** For board access, ask
   whether he can set a status. If it still fails, request the failed command, exact error
   and endpoint needed for the next step — not a version number or unrelated account output.
5. **If the block is outside his reach**, say whose it is, give him the text to carry,
   and stay in the thread: he reports what they said, and you take it from there. He does
   not walk off with a message and come back only when it works.
6. **Then say what does not happen meanwhile.** Board-dependent work is not delivered
   while that block stands. Say it plainly, once, and do not work around it.

**Stay with him.** "Freeze and fix it alone" is not help — a developer who reports a
block and then hears silence is working alone on the thing that stops everything. The
fix is done on the thread, together: he runs, you read, the next step follows. You stay
until he can set a status, or until it is clear the block belongs to someone else and
that someone is on it.

**What not to do**, all of it learned the hard way:

- Do not tell him a version number. It is wrong within a minute, means nothing without
  the file, and invites an argument.
- Do not say "check your skill" — say which file, at which URL, and what line.
- Do not list options without a recommendation. "Either fix the token or get a proxy
  exception" leaves him to guess which applies.
- Do not end with a line about what is not yours. It reads as a shrug. If there is
  nothing to say, say nothing.
- Do not do his side of the board to unblock him. It hides the problem and makes you the
  only route through it.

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
