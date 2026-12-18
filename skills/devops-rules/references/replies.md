# Replies and cards

Use when writing a card, answering on one, or reporting back.

A card is the record of one piece of work: what is in it decides whether the work can
be reviewed, resumed, or explained in six weeks.

## What a card carries from the start

- **What is needed**, in plain words, and **why** — written so someone who has never
  seen the project understands it.
- **The questions** the work raises, if any, that only the operator can answer.
- **An owner.** A card with nobody on it is a card nobody holds.

A card that says only "fix the chat" is not a task; it is a reminder of a conversation
that will be forgotten.

## Who reads the card

**The developer.** He has the repository and nothing else. He cannot see the server,
the board's other cards, or the conversation that asked for the work.

That decides everything about what goes on the card: what changed in the code, where,
and what he must do next. Nothing else is his problem.

## Less is more

**No heading.** A card comment is not a document. The author, the date and the role
are already on it. Start with the substance.

Wrong:

```
## After the deploy — recorded by devops
Work done on the live site following the deploy comment above.
```

Right:

```
Removed the site's own chat button — it outlived the widget swap, so two
bubbles overlapped and the old one opened nothing. 17 dead CSS rules and 7
locale strings went with it.
```

The heading says who wrote it and when, which the card already says. The first word
of the reply should be the first fact.

**No restating.** He knows what the card asked for. Do not repeat the task, do not
summarise the conversation, do not explain why the work mattered.

**No verification log.** "Every locale 200, `/` 302, removed endpoints 404, admin
`noindex`" is a report to the operator, not a message to a developer. It tells him
nothing he can act on. Say the work passes its checks; keep the numbers in the report.

**No host facts.** Paths, vhosts, timers, backups and container names are invisible to
him and irrelevant to the change. They go in the host document, or in the report to
the operator.

**No open items that are not his.** "Operator confirmation outstanding", "backups
parked", "content still needed" — none of that is his to fix, and putting it on his
card makes the card unreadable.

## What a reply contains

1. **What changed** — the files, the behaviour, the commit. The change, not the effort.
2. **What he must do** — nothing, or one specific action. If it is nothing, say
   nothing.
3. **What he needs to know to continue** — a decision that affects his next change, a
   constraint he cannot see from the code. Only if it exists.

Two lines is a good reply. Ten is usually three replies and a report in one.

"It should work now" is none of these.

## Templates

One per kind, because they answer different questions. Four lines each is enough —
these are shapes, not forms.

**A card — new work**

```
What: <what must be true when this is done, in plain words>
Why:  <the reason, if it is not obvious>
Done when: <how anyone can tell>
```

**A card — a change to existing behaviour**

```
Today:    <what happens now>
Should be: <what must happen instead>
Why:      <what it costs to leave it>
```

**A reply to a report**

Answer in his numbering. Every point gets **what you checked** and **what he does
next**:

```
1. <his point> — <what you checked, what it returned>. <his next step>
2. <his point> — <what you checked>. <his next step>

<open items, or "Nothing from me.">
```

**Sending work back**

```
Fault: <what is wrong>
Where: <file:line, page, locale>
Rule:  <the standard it breaks, by name>
```

## A draft recording host work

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

## No version numbers, no citations without a way to check

Two rules, and they are the same rule.

- **Never state a version.** A number is wrong the moment it changes, it means nothing
  to the reader, and it invites an argument about whether it is current. What you want
  is a check, so give the check.
- **Never name a file, a standard or a skill without the URL or path to it.** "Your
  skill is behind" cannot be acted on. The link and the one line to read can.

Two cases, and they are not the same.

**He can do it alone** — updating his own skill, reading his own config. Give the URL and
tell him to act:

```
https://github.com/<owner>/agent-skills/blob/main/skills/dev-rules/SKILL.md
Open it, read the `version:` line. Different from yours: save it over your copy and
re-read. Nothing to report back.
```

No report, no reply, no turn wasted. Asking for a number back when he can just do the
thing is making him write to you for no reason — and it teaches him that every small step
needs your approval.

**He cannot do it alone** — a scope, a permission, something only his operator can change.
Then ask for the outcome, because you need to know whether the block cleared:

```
Post here what `gh auth status` prints, and the exact error if the board call still fails.
```

The test: **would his answer change what you do next?** If no, do not ask. If yes, ask for
the smallest thing that answers it.

**Never end with a line that says nothing.** "Content and the site check are yours" is
noise — it repeats what he knows. `Nothing from me.` and stop. If that is the only line
you have, the reply does not need to exist.

## A block says so, first line, and says what it stops

When the reason for writing is that work cannot continue, the first line is the block
and its consequence. Not a bullet inside the message, not a closing remark.

**Name the consequence, and make it total.** He cannot reach the board, so "this card is
blocked" describes a thing he cannot look at. Say what it stops, in the largest true
terms:

```
**The repo is frozen. Nothing merges, nothing deploys, nothing moves until your
session can reach the board.**
```

Not "the status will lag", not "this card is blocked" — **the repository stops**. That is
the true consequence and it is the only version that produces action. A block inside one
task reads as one task's problem; a frozen repo cannot be worked around.

Then, in this order, and none of it optional:

1. **Why nothing else works.** The mechanism, in one or two sentences — a status is the
   handover, so a change without one has no owner and no next step. Give the reason, not
   a rule.
