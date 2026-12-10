# PHP

Our PHP projects are server-rendered sites: pages the visitor receives as HTML,
with a small amount of code behind them. One reference implementation exists and
is worth reading before building another — the Jinda site, whose structure this
file describes.

## Shape

```
<project>/
├── site/                  everything that runs
│   ├── router.php         front controller: URL in, page template out
│   ├── pages/             one file per routed page, semantic markup only
│   ├── config/            facts the site states (routes, menus, company details)
│   ├── locales/<lang>/    visible copy, as JSON, one directory per language
│   ├── includes/          shared runtime and reusable partials
│   └── assets/            CSS, JavaScript, images — files a browser requests
├── scripts/               the checks
└── docs/                  the rules for maintaining it
```

**The separation is the point**, and it is the thing most often collapsed:

| Concern                    | Lives in                              |
| -------------------------- | ------------------------------------- |
| what a page says           | `locales/<lang>/*.json`               |
| what a page is             | `pages/*.php`                          |
| facts about the business   | `config/`                              |
| how it looks               | `assets/css/`                          |
| how it behaves             | `assets/js/`                           |
| which URL is which page    | `config/routes.php`                    |

A page template that contains a translated sentence, a phone number and a CSS
class has put four things in one place and can be changed for only one of them.

## Rules that matter

**Every internal link goes through a helper, never a literal path.**
`route_url()` for a page, `localized_url()` for the same page in another language,
`asset_url()` for a file. A hardcoded `/en/contact/` breaks the day the route moves
or the deployment gains a base path, and it breaks silently.

**Translated content is read, never typed into a template.** `trans()` reads it,
`e()` escapes it. A string typed into a page template exists in one language and
is invisible to whoever adds the next one.

**Facts live in `config/`, copy lives in `locales/`.** A number that is identical
in every language is not copy — it is a fact, and it belongs in one place with
every locale reading it. A price typed into `home.json` is unformattable per
language and unreachable by a price change.

**Escape on output, not on input.** `e()` at the point of printing. Filtering on
input loses data and does not protect the next output path.

**No SQL string concatenation.** Prepared statements, parameters. Always,
including for values you believe are safe.

**Configuration comes from the environment, not from the source.** The app reads
its server-specific values from `.env`; `.env.example` documents every key. A
path or a key typed into PHP is a value that cannot differ between servers.

**A missing configuration is an error, not a default.** If the app cannot run
without a value, it stops with a message naming the key. Silently defaulting is
how a staging database gets emailed from production.

## Checks

At minimum, both of these and whatever else the project defines:

```bash
find . -name '*.php' -print0 | xargs -0 -n1 php -l   # syntax, every file
php scripts/check-locales.php                        # translations in step
```

The second is the one people skip. It proves every key exists in every language
and that placeholders match, which is exactly the class of bug a human review
misses.

## Never

- `<?php` closing tag at the end of a file that is only PHP. Whitespace after it
  reaches the browser and breaks headers.
- A translated sentence in a page template, or a business fact in a locale file.
- A hardcoded URL path or asset path.
- String-concatenated SQL.
- A secret, a path or a key typed into PHP instead of read from the environment.
- A page that exists but is unreachable, or a route with no page.
- `var_dump`, `print_r` or a debug statement left in a commit.
