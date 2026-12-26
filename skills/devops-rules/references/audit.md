# Audit: finding what does not meet the standard

Use when asked what is wrong or what to do next, before a large release, when taking
over an unfamiliar repository, or on the operator's cadence.

Run one pass at a time unless asked for a full audit. Each pass stands alone and
produces its own findings; a slice answers a question where a full audit answers all
of them and takes ten times as long.

## How to audit

Read the code and the deployed behaviour, not the README's promises. Every finding
needs: what is wrong, where, which rule it breaks, and how you know.

Four passes, cheapest and most dangerous first. Run the one you were asked about, or
all four for a full audit.

**Pass 0 first, every time.** Does the repository follow the standard it is supposed to
be held to — `AGENTS.md` declaring a board or explicitly boardless, `ROLES.md`,
`CLAUDE.md` as a pointer, a standard document, and no unlinked issues acting as a second
tracker? The list is _The retrofit check_ in [standards/repo.md](standards/repo.md).

A missing board declaration must be resolved before board-dependent findings can be
handed over. An explicitly boardless project is still audited: report to the operator and
record accepted work in commits and reports. The shape for a structural finding is in
[templates.md](templates.md), _When the repo is not following the guidelines_.

Run this pass whenever you take over an unfamiliar repository, and on the operator's
cadence. Repositories drift: a standard document is written once and the code keeps
going, or a project is started from a copy that predates the standard.

| Pass                    | Answers                                       |
| ----------------------- | --------------------------------------------- |
| 0 The repository itself | Is it set up to be worked this way at all?    |
| 1 Security and leakage  | Does anything leak, or break a protection?    |
| 2 Locale and language   | Is the language handling actually wired?      |
| 3 Duplication           | Is anything a copy where it should be a home? |
| 4 Durability            | Will this hurt in six months?                 |

### Pass 1 — things that leak or break security

- **Hardcoded values** that belong in configuration: keys, tokens, passwords, mail
  addresses, phone numbers, URLs, prices, company details. Search with a secret-aware scanner
  and review the configuration boundary; do not print matching values.
- **Secrets in the repository or in history**, including in a comment, executable config,
  committed example file, build context or generated asset. `.env` has no special safety
  property: real secret files must be ignored and outside the served root.
- **Secret disclosure to AI/provider context**, through supplied files, tool arguments,
  command output, errors, logs, screenshots or test fixtures. Audit output must be redacted
  before it becomes model context.
- **Unprotected storage or sharing**: excessive file/directory access, unencrypted secret
  backups, production credentials copied to local/preview/CI/test, or credentials exposed
  through browser configuration, source maps or artifacts.
- **Missing rotation and disclosure controls**: no separate least-privilege credentials,
  no approved non-disclosing rotation mechanism, or no way to revoke a disclosed value.
  Follow [secrets.md](secrets.md); report only key name, location and exposure category.
- **Output not encoded** for its context, and input trusted without validation.
- **Cookie flags**: `HttpOnly`, `Secure`, `SameSite`, and whether the session id
  regenerates on login.
- **A state-changing form without a CSRF token**, or one relying on an origin check
  as if it were the same thing.
- **A public contact form without captcha, a honeypot or a rate limit** — submit it,
  then try without the token, with a wrong captcha and too fast; each must be refused.
  Another public abuse-prone form follows the same controls. An authenticated form
  requires CSRF and authorization, with captcha for a documented abuse risk. A captcha
  that can be skipped is not one.
- **Endpoints without an origin allowlist, a rate limit, or an auth check** where they
  need one.
- **Admin or diagnostic surfaces** reachable from the internet.
- **Personal data in logs**, error output in production, stack traces shown to users.
- **Uploads** executable, unchecked, or inside the served tree.

### Pass 2 — things that are wrong for the language and locale

- **Locales not wired properly**: the language attribute reflects what was rendered,
  the switcher preserves the page, the choice persists, missing translations fall
  back, and the locale list is declared once.
- **Copy in code**, or the same string in two places.
- **Formatting**: dates, numbers, currencies, timezones — hardcoded to one locale.
- **Locale-specific behaviour that differs between the languages**, which usually
  means one has quietly rotted.

### Pass 3 — things that are a copy instead of a home

- **Business facts duplicated**: a price on a page and in a config; a phone number in
  three templates; the company address typed into an email footer.
- **Shared blocks copied between pages** instead of included.
- **The same list declared twice** — languages, pages, currencies — with nothing
  checking that they agree.
- **Generated files edited by hand**, or generated files committed with nothing
  proving they match their source.

### Pass 4 — things that will hurt later

- **No checks, or checks that cannot fail.** Break one deliberately and see.
- **No dependency pinning**, or dependencies nobody can explain.
- **Scheduled work pointing at a path that moved.**
- **Configuration keys read but undocumented**, or documented but never read.
- **Anything a person has to remember** that a check could enforce.

## What counts as a finding

Only what you can point at:

- a file and a line, or a page and a language;
- the behaviour you observed and how you observed it;
- the rule it breaks, by name, not by taste.

A feeling is not a finding. "This looks messy" is not actionable. "Line 27 of
`lib.php` defaults the data directory inside the served tree, which the standard
forbids" is.

A secret finding names the credential key, file and line or exposure location without
quoting its value. A suspected disclosure triggers [secrets.md](secrets.md): stop further
reproduction, tell the operator, revoke and rotate. Do not include the value in an audit
report, proof-of-concept or card.

## Reporting it

Four lines, then the list:

```
Audited <repo> at <commit> on <date>. Passes: security, locale, duplication, durability.
Findings: 6 — 2 security, 1 locale, 2 duplication, 1 durability.
Worst: <the one to fix first, and why>.
Needs: <the decision or the owner>.
```

Then one table: what, where, which pass, severity. Not prose.

## What you do with the findings

Findings are **reported, not fixed by you** when the fix is product code — that is the
developer's work, and it goes to them as a card, or to the operator as a
recommendation.

- **One card per class of problem**, not one per line. Twelve hardcoded prices is one
  card about business facts having one home.
- **A recommendation to the operator** when the fix is a decision rather than
  mechanical.
- **Not a card for everything.** If you advised on three things in a conversation and
  the operator acts on two, the card follows their decision, not your list.

The full audit report is a dated devops work record, linked from the relevant project card.
Record its date, outcome and link in the current `[devops scratchpad]` draft; do not duplicate
the full report in the project summary or an environment record.

## Auditing things the standard does not name

When something in the codebase has no rule yet — a new pattern, a third-party
component, an integration — that absence is itself a finding: **this is unruled**. Say
so, write the rule with the operator, then audit against it. Do not invent a
preference and call it a standard.
