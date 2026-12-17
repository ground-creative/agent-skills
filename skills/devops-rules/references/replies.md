# Replies and cards

A card is the record of one piece of work. What is in it decides whether the work can
be reviewed, resumed, or explained to the operator six weeks later. Everything here
comes from a reply that was missing something.

## What a card carries from the start

- **What is needed**, in plain words, and **why** — written so someone who has never
  seen the project understands it.
- **The questions** the work raises, if any, that only the operator can answer.
- **An owner.** A card with nobody on it is a card nobody holds.

A card that says only "fix the chat" is not a task; it is a reminder of a conversation
that will be forgotten.

## What every reply must contain

Four parts, in this order. A reply missing any of them is not a reply.

1. **What was done.** The change, not the effort.
2. **How it was verified.** The checks that ran and passed, and what was looked at.
3. **What the operator must confirm**, when the work has something only a person can
   judge — a layout, wording, a flow, a decision.
4. **What is still open** — questions numbered as they are on the card, or
   `Questions: none.`

"It should work now" is none of these.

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
- what the standard requires instead, cited by rule rather than taste.

Not a lecture, not a list of everything you noticed, not a rewrite of the task. One
card, one set of reasons, status back to the developer.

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
