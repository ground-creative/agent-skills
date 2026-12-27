# Check a developer's change, then merge

Use when deciding whether a change is ready to merge.

Merging unverified work into the branch that releases is the one mistake that reaches
people. Follow the steps in order; stop at the first one that fails.

## Before you read the code

Confirm the change is reviewable at all:

1. On a board-backed project, the card exists, is assigned, and its body says what is
   being changed. On an explicitly boardless project, the operator's direction and the
   repository's declared task supply that scope instead.
2. On a board-backed project, the developer's answer is **on the card**, not only on the
   commit or pull request. If it is on the PR only, say so and stop. A boardless project records
   the verified result in its commit and operator report.
3. A branch PR targets `dev`, never `main`. A release PR promotes `dev` into `main`.
4. The repository's checks ran on this commit and passed.
5. **The repository is still on the standard.** Open standalone issues acting as second
   trackers, open pull requests nothing tracks on a board-backed project, agent files
   missing or rewritten. A review is the cheapest place to catch drift, because you are
   already in the repository: check it every time, not only when asked. Procedure:
   [board.md](board.md), _Checking activity_.

Any missing review prerequisite goes back with the specific gap: as an approved
developer-facing reply on a board-backed card, or in the operator report for boardless work.

## Read the diff, not the description

The description is what the developer believes they did. The diff is what they did.

- Does the diff contain anything the card did not ask for? Scope creep goes back —
  even good changes, because unreviewed work in a released branch is a liability.
- Does it touch things outside its area — build files, dependencies, unrelated
  modules, the standards document itself?
- Are the standards obeyed? Structure, secrets, output encoding, checks, in the
  pattern the project uses. Cite the rule that is broken, not a preference.
- Do the checks measure what the card claims? A check that cannot fail proves
  nothing; break it once, in your head, and see whether it would notice.
- Is documentation updated in the same change? A new config key, route or step with
  no doc is an undocumented feature.

## Verify behaviour where it will run

Before accessing a preview or running environment, complete
[environment identity and access](environment.md). Use the selected project's environment
record; code-only diff review does not require a host connection.

Not on a local server, not on a colleague's machine. On the thing that behaves like
production, through the real web server, with the real configuration path.

- Every locale the product publishes, not the default one.
- Every endpoint the change touches, including the failure paths: no token, wrong
  method, oversize body, missing configuration.
- The admin or back office, if the change can affect it.
- The generated artefacts — sitemap, feeds, static output — if the change feeds them.
- The pages a person would actually look at. If you can see it, look at it before
  asking anyone else to.

If the project has a preview mechanism, use it. If it does not, that absence is
itself a finding.

### A form, when the change touches one

Check it end to end on the running server, never by reading the handler.

- Submit it as a visitor would. A 200 is not success: the redirect or confirmation
  happens and the submission arrives where it should — a row, an email, a log line.
- Failure paths return a refusal, not a success: no CSRF token, wrong method, wrong
  content type, oversize body, missing configuration.
- A rate limit exists and answers 429; the client address is the connection's, or a
  configured trusted proxy's — not a client-supplied header.
- **CAPTCHA on a public contact form:** verify with the provider's test or local
  credentials that a valid solve passes; missing, wrong and unverifiable solutions
  are refused. A captcha that can be skipped is not one. Another public form follows
  its documented abuse controls; an authenticated form needs CSRF and authorization,
  with captcha where its documented risk requires it.
- The notification email leaves from the site's verified domain, with the visitor
  only as `Reply-To`; a transport failure shows an error and no false success.

## Who runs the check

By default the developer runs his own checks and reports on the card, and you verify
on the running server what the repo cannot show and read the diff.

When the operator asks you to check something yourself — a form, a page, a captcha, a
route — run it and report the result to the operator; that is a request to devops, not
a card for the developer.

## Merge

Merge only when all of these hold:

- the card's claim matches the diff;
- the checks pass on this commit, in the environment that matters;
- the standards are met;
- behaviour is verified where it will run;
- nothing in the diff is outside the card.

Merge a review-first branch PR into `dev` only when all of these hold and review before
integration was requested. The release direction is `dev` into `main` by pull request; a
merge is not delivery — it is permission to deploy. If the operator directs a different
direction, that is their call; make sure the thing landing on `main` still meets the
conditions above, because `main` is what gets deployed and people will use it.

If a condition does not hold, return the specific fault and where it is through the
project's review channel. One review, one reason set. The same class of fault twice means
the standard needs a rule, not a third reminder.

## After the merge

- Deploy from `main` and smoke test (see the deploy order in the skill body).
- Move a board-backed card to `Production` when the deployed change is verified live,
  or to `Done` when it is finished without going live; close the backing issue in the
  same completion action via [board.md](board.md#finishing-ordinary-work).
- Report to the operator: commit, what you verified, and what remains.

## What is never a reason to merge

- "The deadline."
- "The checks are probably enough."
- "It worked on their machine."
- "The diff is too big to read."
- "I will verify after it is live."

Each of those is how a broken release reaches production, and each has a card-shaped
answer instead.