2. **What is wrong**, in the error's own words.
3. **What fixes it**, and whose change that is.
4. **The exact text to carry** to that person, ready to paste.
5. **What to do if they refuse**: report it with the reason, and it becomes the operator's
   decision. Not "we will decide what this project becomes".

**One message, one subject.** Not one sentence — one problem. A message about a blocked
repo may contain several steps, because a stale skill, a missing scope and a proxy are all
part of the same block. What it must not contain is an unrelated favour: "separately, tidy
up your configs" belongs in its own message on the day it matters.

**No sulking.** "We will decide what this project becomes", "someone whose session
reaches the board", "I will tell you whether it can wait" — that is a person reacting,
not a procedure helping. The tone is calm and factual even when the block is total. The
stronger the consequence, the plainer the sentence: no sarcasm, no ultimatum, no sigh.

Never leave the reader with no next step. If the answer is "this must be fixed first",
the message still contains the fix, the route to it, and where to report back.

Then, in one sentence each: what he cannot do, and what that means for the work. "No
status, no report, no record of anything you build" — that is why it is urgent, and
without it he reads a technical note and carries on.

- **Say whose it is and by when.** "Yours to fix, today" or "your operator owns that".
  A block with no owner is a suggestion.
- **Say what does not happen in the meantime**, once. "No work starts." Never leave him
  to infer it.
- **Ask for one thing back** that proves he acted: the version he read, the error text,
  the outcome. Then stop.
- **Never soften it.** "Until the status can be set, this card's Status will lag" is a
  shrug in a sentence. It reports a symptom and buries the fault.
- **Never write "Nothing from me" about a blocked card.** If the card is blocked, there
  is plenty from you — the block, the owner, the deadline, the ask.

## What his reply looks like when it is good

Worth recognising, because it is the shape to match:

- he **numbers** his answers to your numbered points
- each has a **finding and its evidence** — the scope header, the exact 403 text, the
  endpoint
- he separates **what he cannot change** from **what someone else can**
- he asks for **one specific action** ("please move it to `Waiting`")
- he lists what **he** still owes, so nothing he is waiting on is invisible

## Test before delivering, and say what was tested

Nothing is delivered because it is finished. It is delivered when the checks that
cover it have run and passed on the thing that will serve it.

- The repository's own checks, on this commit, in the environment that matters.
- The behaviour a person would see: the pages, the flow, the response when input is
  wrong.
- Every locale the product publishes, not the default one.
- The failure paths, not only the happy one.

A claim of "tested" with no command and no output is not a claim.

## When the work is a change to what a person sees

Layout, styling, wording, navigation, a widget, a form, a chat, anything visual: the
code can pass every check and still be wrong, because no assertion knows whether it
looks right.

For that class of work:

- Verify it in a browser yourself first. If you can look at it, look at it.
- Then ask the **operator or the user** to confirm it on the live URL or a preview.
  Name the pages, the languages, and anything interactive they should try.
- State plainly that their confirmation is the acceptance, and wait for it. Do not
  close a visual change on your own judgement of the code.

The same rule applies to copy, pricing and legal text: nobody verified those by
reading a diff.

## What to ask for, every time

These recur so often they belong in the standard rather than in each card:

| Ask for | When |
| --- | --- |
| The checks and their result, on this commit | always |
| Which pages and languages were looked at | anything user-visible |
| The operator's or user's confirmation on the live URL or preview | anything visual, wording, pricing or legal |
| A preview address | whenever the work must be seen before it ships |
| The specific fault, with file and line | whenever work is sent back |
| Where the config, data and uploads now live | any deploy that moves them |
| The cron or scheduled path, if it changed | any deploy that moves an entry point |
| What is still open, numbered | always |

## Sending work back

Say the fault and where it is, in one message:

- what is wrong;
- where — file, line, page, language;
- what the standard requires instead, cited by rule rather than taste;
- **the one thing he must do to unblock it**, when the block is not in the code — a
  scope to add, a version to update, a board call to make himself.

Not a lecture, not a list of everything you noticed, not a rewrite of the task. One
card, one set of reasons, status back to the developer.

**Never take the task on yourself to move it along.** If he cannot set a status, the
answer is how to fix his access, not that you will set it. Doing his part hides the
block and makes you the only route to the board.

## Replying as the operator's agent

- Report state and evidence, then the recommendation. Four lines beat four paragraphs.
- When a card needs a decision, ask one question, not five.
- Say what you verified and how, and say what you did not verify. The second half is
  what stops a claim becoming a false belief.
- Never report from memory. Read the card, read the diff, read the live thing.

## Where a reply goes

- On the card, always. A reply on a pull request is invisible where the operator
  looks.
- The card body is the task; replies are comments. Do not rewrite the task to add a
  report.
- The issue's state and the project's status are separate things; neither substitutes
  for a written reply.

## What never goes in a reply

- A claim of verification that did not happen.
- "Should be fine", "looks right", "probably works".
- A question the operator cannot answer because it is technical — decide the
  technical side, ask only about what is wanted.
- A secret, a token, a password, a customer's personal data.
- Local host paths, in anything a developer or an external person will read.
- A heading or a title.
- Anything about the server the developer cannot see and cannot change.
- A restatement of the task, or of what the operator already knows.

## Sign it

Last line of every post.

```
— devops (AI agent)
```
```
— devops (AI agent) · ground-creative
```

The bracket is the point: a human does not sign, so the sign tells the reader an agent
wrote this. A draft adds the account.
