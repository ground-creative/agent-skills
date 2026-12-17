# Repository standards

What we have agreed so far, and the file we edit when we learn something new. When a
repository disagrees with this, the repository's own standards document wins for
that project; this is the baseline a new repository starts from.

Grown from real failures: every rule below cost someone a broken site, a leaked
value, a wasted deploy or an invisible report.

## Every repository needs

| File | Purpose |
| --- | --- |
| `README.md` | What this is, how to run it, the checks, git flow, and *Where the work is planned* (board link + `Project` value) |
| `AGENTS.md` | Read `README.md` first, then take the role from `ROLES.md` |
| `CLAUDE.md` | `@AGENTS.md` pointer only — one source of truth |
| `ROLES.md` | Developer (skill, board, `dev`) versus Devops (host ops, no board); "not sure which role: ask first" |
| `.gitignore` | Environment files, uploads, runtime data, build output |
| `.env.example` | Every runtime key, what it does, what happens when blank |

Why each one earns its place: the README is the only thing that tells the next
person where work is planned; `ROLES.md` is what stops an agent doing the wrong
job; `.env.example` is what stops a key being undocumented until it breaks at 3am.

## Every site repository additionally needs

- **`docs/GUIDELINES.md`** — the site standard: what the site must be and how its
  features behave, each rule with its reason.
- **`scripts/`** — the executable checks named in the README, one per invariant the
  project wants enforced.

## The site standard

**Code organization**

1. Separate structure, logic, content and data, each with a home. `public/` is the
   only web document root — front controller and public assets, nothing else.
   Application code, templates, configuration, locales, scripts and docs stay
   outside it.
2. One value, one place. Enforce with a check, not with discipline.
3. Server-render first; client JavaScript only where it earns its keep.
4. Encode per output context. HTML text and attributes use
   `htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')`; JSON uses JSON
   encoding; URLs are validated and escaped. Validate input by type: allowlist,
   format, length.
5. No secrets, tokens or per-server values in code. Secrets and environment
   settings in `.env` (documented by `.env.example`); business facts in `config/`
   JSON. Never committed, never inside the served root. Cookies `HttpOnly`, `Secure`,
   `SameSite`; session id regenerated after login; CSRF token on every
   state-changing form — an origin check is not CSRF protection.
6. Security header baseline: CSP built around the assets actually used, including
   `frame-ancestors`; `X-Content-Type-Options`; HSTS on HTTPS; `Referrer-Policy`;
   `Permissions-Policy`; no directory listing; uploads never executable.
7. The repository is the source of truth; the live site is a deployment of it.

**Feature standards — the same implementation on every site**

8. Contact form: native HTML POST that works without JavaScript; server-side
   validation of every field; CSRF, honeypot and per-client rate limit (429), with
   the client address from the connection or configured trusted proxies only;
   CAPTCHA only when configured, and failing closed when mandatory; post/redirect/get
   on success; field-level errors that keep what was typed and are announced to a
   screen reader; a maximum submission size; staff notification only, from a verified
   domain, with the visitor as validated `Reply-To` and no raw input in mail headers;
   no automatic visitor email; on transport failure no false success, an
   understandable error, a retry and a redacted log entry.
9. Navigation and information architecture: hierarchy around visitor tasks, not
   company structure; the same hierarchy and ordering on every page, with localized
   labels; two levels where practical; `aria-current`; logo to home; footer carrying
   secondary, legal and contact links; a mobile menu that is a real button with
   `aria-expanded` and `aria-controls`, predictable focus, Escape to close, mouse,
   keyboard and touch; no dead ends. Acceptance: a stranger can find the offer and
   the next step unaided.
10. Endpoint convention: HTML forms post form-encoded and redirect; JSON APIs are
    POST-only with an origin allowlist and a rate limit; every endpoint enforces
    authentication where required.
11. Error handling: real 404, 405, 413, 429 and 500 pages; 405 carries `Allow`;
    JSON endpoints return structured JSON errors, not HTML; production never shows
    traces, paths or configuration; details go to logs outside the web root.
12. Uploads, where a site supports them: allowlisted types, server-side MIME check,
    maximum size, randomized names, stored outside the executable root, SVG
    sanitized or rejected.
13. Privacy and logging: collect only what the stated purpose needs; the privacy
    page states retention and deletion; application logs redact unnecessary personal
    data (the web server's own access logs are the accepted place for client
    addresses); marketing consent separate and never preselected.
14. Databases only when needed: prepared statements, never string-concatenated SQL;
    least-privilege accounts; credentials outside the web root and the repository.

**Cross-cutting**

15. Ship less: no framework, library, tracker or third-party service without a
    documented purpose; weigh performance, privacy and security; minimize external
    requests.
16. Accessibility: WCAG 2.2 AA; heading hierarchy, visible focus, no keyboard traps,
    contrast, labelled fields, meaningful link text, adequate touch targets, no
    horizontal scrolling, zoom-safe; tested with a real keyboard and a screen reader.
17. Performance: modern image formats with explicit dimensions, lazy below the fold
    and never the hero, subset local fonts, minified and cache-busted assets with
    long cache headers, a page-weight budget and Core Web Vitals targets, tested on a
    mobile viewport.
18. Locale behaviour: a default language; the visitor's choice persists through a
    proper cookie or account setting rather than being re-sniffed on every request;
    the switcher preserves the equivalent page; a missing translation falls back to
    the source language and `lang` names what was actually rendered; per-locale URLs,
    locale metadata, localized dates, numbers and currencies.
19. SEO: per-page title, description, canonical and `hreflang`, plus favicon, Open
    Graph and structured data; a sitemap of canonical indexable pages with accurate
    `lastmod`; generated `robots.txt`; staging that is access-protected rather than
    relying on `robots.txt`; 301s when URLs change; no broken internal links.

A site is not finished because PHP parses and checks pass. A real person must be able
to understand the business, navigate, find information and complete the intended
action.

## Where each responsibility lives

| Job | Where it belongs |
| --- | --- |
| Deploy, rollback, smoke test, host operations | Host documentation |
| Building and running tests, dependency policy, the git flow | The developer skill |
| What the site must be and how features behave | The repository's standards document |

## How this file changes

A rule is added when a real failure shows it was needed — not because it would be
good practice. When the same mistake appears twice, the fix belongs here rather than
in a card. Keep each rule to what the developer must do and the reason, and leave the
location of files to the repository's own README.
