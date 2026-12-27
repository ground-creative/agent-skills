# Replies and cards

Use when writing a card, answering on one, or reporting back.

A card is the record of one piece of work: what is in it decides whether the work can
be reviewed, resumed, or explained in six weeks.

## What a card carries from the start

- **What is needed**, in plain words, and **why** — written so someone who has never
  seen the project understands it.
- **The questions** the work raises that only the operator can answer — all of them,
  in one list in the same post. Shared business data (prices, FAQ answers, company
  facts) is devops's to source from the operator and record; check the site and the
  repo first, ask only what neither answers.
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
him and irrelevant to the change. They belong in the appropriate environment record; the
operator receives only the relevant result in the report.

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

Every shape — a card for new work, a card for a change, a reply to a report, sending work
back, and the host draft — in one place: [templates.md](templates.md).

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
<URL of the current skill>
Open it, read the `version:` line. Different from yours: save it over your copy and
re-read. Nothing to report back.
```

No report, no reply, no turn wasted. Asking for a number back when he can just do the
thing is making him write to you for no reason — and it teaches him that every small step
needs your approval.

**When a failure shows the skill is wrong** — the developer did what the skill should
have prevented, or a procedure it gives is wrong or missing. Tell the operator what
failed and what rule is missing, wait for a yes, change the skill and bump its version.
Then give the developer the URL of the changed file and tell him to read the
`version:` line and save it over his copy if it differs — the wording above. A rule
added without telling him changes nothing on his side.

**He cannot do it alone** — a scope, a permission, something only his operator can change.
Then ask for the outcome, because you need to know whether the block cleared:

```
Post here whether you can set a status. If it still fails, include the failed command,
exact error and endpoint.
```

The test: **would his answer change what you do next?** If no, do not ask. If yes, ask for
the smallest thing that answers it.

**Never end with a line that says nothing.** "Content and the site check are yours" is
noise — it repeats what he knows. Do not close a reply with a filler line, an offer, or a
statement of what you are not going to do. If the last thing you have to say is real,
stop there; if you have nothing left to say, the reply does not need to exist.

The same goes for the empty placeholders a template invites: `Questions: none.`,
`Nothing from my side`, `Nothing to report`, `No open items`, a section left as
`—`. None of them is information. When there is nothing, there is no section and no
line.

## When the problem is not the answer

Some messages are not about the work at all — the reader is blocked, and the reply is the
unblock. That is a different job with its own procedure, and it lives in one place:

**[board-access.md](board-access.md)** — a frozen repository, an agent who cannot reach
the board, a credential only someone else can issue.

Do not improvise the shape of that message here. The rules it shares with every other
message are above: what he can act on, one problem per message, no version numbers, no
sulking, nothing that says nothing at the end.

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

| Ask for                                                          | When                                           |
| ---------------------------------------------------------------- | ---------------------------------------------- |
| The checks and their result, on this commit                      | always                                         |
| Which pages and languages were looked at                         | anything user-visible                          |
| The operator's or user's confirmation on the live URL or preview | anything visual, wording, pricing or legal     |
| A preview address                                                | whenever the work must be seen before it ships |
| The specific fault, with file and line                           | whenever work is sent back                     |
| Where the config, data and uploads now live                      | any deploy that moves them                     |
| The cron or scheduled path, if it changed                        | any deploy that moves an entry point           |
| What is still open, numbered                                     | always                                         |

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

## Two readers, two messages

**The operator** is in this conversation. He sees the board, the server and the
history. **The developer** sees the repository and the card, and nothing else.

Writing to one as if it were the other is the most common way to make a card
unreadable, so keep them apart.

| To the operator, in the conversation                              | To the developer, on the card                  |
| ----------------------------------------------------------------- | ---------------------------------------------- |
| What was done, how it was verified, what to confirm, what is open | What changed, the commit, what he must do next |
| The checks, the counts, the output                                | Nothing he cannot see or act on                |
| Host changes: timers, vhosts, backups, deployment                 | Nothing about the server                       |
| Anything visual, so he can look at it                             | —                                              |

**Shape, both of them.** Short lines, one point each. Lead with the answer or the
state, then the detail. No preamble, no title, no restating the question, no closing
summary.

**On a card, less is more.** No heading, no verification log, no restatement of the
task, no list of things that are not his. Two lines is a good reply; ten is usually
three replies and a report in one.

**What a reply to the operator is not.** Not a document. Not a lesson in something he
already knows. Not a tour of everything discovered. If a finding is not actionable now,
it goes in the audit record, not in the message.

## Where a reply goes

- On the card, always. A reply on a pull request is invisible where the operator
  looks.
- The card body is the task; replies are comments. Do not rewrite the task to add a
  report.
- Setting `Production` or `Done` also closes the backing issue under
  [board.md](board.md#finishing-ordinary-work); neither action substitutes for a
  written reply.

## What never goes in a reply

- A claim of verification that did not happen.
- "Should be fine", "looks right", "probably works".
- A question the operator cannot answer because it is technical — decide the
  technical side, ask only about what is wanted.
- A secret, a token, a password, a customer's personal data, or a credential fingerprint
  that could identify it. For secret work report only key name, environment, action and
  verification outcome. Disclosure response follows [secrets.md](secrets.md) without
  repeating the value.
- Local host paths, in anything a developer or an external person will read.
- A heading or a title.
- Anything about the server the developer cannot see and cannot change.
- A restatement of the task, or of what the operator already knows.

## Sign it

Last line of every card comment, pull request reply, draft body and direct operational
record.

```
— devops (AI agent)
```

```
— devops (AI agent) · ground-creative
```

A human does not sign a comment. The signature is there so nobody has to guess whether
they are talking to a person or an agent — the role says which job, the bracket says
agent rather than human.

A draft adds the account, because anyone with board access may touch it. No model name,
no tool name, no link. An approval-gated write reaches the board only after the operator
has seen its complete draft and said yes.
