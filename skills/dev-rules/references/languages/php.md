# PHP

## Write

- Declare types on parameters and return values: `function foo(string $x): int`.
- Escape at output; never filter on input.
- Use prepared statements with parameters. Never concatenate SQL.
- Read server-specific values from `.env`; never hardcode a path, key or secret in PHP.
- Make a missing required value throw an error that names the key. Never silently default it.

## Check

```bash
find . -name '*.php' -print0 | xargs -0 -n1 php -l
```

## Never

- Concatenate SQL.
- Close a file that is only PHP with `?>`.
- Leave `var_dump`, `print_r` or a debug statement in a commit.
- Type a secret, path or key into PHP.
