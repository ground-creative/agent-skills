# PHP

## Values: config vs env — never hardcode

Anything that can change between environments or that someone outside the code needs to see must live outside the code:

| Kind of value                                                                     | Where it lives                                                                   | Example                       |
| --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ----------------------------- |
| Secret (API key, DB password, token)                                              | environment/approved secret store; `.env` locally where used, never committed    | `DB_PASSWORD=`                |
| Environment-specific setting (URL, port, debug flag, feature toggle)              | `.env`                                                                           | `APP_URL=https://example.com` |
| Business fact / content the site displays (prices, company details, feature list) | a config file the project reads, not a PHP literal                               | `config/company.php`          |
| User-visible text, translations                                                   | a locale/copy file, read through a helper — never a string typed into a template | `locales/en/messages.json`    |

Rules:

- **Never hardcode** a value that belongs in any of the rows above. Not in PHP, not in any language. One value, one place.
- A missing required `.env` key throws an error that names the key. Never silently default a secret or a URL.
- `.env` is in `.gitignore`. `.env.example` has every key, empty values, and what each does.
- `.env` is not automatically safer than `config.php`. Both are plaintext files: keep them
  outside the document root, outside committed source, and restricted to the runtime account.
  A PHP config containing a literal secret follows the same disclosure rules as `.env`.
- Load environment values through one settings module. PHP execution is not a disclosure
  control: web-server misconfiguration, backups, diffs, errors and logs can expose either file.
- For redacted diagnostics, AI disclosure and secret authorization, follow
  [../secrets.md](../secrets.md).
- When in doubt which one: env = per-environment/secret, config file = business data the code reads. If it changes often and feeds other apps, it is shared business data → board card, one maintained source outside the code.

## Write

| Practice                                            | Example / why                                                                    |
| --------------------------------------------------- | -------------------------------------------------------------------------------- |
| `declare(strict_types=1);` at the top of every file | catches silent type coercion                                                     |
| Type-hint parameters, returns, properties           | `function foo(string $x): int`                                                   |
| `readonly` for immutable data (PHP 8.1+)            | prevents accidental mutation                                                     |
| `match` over long `switch` (PHP 8.0+)               | exhaustive, no fall-through bugs                                                 |
| Null-safe operator `?->`                            | instead of nested `if ($a && $a->b)`                                             |
| Named arguments for many-param calls                | `htmlspecialchars($s, flags: ENT_QUOTES)`                                        |
| Always specify all `htmlspecialchars` flags         | `htmlspecialchars($s, ENT_QUOTES, 'UTF-8')` — default misses single quotes → XSS |
| Prepared statements with named placeholders         | `WHERE id = :id`                                                                 |
| Escape at output, validate on input only            | defense in depth                                                                 |
| `filter_var()` for validation, not regex            | standard and tested                                                              |
| `json_encode(..., JSON_THROW_ON_ERROR)` (7.3+)      | silent failure corrupts data                                                     |
| Catch specific exceptions only                      | never swallow unexpected errors                                                  |
| `DateTimeImmutable`, never mutate `DateTime`        | bug magnet                                                                       |
| Composer autoload, no manual `require` chains       |                                                                                  |

## Check

```bash
find . -name '*.php' -print0 | xargs -0 -n1 php -l   # syntax on every changed file
```

Then run the project's own tests as its README names them. Never claim "tested" without the command and its output.

## Never

- Concatenate SQL. Use prepared statements.
- `eval()` or `include` of user input. RCE vector.
- Hardcode any value from the table above (secret, env setting, business fact, user-visible text) in PHP.
- Close a pure-PHP file with `?>`.
- Leave `var_dump`, `print_r` or debug statements in a commit.
