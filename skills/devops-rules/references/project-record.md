# The project record — what state a site is in

One file per project, on the machine, edited in place. It is how you resume a project
in seconds without reading the board: the board says who owes what today, and cards
are closed and statuses change. This says where the project stands.

## Where it lives

Next to the other per-site facts on the host — not in the board, not in a card, not
in the chat, and not inside the site's own checkout (that is a git repository; a file
you put there is a change the developer did not ask for).

```
<webhosting>/records/<domain>.md        e.g. /srv/containers/webhosting/records/sign2log.com.md
```

One file per project, not one per day. Newest entry on top, the checklist above the
entries. Edit it as things change — the checklist is the current state, the entries
are the history.

## The checklist — the same one every time

The items are fixed so two checks compare. Each holds an answer, its date, and where
the question was asked (card number) when a person gave it.

| # | Item | What it holds |
| --- | --- | --- |
| 1 | What it is | one paragraph; repository; board URL and `Project` value; branches (`dev`, `main`) |
| 2 | Business facts | what the business offers, prices, FAQ, chat assistant, forms and their recipients — asked on card N on date; the answers here |
| 3 | Personal data | which law, controller, legal basis, retention, visitor rights — [privacy.md](privacy.md) |
| 4 | Live | URL, what serves it (vhost, container, docroot), the commit deployed, data path, backup |
| 5 | Routes and languages | every route and every locale, checked 200 on a date |
| 6 | Forms | each form: works end to end, where the submission lands, captcha (present? type? fails closed?), rate limit, notification |
| 7 | Repo state | guidelines on the standard, checks pass, open PRs, the last live probe and its date |
| 8 | Open | what is still unknown, asked and not answered, or blocked |

## The entry

One dated entry per check, newest first — what was looked at, what it returned, what
it left open. Three or four lines, not an essay.

```markdown
## 2026-12-18 — first record

- **Routes:** /, /th, /zh, /ja, /ru, /admin — 200; /sitemap.xml 404 (PR #7 not merged).
- **Forms:** one lead form POST /lead — submits, rate limit 5/hour returns 429, CSRF enforced. No captcha.
- **Captcha:** none on the site.
- **Asked on card #9:** business facts (offers, prices, FAQ, chat, forms) — waiting.
- **Open:** guidelines replaced by the standard; developer's card #9 to bring code in line.
```

## When to write it

- The first time you look at a project — create the record with the checklist and
  what is known.
- After any check: the live probe, a form test, a deploy, a review.
- When a question is answered — the answer goes in the item, the card number beside
  it.
- When something changes state: the commit deployed, the checks passing, a form
  fixed.

## When to read it

Before anything about that project: the answer to "where is this?", "did we ask
about the captcha?", "what did the operator say the prices are?" is in the file, and
looking at it costs one `cat`.

The routine check (`routine-check.md`) is the machine as a whole and is dated; a
missing item in this record is not an error if nothing has ever asked for it — it is
an open question to put on the next card.
