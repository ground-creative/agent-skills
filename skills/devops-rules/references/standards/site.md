# The server-rendered site pattern

What a site must be and how its features behave. Not where files are — that is the
repository's README. Every rule here was paid for by a real failure.

This file is the one home of the rules for every server-rendered site. A repository's
`docs/GUIDELINES.md` is a verbatim copy of it plus `## This repository`; it is never
rewritten.

The standard is not tied to one language. Any server-rendered stack follows it — PHP,
Python (Django, Flask), Node (Express, Next with SSR, SvelteKit, Astro), Ruby, Java,
C#, Go. Typical on this host: HTML templates rendered on the server, PHP 8 for request
handling and data, CSS compiled to one stylesheet, JavaScript only where it earns its
keep.

## Structure

1. **Separate structure, logic, content and data, each with a home.** Markup holds
   structure only; application code holds request handling, validation, rate
   limiting, mail and services; one content file per language holds every visible
   string; business facts live in configuration, as data, never typed into code.
2. **The served root is the only served root.** One directory is the document root —
   front controller and public assets. Application code, templates, configuration,
   content and docs live outside it, so they cannot be fetched by accident.
3. **One value, one place.** Enforced by a check, not by discipline.
4. **Server-render first.** Client JavaScript only where it earns its keep: works
   without it, loads faster, is indexable. A crawler must receive the HTML — a
   client-only shell that renders in the browser does not meet this rule.

## Output and input

5. **Encode per output context.** HTML text and attributes through
   `htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')`; JavaScript and JSON
   through JSON encoding; URLs validated and escaped in attributes. Input validation
   by type — allowlist, format, length — not a single generic filter.

## Secrets and headers

6. **No secrets, tokens or per-server values in code.** Secrets and environment settings
   use the project's secret environment/store, documented by `.env.example` with empty
   values; business facts live in non-secret configuration files. Real values are never
   committed, placed inside the served root or supplied to model context. A PHP config
   containing a literal secret follows the same restrictions as `.env`; PHP execution is
   not a protection. Browser-delivered configuration and source maps are public. Follow
   [../secrets.md](../secrets.md) for redacted diagnostics, authorization and disclosure.
   Cookies `HttpOnly`, `Secure`, `SameSite`; session id regenerated after login; a CSRF
   token on every state-changing form — an origin check is not CSRF protection.
7. **Security header baseline.** CSP built around the assets actually used, including
   `frame-ancestors`; `X-Content-Type-Options`; HSTS on HTTPS; `Referrer-Policy`;
   `Permissions-Policy`; no directory listing; uploads never executable. A widget or
   third-party script needs its origins added deliberately, not `unsafe-inline`
   everywhere.

## The form

8. **The contact form is one defined flow, implemented the same way on every site.**
   Native HTML POST that works without JavaScript; server-side validation of every
   field; CSRF, honeypot and a per-client rate limit (429) with the client address
   from the connection or configured trusted proxies only; CAPTCHA always required
   on a public contact form, verified server-side with no skip path; missing, wrong
   or unverifiable answers fail closed. Post/redirect/get on success; field-level
   errors that keep what was typed and are announced to a screen reader; a maximum
   submission size. Staff notification only, from a verified domain, with the visitor
   as a validated `Reply-To` and no raw input in mail headers; no automatic visitor
   email. On transport failure: no false success, an understandable error, a retry,
   and a redacted log entry. Other public abuse-prone forms follow these anti-abuse
   controls. Authenticated forms require CSRF and authorization; CAPTCHA is additional
   where their documented abuse risk requires it. CAPTCHA never replaces validation,
   CSRF, authorization or rate limiting.

## Navigation and behaviour

9. **Navigation around visitor tasks, not company structure.** The same hierarchy and
   ordering on every page, with localized labels; two levels where practical;
   `aria-current`; logo to home; footer carrying secondary, legal and contact links;
   a mobile menu that is a real button with `aria-expanded` and `aria-controls`,
   predictable focus, Escape to close, mouse, keyboard and touch; no dead ends.
   Acceptance: a stranger can find the offer and the next step unaided.
10. **Endpoint convention.** HTML forms post form-encoded and redirect; JSON APIs are
    POST-only with an origin allowlist and a rate limit; every endpoint enforces
    authentication where required.
11. **Error handling.** Real 404, 405, 413, 429 and 500 pages; 405 carries `Allow`;
    JSON endpoints return structured JSON errors, not HTML; production never shows
    traces, paths or configuration; details go to logs outside the served root.
12. **Uploads, where supported.** Allowlisted types, server-side MIME check, maximum
    size, randomized names, stored outside the executable root, SVG sanitized or
    rejected.

## Content and language

13. **One source language, translations as data with a parity check.** The source
    locale is canonical; each other language is a data file; a script fails when keys
    diverge. A new language is a decision, not a copy-paste.
14. **Locale behaviour at runtime.** A default language; the visitor's choice persists
    through a proper cookie or account setting instead of being re-sniffed on every
    request; the switcher preserves the equivalent page; a missing translation falls
    back to the source language and `lang` names what was actually rendered;
    per-locale URLs, locale metadata, localized dates, numbers and currencies.
15. **Shared content has one home.** A block used on two pages is read from one
    source, never copied between them.

16. **The business content is the owner's, never invented.** What the business does,
    what it charges, the FAQ answers, what a chat assistant may say, which forms a
    visitor can send and where they go — that is supplied by the operator, not
    guessed. When a piece of work needs such a fact, the card raises it as one list of
    questions. Every offer the site states is real and every form works end to end.

## Discoverability and performance

17. **SEO.** Per-page title, description, canonical and `hreflang`, plus favicon,
    Open Graph and structured data; a sitemap of canonical indexable pages with
    accurate `lastmod`; generated `robots.txt`; staging that is access-protected
    rather than relying on `robots.txt`; 301s when URLs change; no broken internal
    links.
18. **Performance.** Modern image formats with explicit dimensions, lazy below the
    fold and never the hero, subset local fonts, minified and cache-busted assets with
    long cache headers, a page-weight budget and Core Web Vitals targets, tested on a
    mobile viewport.
19. **Ship less.** No framework, library, tracker or third-party service without a
    documented purpose; weigh performance, privacy and security; minimize external
    requests.

## Accessibility and privacy

20. **Accessibility to WCAG 2.2 AA.** Heading hierarchy, visible focus, no keyboard
    traps, contrast, labelled fields, meaningful link text, adequate touch targets, no
    horizontal scrolling, zoom-safe; tested with a real keyboard and a screen reader.
21. **Privacy and logging.** Collect only what the stated purpose needs; the privacy
    page states retention and deletion; application logs redact unnecessary personal
    data — the web server's own access logs are the accepted place for client
    addresses; marketing consent separate and never preselected. Which law applies
    (PDPA, GDPR, CCPA), who the controller is, the legal basis and the retention
    period per item are the operator's answers — the site is checked against them.

## Data

22. **A database only when needed.** Prepared statements, never string-concatenated
    SQL; least-privilege accounts; credentials outside the served root and outside the
    repository.

## The standard this serves

A site is not finished because it parses and its checks pass. A real person must be
able to understand the business, navigate it, find information and complete the
intended action.

## How this file changes

A rule is added when a real failure shows it was needed, not because it would be good
practice. When the same mistake appears twice, the fix belongs here rather than in a
card. A rule states what the site must do and why; where a file lives is the
repository's README.
