# PHP

Open this when picking the pattern for a new project or when writing PHP in an
existing one, so the code matches the standard shape. Use for server-rendered
sites. A project that already has a different shape follows its own README.

## Shape

```
<project>/
├── site/
│   ├── router.php
│   ├── pages/             one file per routed page
│   ├── config/            routes, menus, company details
│   ├── locales/<lang>/    visible copy, JSON
│   ├── includes/
│   └── assets/            css, js, images
├── scripts/
└── docs/
```

| Concern | Put in |
| --- | --- |
| what a page says | `locales/<lang>/*.json` |
| what a page is | `pages/*.php` |
| business facts | `config/` |
| appearance | `assets/css/` |
| behaviour | `assets/js/` |
| URL to page | `config/routes.php` |

## Write

- Build every internal link with a helper: `route_url()`, `localized_url()`,
  `asset_url()`. Never a literal path.
- Read translated copy with `trans()`; escape it with `e()`. Never type a
  sentence into a template.
- Put facts in `config/` and copy in `locales/`.
- Escape at output with `e()`. Never filter on input.
- Use prepared statements with parameters. Never concatenate SQL.
- Read server-specific values from `.env`; document every key in
  `.env.example`.
- Make a missing required value an error that names the key. Never default
  it.

## Check

```bash
find . -name '*.php' -print0 | xargs -0 -n1 php -l
php scripts/check-locales.php
```

Run both, plus whatever else the project defines.

## Never

- Close a file that is only PHP with `?>`.
- Put a translated sentence in a template, or a business fact in a locale
  file.
- Hardcode a URL or asset path.
- Concatenate SQL.
- Type a secret, path or key into PHP.
- Add a page with no route, or a route with no page.
- Leave `var_dump`, `print_r` or a debug statement in a commit.
