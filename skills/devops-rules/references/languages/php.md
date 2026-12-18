# PHP — the operations lens

The developer's `dev-rules/references/languages/php.md` says how to write it. This says
what you check, and what breaks when it ships.

## Validate before it ships

```bash
find . -name '*.php' -print0 | xargs -0 -n1 php -l
```

Inside the runtime the site actually uses, not on the host. A CLI on the host and the
FPM or mod_php build in the container are different PHP with different extensions — a
file that parses in one can fail in the other.

Then request every route through the real server. A router's `.htaccess` is invisible to
`php -S`, so route tests that pass locally prove nothing about Apache or nginx.

## What reviewing a diff must catch

- **A value in code that belongs in config** — a key, a price, a phone number. It is not
  a style issue; it is a redeploy to change a price.
- **A config file inside the served tree.** Anything reachable by URL is public. Config
  lives outside the docroot, no exceptions.
- **Output not escaped at the point of printing.** Read the rendered page, not the
  template.
- **A query built by concatenation.** Prepared statements or nothing.
- **A `.htaccess` deny that matches more than intended.** `<FilesMatch "\.php$">` also
  matches `index.php` and takes the whole site down. Read the pattern as an attacker
  would, and test one URL after any change.
- **A new file that is not in the deploy** — a template, a migration, a directory the
  app writes to. It works on the developer's machine because it already exists there.

## Deploy-time facts

- **The entry point.** Every scheduled job, proxy rule and redirect that names a PHP
  file breaks silently when that file moves. Check them after any change that relocates
  one.
- **The writable directory.** The app runs as a different user than the one that owns
  the files. A directory that is writable on the developer's machine is not on the
  server.
- **Extensions.** `simplexml`, `intl`, `gd`, `redis` — absent on some builds and present
  on others. A missing extension is a 500 with no stack trace at the top.
- **The opcache.** A deployed file does not mean a loaded file. Cache, then reload, then
  look.
- **`display_errors`.** On a production runtime it must be off and errors must go to a
  log. A 500 with no log line is that setting, and it is the finding.

## Never

- Never edit a live file to test a fix. Deploy the change, or use a preview.
- Never run `composer install` on the production tree without checking what the lock
  file changed.
- Never assume the CLI and the serving runtime agree.
