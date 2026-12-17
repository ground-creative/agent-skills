# Deploy and rollback

This host is production. A deploy puts a known commit on a live site; anything
else is an experiment and belongs on a preview.

## Before you touch anything

```bash
cd /srv/containers/webhosting/sites/<label>
git status --short --branch          # the folder tracks a branch; know which
git remote -v                        # an old remote may redirect to the new one
git log --oneline -1 origin/<branch> # the commit you are about to ship
```

Confirm three things before proceeding: the branch the folder tracks, that the
working tree is clean, and that the commit you are shipping is the one reviewed.

## Backup

Back up the served tree, not the repository. The repository is recoverable; the
data and the live config are not.

```bash
B=/srv/containers/webhosting/backups/<label>-$(date +%Y%m%d-%H%M%S)
mkdir -p "$B"
cp -a sites/<label>/public "$B/public"
cp -a sites/<label>/data   "$B/data"
cp -a <live config file>   "$B/config.php.old"
cp -a apache/vhosts/<domain>.conf "$B/vhost.conf"
echo "$B" > /tmp/deploy-backup
```

Record the path. A backup nobody can find is not a backup.

## Config migration

Rebuilds rename keys and move the config file. Never copy an old config over a new
site and never let a deploy overwrite the live one.

```bash
# Read the old keys with values masked, then map them by hand.
php -r '$c = include "<old config>"; foreach ($c as $k => $v) {
  echo $k, " = ", is_array($v) ? "array(".count($v).")" : (is_string($v) && $v !== "" ? "set" : var_export($v, true)), "\n";
}'
```

Then:

1. Write the new config **outside the docroot**, at the path the new code expects.
2. Confirm it is ignored: `git check-ignore -v <file>`.
3. Confirm the app can read it from inside the container, not just from the host.
4. Keep the old file in the backup; do not leave it where the new code cannot see it
   and the old code still reads it.

## Verify on a preview, not on the live folder

See [preview.md](preview.md). The rule is simple: if the code has not run under real
Apache with a real certificate, it has not been verified.

## Deploy

```bash
cd /srv/containers/webhosting/sites/<label>
git fetch origin
git checkout <branch>
git reset --hard origin/<branch>       # or: git pull --ff-only on a clean tree
```

Then remove what the new tree no longer uses and the old tree left behind — a dead
build directory, a vendored dependency folder, an old `public/app`. Check with
`git status --ignored` before deleting; anything ignored that the new tree needs
must be kept.

## Smoke test, on the live host

Use the container, so the request goes through Apache and not a local server:

```bash
sg docker -c "docker exec webhosting sh -c '
  for p in / /en/ /<second-locale>/ /<contact-path>/ /<endpoint>.php /sitemap.xml /robots.txt; do
    printf \"%-22s \" \"\$p\"
    curl -s -o /dev/null -w \"%{http_code}\n\" \
      -H \"Host: <domain>\" -H \"X-Forwarded-Proto: https\" http://127.0.0.1\$p
  done'"
```

A `302` on `/` is a language redirect and is correct. A `403` on a form endpoint
without a token is correct. A `500` anywhere is not.

Then, from outside the host, over TLS — the visitor's path:

```bash
curl -sI https://<domain>/<path> | grep -i 'content-security-policy'
curl -s  https://<domain>/<path> | grep -o '<widget-or-marker>'
```

## Rollback

```bash
sg docker -c "docker exec webhosting apache2ctl -t"        # only if you changed a vhost
cp -a "$(cat /tmp/deploy-backup)/public" sites/<label>/public
cp -a "$(cat /tmp/deploy-backup)/data"   sites/<label>/data
cp -a "$(cat /tmp/deploy-backup)/config.php.old" <live config path>
sg docker -c "docker exec webhosting apache2ctl -k graceful"
```

A rollback that restores files but leaves the old config in place, or the new
config in a folder the old code cannot read, is not a rollback.

If the backup has been deleted on instruction, the only remaining route is the
previous commit in the repository — and a rebuild's previous commit is usually not
directly deployable, because its builder, document root and config layout are gone.
Say so before anyone counts on it.

## After a deploy

- Check the cron entry still points at a file that exists.
- Check the log for errors from the smoke test, not just the response codes.
- Report on the card: commit, what was verified, what the operator must still
  confirm, and anything that is now the developer's to fix.
