# Audit: finding what does not meet the standard

An audit is how drift is found before it becomes an incident or a rewrite. It is not a
card per item and not a lecture — it is a report with evidence, a short list, and a
recommendation for whoever is going to fix it.

Do this when asked "what can we do?", before a release that touches a lot, when
taking on a repository someone else built, and on the cadence the operator sets.

## How to audit

Read the code and the deployed behaviour, not the README's promises. Every finding
needs: what is wrong, where, which rule it breaks, and how you know.

Four passes, in this order — cheapest and most dangerous first.

### Pass 1 — things that leak or break security

- **Hardcoded values** that belong in configuration: keys, tokens, passwords, mail
  addresses, phone numbers, URLs, prices, company details. Search for the literal, not
  just the word "key".
- **Secrets in the repository or in history**, including in a comment and in a
  committed example file with a real value.
- **Committed environment files**, live configs, `.env`, dumps, backups.
- **Output not encoded** for its context, and input trusted without validation.
- **Cookie flags**: `HttpOnly`, `Secure`, `SameSite`, and whether the session id
  regenerates on login.
- **A state-changing form without a CSRF token**, or one relying on an origin check
  as if it were the same thing.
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

The audit report itself lives where you can find it next time — the host or the
repository record, dated — not in the board.

## Auditing things the standard does not name

When something in the codebase has no rule yet — a new pattern, a third-party
component, an integration — that absence is itself a finding: **this is unruled**. Say
so, write the rule with the operator, then audit against it. Do not invent a
preference and call it a standard.
