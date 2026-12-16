# HTML / CSS

## Values — never hardcode

- User-visible text and translations live in the project's copy/locale files, read through its helper — never typed into markup.
- Business facts (prices, company details, links) live in the project's config, not in the template.
- URLs and asset paths are built with the project's helper (`route_url()`, `asset_url()`); never a literal path. A hardcoded path breaks the moment the site moves.
- Environment-specific URLs/keys never belong in client-side code — anything shipped to the browser is public.

## Write — HTML

| Practice | Why |
| --- | --- |
| Semantic elements: `header`, `nav`, `main`, `article`, `section`, `footer` | structure and accessibility, not just styling hooks |
| One `h1` per page; headings in order without skipping levels | screen readers navigate by headings |
| Every `img` has a meaningful `alt` (empty `alt=""` only for decorative images) | accessibility |
| Every form control has a `<label>` tied by `for`/`id` | clickable, screen-reader friendly |
| Buttons are `<button>`, links are `<a>` | correct keyboard and semantics |
| `lang` attribute on `<html>` | screen readers use it |
| No inline `style="..."` or `onclick="..."` | keeps behaviour in JS and appearance in CSS |

## Write — CSS

| Practice | Why |
| --- | --- |
| Style the visual role, not the page: `.card`, `.btn`, `.muted` | reusable across pages |
| One stylesheet per concern, imported in order | predictable cascade |
| Use CSS custom properties for theme values (colors, spacing) | one place to change the theme |
| Mobile-first media queries (`min-width`) | simpler overrides |
| Never `!important` to win specificity — fix the selector | cascade stays predictable |

## Check

- Validate markup: https://validator.w3.org/nu/ on every changed page.
- Open the changed page in a browser and look at it. Never claim "looks right" without having looked.
- Run the project's own checks as its README names them.

## Never

- Type a sentence, price, URL or any business value directly into a template.
- Hardcode an asset path or URL.
- Leave inline styles or script handlers in markup.
- Ship a page you did not open in a browser.