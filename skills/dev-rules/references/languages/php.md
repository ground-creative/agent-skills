# PHP

## Write

| Practice | Example |
| --- | --- |
| `declare(strict_types=1);` at the top of every file | catches silent type coercion |
| Type-hint parameters, returns, properties | `function foo(string $x): int` |
| `readonly` for immutable data (PHP 8.1+) | prevents accidental mutation |
| `match` over long `switch` (PHP 8.0+) | exhaustive, no fall-through bugs |
| Null-safe operator `?->` | instead of nested `if ($a && $a->b)` |
| Named arguments for many-param calls | `htmlspecialchars($s, flags: ENT_QUOTES)` |
| Always specify all `htmlspecialchars` flags | `htmlspecialchars($s, ENT_QUOTES, 'UTF-8')` — default misses single quotes → XSS |
| Prepared statements with named placeholders | `WHERE id = :id` |
| Escape at output, validate on input only | defense in depth |
| `filter_var()` for validation, not regex | standard and tested |
| `json_encode(..., JSON_THROW_ON_ERROR)` (7.3+) | silent failure corrupts data |
| Catch specific exceptions only | never swallow unexpected errors |
| `DateTimeImmutable`, never mutate `DateTime` | bug magnet |
| `.env` never committed; `.env.example` lists every key | secrets leak |
| Composer autoload, no manual `require` chains | |
| Read config from environment; missing key = error naming it | never silently default |

## Check

```bash
find . -name '*.php' -print0 | xargs -0 -n1 php -l   # syntax, every changed file
```

Then run the project's own tests as its README names them. Never claim "tested" without the command and its output.

## Never

- Concatenate SQL. Use prepared statements.
- `eval()` or `include` of user input. RCE vector.
- Hardcode a secret, path, URL or key in PHP.
- Close a pure-PHP file with `?>`.
- Leave `var_dump`, `print_r` or debug statements in a commit.
