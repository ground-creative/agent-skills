# When an agent cannot reach the board

One scenario, one file. Everything else points here.

It is the most expensive failure this workflow has: an agent that can write code but
cannot record it freezes the repository, because a change with no status has no owner and
no next step. It lands and nobody knows it is there.

## How it shows up

The agent works in a **repository issue** instead of a card. That is the first sign, and
it is easy to miss because the issue thread looks like a normal conversation.

- He posts a report, a question or a plan on an issue.
- He says he cannot set a status, cannot read the project, or cannot reach the API.
- He asks you to move a card for him.
- He "will record the answer here" and there is no there.

Any of those: check his access before you answer the question. The thread is the finding,
not a workspace.

## Diagnose it in one step

Ask which of these he gets, and do not guess between them — they have different fixes and
only one of them is his:

| What he reports | What it is | Who fixes it |
|---|---|---|
| no token, or 401 | expired or revoked credential | **he does** — `references/setup.md` |
| `insufficient_scopes`, or a scope missing from `gh auth status` | the token lacks `repo` / `project` / `notifications` | **he does** — `references/setup.md` |
| 403 saying the API or GraphQL "is not available from this session" | a proxy or sandbox refusing the endpoint **before the token is read** | **his operator** — no token helps |
| 404 on the repository | almost always authentication | **he does** — check `gh auth status` first |
| reads work, writes fail | read and write are different permissions | usually a scope — `references/setup.md` |
| rate limited | too many writes in a minute | nobody — wait and retry once |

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
1. **He runs the setup steps in his own skill** — `references/setup.md`, which has the
   token block word for word. Point at it; never paraphrase it.
2. **He proves it with a write, not a read.** Reading the board succeeds with permissions
   that cannot set a status. One write, then read it back.
3. **If a valid token still fails**, the environment is the problem. He carries it to his
   operator with three things: the exact error text, the endpoint, the scopes he has.
   Then he follows it until it is open and reports the outcome.
4. **If his operator cannot change it**, that is a decision for the operator who owns the
   project. Report it and let them decide, rather than inventing a workaround.

## What you say, and in what order

The subject is **his problem, in his terms** — he cannot reach the board. Not "this card
is blocked": he cannot see the card, so that names a thing he cannot look at.

**Write it as a procedure, not as observations.** You know from this session that his
skill is old, that his token has no scopes, that a proxy refuses him. A message that
states those as facts is only true today and only for him — a fresh session reading the
same words would be inventing. State the condition and the check instead, so the message
is still correct in a month, for a different agent, on a different machine.

```
**This repository is frozen. Without board access no work moves forward — this has
to be fixed before anything else.**

<why nothing else works — the status is the handover>

**Follow the procedure to fix it.**

**1. Check your skill version.** Open <URL> and read the `version:` line. If yours
differs, save it over your copy and re-read it.

**2. Fix the board access.** Follow `references/setup.md` in your own skill — the token
block and the scopes. Do it with your operator; the token is theirs to issue. If a valid
token still fails, the block is in the environment, not the token, and that is also
theirs.

**Do this on the thread.** He runs, you read. If something fails, he posts the command
and the error, and the next step follows here — he does not walk off and come back only
when it works.
```

| Write | Not |
| --- | --- |
| "Check your skill version against this URL" | "You are running an older one" |
| "If a valid token still fails, the block is the environment" | "Your proxy is refusing you" |
| "Follow `references/setup.md`" | "Run the token block, it needs repo, project, notifications" |
| "Report what `gh auth status` prints" | "Post the version back" — when he can act alone |

- **Say the consequence in total terms.** "The status will lag" is too small to produce
  action. The repository stops.
- **Give the reason, not the rule.** Why a status is required, in one or two sentences.
- **Give a paste-ready block** for whoever owns the fix. He should not have to rewrite
  your diagnosis.
- **Ask for the outcome, never for diagnostics.** "Post whether you can set a status"
  — one line, and it means fixed. "Post what `gh auth status` prints" makes him come back
  with output for a fix he can make himself, so you can look at it. A developer does not
  report in the middle of fixing; he reports when it works.
- **No ultimatum, no sigh.** The stronger the consequence, the plainer the sentence.

## Meanwhile

Nothing proceeds. No code, no review, no deploy.

- **Do not do his side of the board** to unblock him. It hides the block and makes you
  the only route through it.
- **Do not answer his question in the issue and leave tracking for later.** That makes
  the wrong place permanent.
- **Do not let him start "small" work.** The block is about recording, and every change
  needs recording.
- **Say what can wait** when he asks. Some work genuinely can; most cannot, and the
  difference is worth one sentence.

## Proof it is fixed

He sets one status himself, on a card, and it holds when read back. Until that happens,
the block stands — no matter what the token says.

Record the date and the account on the first card. That line is what the next session
reads instead of rediscovering all of this.
