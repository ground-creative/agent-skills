# HTML, CSS and the browser — the operations lens

The developer's `dev-rules/references/languages/html.md` says how to write it. This says
what you check before it goes live, and what breaks after.

## Validate before it ships

- **Every page through the real server**, not a file opened from disk. A page that works
  from `file://` proves nothing: no CSP, no cookies, no redirects, no server headers.
- **The browser console, on every locale.** One locale loads an asset the others do not.
- **The network tab, not the page.** A blocked request renders an empty element and no
  error, so the page looks fine while a dependency never arrived.

## What reviewing a diff must catch

- **A blocked resource.** A security policy, a cross-origin rule or a mixed-content
  upgrade turns a script or a font off. It fails silently and looks like a layout bug.
- **A visible string not in the locale files.** Hardcoded text is a page that is
  half-translated.
- **A form without its server-side validation.** Client validation is convenience, never
  the check.
- **An asset reference to a file that does not exist yet** — the diff adds the reference
  and forgets the file, or the reverse.
- **A layout that depends on a third party's script loading first.** When it is slow or
  blocked, the page is broken rather than degraded.
- **A removed element that CSS or JS still references.** Harmless until it throws.

## After it ships — what only a browser shows

- **Every locale, the switcher, and one interaction.** Not "the home page loads".
- **A widget, a map, a chat, an embed** — these are the things code review cannot verify
  and checks cannot assert. Look at them, then ask a person to confirm.
- **The 404 path, and a wrong input.** The failure paths are where the awkward UI shows.
- **A cold load.** A cached second load hides the slow first one.

A page can pass every check and still be wrong, because no assertion knows whether it
looks right. That is what the operator's confirmation is for, and it is not a formality.

## Never

- Never call a visual change verified because the code is correct.
- Never test only the default locale.
- Never ship a form whose only validation is in the browser.
