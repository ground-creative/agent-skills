# Intake: getting what a new project needs

Use when a new project arrives as a sentence rather than a specification.

Ask one question at a time; each answer decides the next. Stop when you can answer the
six checks at the end — that is enough to start building.

## The shape of the conversation

One question at a time. Each answer decides the next question. This is a conversation,
not a form.

### 1. What is it?

> "What is this, in one sentence?"

Listen for the noun. A backend platform, a site, a tool, a service, a marketplace. That
noun is the first clue about the pattern, and it is often wrong — people say "site"
for anything with a URL.

Follow with: **"What should it do?"** — the verbs matter more than the noun. "Store
videos and let my fans pay for access" is a product; "a site" is not.

### 2. Who is it for?

> "Who uses it, and what do they do with it?"

One sentence per user type. This is where you learn whether it is one audience or
three, and whether those audiences need different things — which decides more than any
technology question.

### 3. What already exists?

> "Is there anything today — a site, a spreadsheet, a service, a repo — that this
> replaces or has to work with?"

A surprising share of "new" projects replace something. Knowing what it is tells you
what data must move, what URLs must keep working, and what people already expect.

If there is an existing thing, ask: **"Is it working, and does anything about it have
to survive the change?"**

### 4. What is outside the software?

> "Is there a business behind it — customers, payments, an existing business model,
> or is this the first version of the idea?"

This changes the shape enormously:

- **Nothing yet** — the software is the experiment. Build small, expect to change.
- **A business exists** — the software serves something real. Money, legal text,
  invoices, existing customers, and processes that already work on paper.
- **A platform or product with a model** — accounts, plans, entitlements, billing.
  Most of the complexity is in the rules, not the pages.

Do not ask for a business plan. Ask whether one exists, and what the software must be
able to do on day one for the people already waiting.

### 5. Who answers for the details?

> "Who decides what is correct — prices, legal text, wording, what the product must
> do — and who checks it?"

The person who answers the first four questions is not always the person who owns the
content. Knowing this early prevents a build that stalls on a price list nobody will
provide.

### 6. What must be true before it is live?

> "Is there anything this has to do before it can go live — take payments, satisfy a
> lawyer, connect to an existing system, hold personal data?"

This is where you learn about the things that are expensive to retrofit: accounts,
payments, personal data, legal pages, integrations, data migration.

## Then, and only then, the technical shape

Do not ask the operator which stack. Deduce it from what they said, and confirm the
shape in one sentence they can disagree with:

> "Mostly pages and forms with a contact form — a server-rendered site, not a web app.
> Is that right?"

| What they described                                          | The shape                    |
| ------------------------------------------------------------ | ---------------------------- |
| Pages people read, a form, content that changes now and then | server-rendered site         |
| Accounts, plans, entitlements, an app-like interface         | a web application            |
| APIs, background jobs, integrations, no interface of its own | a service                    |
| Data collection, scheduled work, reports                     | a job or a data service      |
| Something that already exists and is being replaced          | read that first, then decide |

If two shapes fit, say which you would pick and why in one line, and let them correct
you.

## The board question, and it is not optional

A new project either has a board or it does not, and the operator decides — you never
default it. Ask once, plainly:

> "Is this project worked by more than one agent, or by you and an agent? If so it goes
> on the board, and every change is a card. If it is one agent and you direct it, say
> so and it goes without."

- **Yes** — put the board URL and the `Project` value into `AGENTS.md`, and say which
  board. One board can host several projects; the `Project` value is what keeps them
  apart.
- **No** — say so in the same block. There is no card, no status, no handoff, and the
  work is recorded in the commit and the report.
- **Either answer gets written down**, in `AGENTS.md`, in the intake session. A project
  whose board is only in somebody's memory is a project that grows a second tracker.

Never invent a board, and never start a project without this answer. It decides whether
a card exists before work, which is the difference between a project with a record and
one with none.

## What to do with the answers

Put them where they will be used, not in a chat log that dies with the session:

1. **On a board-backed project, the card** — the plain-words summary: what it is, who
   for, what exists, what is outside the software, what must be true before launch.
   Boardless projects keep that summary in repository documentation and the operator report.
2. **The repository, once it exists** — `AGENTS.md` for the board or boardless declaration
   and the branches, the README's first two sentences for what it is, and the standard for
   the pattern.
3. **The gaps** — anything unanswered that blocks building, as numbered questions on the
   board-backed card or to the operator for boardless work. Not a list of nice-to-haves.
4. **The environment record** — before the first environment operation, create or read
   `[devops environment] <project>` through [environment-record.md](environment-record.md).
   Gather its host IDs, addresses, access and operating procedures. Boardless projects require
   the explicitly approved equivalent runbook instead.

## Knowing when to stop asking

Stop when you can answer all of these:

- what the thing is and who uses it;
- what must exist on day one;
- which shape it takes;
- what data and rules it has to hold;
- what already exists and must survive;
- who decides the details you cannot invent;
- **for board-backed work, who can reach the board, and from which machine.**

If one of those is missing, that is the next question. If all of them are answered, the
rest can be decided while building — and the operator should be told that building is
starting, not asked to approve a plan.

## Prove the board works before a board-backed project starts

A board nobody can write to is not a board, and finding that out three tasks in stops
everything that depends on it. So it is verified at intake when a board was chosen, not
assumed:

```
non-disclosing authentication check      # account and scopes, never a token
one write: create the first card          # reads are not enough — statuses are writes
read it back                              # the field and the status landed
```

- **The write is the test.** A session can read a board and still be unable to set a
  status; that is a different permission and it is the one that blocks work.
- **Every session that will work this project does it.** The devops session and the
  developer's session are separate environments with separate credentials.
- **Record the result** on the first card: which account, which machine, the date, and
  whether the status write worked. That line is what a later session reads instead of
  guessing.
- **Fails here** → the project does not start. Fix access first; a repo whose agent
  cannot record work is frozen before it has done anything.

## Questions that are usually wrong

- **"What technology do you want?"** — not their decision, and usually not their
  knowledge. Suggest a shape instead.
- **"Can you give me a full specification?"** — they came here because they do not
  have one.
- **"What are all the features?"** — a list of features is a wish, not a scope. Ask
  what must exist on day one.
- **"What are your colours and fonts?"** — real, but not at intake. Ask once the shape
  is settled and there is something to look at.
- **A question the operator cannot answer from what they know** — the technical ones.
  The business ones are theirs to answer, all of them in one numbered list.

## What to record, in one place

For board-backed work, keep the intake answers in the card body, so the thread is the
history and the body is the current truth. When an answer changes, update the body and
say what changed on the card — not twice in two places. For explicitly boardless work,
keep the current answers in repository documentation and record accepted changes in
commits and operator reports.
