# When an agent cannot reach the board

One scenario, one file. Everything else points here.

It is the most expensive failure this workflow has: an agent that can write code but
cannot record it freezes the repository, because a change with no status has no owner and
no next step. It lands and nobody knows it is there.

## How it shows up

First check whether the repository issue backs a board item. **A board-backed issue is the
card**, and its comments are normal. A standalone issue with no board item is a second
tracker and may indicate missing access.

- He posts a report, question or plan on a standalone issue instead of a board card.
- He says he cannot set a status, cannot read the project, or cannot reach the API.
- He asks you to write his report or required status for him.
- He "will record the answer here" and there is no board record.

Any of those on board-backed work: check his access before answering the question. The
standalone thread is a finding, not a workspace.

## Diagnose it in one step

Ask which of these he gets, and do not guess between them — they have different fixes and
only one of them is his:

| What he reports                                                    | What it is                                                            | Who fixes it                                                      |
| ------------------------------------------------------------------ | --------------------------------------------------------------------- | ----------------------------------------------------------------- |
| no token, or 401                                                   | expired or revoked credential                                         | **he does** — `references/board.md`, then `references/secrets.md` |
| `insufficient_scopes`, or a scope missing from the credential      | the token lacks required scopes                                       | **he does** — `references/secrets.md`                             |
| 403 saying the API or GraphQL "is not available from this session" | a proxy or sandbox refusing the endpoint **before the token is read** | **his operator** — no token helps                                 |
| 404 on the repository                                              | missing or unauthorized access                                        | **he does** — check the credential without claiming it is absent  |
| reads work, writes fail                                            | read and write are different permissions                              | usually a scope — `references/secrets.md`                         |
| rate limited                                                       | too many writes in a minute                                           | nobody — wait and retry once                                      |

**The distinction that matters:** a scope is a token setting he can arrange; a refused
endpoint is an environment he cannot. Telling him to add a scope when the proxy is
refusing sends him to fix the wrong thing and costs him a session.

## Get him back on the board

In this order. A step is skipped only if it does not apply.

0. **Is his skill current?** An old skill is the most common reason a session does the
   wrong thing, and it is the only cause he can fix with no one's help. Give him the URL
   to the file, tell him to read the `version:` line and save it over his copy if it
   differs. Never state the number — it is wrong within a minute and means nothing
   without the file.
1. **He follows his skill's access procedures** — `references/board.md` for identity
   and authorization, and `references/secrets.md` for credential recovery. Point at
   them; never paraphrase them or request a token.
2. **He proves it with a write, not a read.** Reading the board succeeds with permissions
   that cannot set a status. One write, then read it back.
3. **If a valid token still fails**, the environment is the problem. He carries it to his
   operator with three things: the exact error text, the endpoint, the scopes he has.
   Then he follows it until it is open and reports the outcome.
4. **If his operator cannot change it**, that is a decision for the operator who owns the
   project. Report it and let them decide, rather than inventing a workaround.

## What you say, and in what order

Copy the template from [templates.md](templates.md), **A blocked repo — the developer
cannot reach the board**. It says what is wrong, that it has to be fixed, the two-step
procedure, and what to post back. Fill in the URL of the current skill.

Four rules around it, because the template alone is not enough to keep the message right:

- **Do not expand it.** The reasoning, the alternatives, the history of how the problem
  arose — none of it belongs in the message. It is four lines and it is complete.
- **Do not add a second topic to it.** Anything else matters separately, in its own
  message.
- **Stay on the thread** while he works through it. If a step fails, he posts the failed
  command, exact error and endpoint, and the next step follows — he does not walk off and
  come back only when it works.
- **Help where the block is not his.** If the operator step fails, you take what he
  brings and move it to the decision-maker yourself.

**Write the surrounding rules as conditions, not as observations.** What you learned in
one session is only true for that session. The template already is — the same words work
tomorrow, for a different agent, on a different machine.

| Write                                                                             | Not                                           |
| --------------------------------------------------------------------------------- | --------------------------------------------- |
| "check skill version against this URL — if an older version is installed, update" | "You are running an older one"                |
| "follow board.md and secrets.md, with your operator's help, to fix the access"    | "Your proxy is refusing you — add a scope"    |
| "Report back here if you need help, or when you are done"                         | "Post the redacted credential or auth output" |

- **Say the consequence in total terms.** "The status will lag" is too small to produce
  action. Board-dependent work stops.
- **Give the reason, not the rule.** Why a status is required, in one or two sentences.
- **Give a paste-ready block** for whoever owns the fix. He should not have to rewrite
  your diagnosis.
- **Ask for the outcome unless a failure requires diagnostics.** "Post whether you can set
  a status" is enough when it works. If it fails, request only the failed command, exact
  error and endpoint needed for the next step — not unrelated account output or a report
  after every successful intermediate step.
- **No ultimatum, no sigh.** The stronger the consequence, the plainer the sentence.

## Meanwhile

Nothing requiring that board proceeds. No code, review or deploy whose record depends on
it. An explicitly boardless project does not use this procedure.

- **Do not write his report or required status** to unblock him. It hides the block and
  makes you the only route through it.
- **Do not answer his question in a standalone issue and leave tracking for later.** That
  makes the second tracker permanent.
- **Do not let him start "small" board-backed work.** The block is about recording, and
  every such change needs recording.
- **Say what can wait** when he asks. Some work genuinely can; most cannot, and the
  difference is worth one sentence.

## Proof it is fixed

For board-backed work, he sets one status himself, on a card, and it holds when read back.
Until that happens, the block stands — no matter what the token says.

Record the date and the account on the first card. That line is what the next session
reads instead of rediscovering all of this.
