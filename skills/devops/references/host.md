# The host

Everything below is this machine. Verify before acting — the values are facts, not
configuration you may assume.

## Topology

```
Internet
  └─ Cloudflare (proxied)
      └─ NPM  (nginx-proxy-manager, container "npm")   TLS terminates here
          └─ webhosting  (Apache 2.4 + mod_php)         container "webhosting"
              └─ sites-db  (MariaDB)                    container "sites-db"
```

NPM reaches Apache as `http://webhosting:80`. Container names are the DNS names on
the `proxy` network; an IP changes when a container restarts.

## Directory map

```
/srv/containers/                       (symlinked as ~/containers)
├── proxy/                             NPM stack
│   ├── data/        root:root 0750    sqlite + keys      DO NOT EDIT
│   ├── letsencrypt/ root:root 0750    certificates       DO NOT EDIT
│   └── admin-tls/   root:root 0700    private key        DO NOT EDIT
├── webhosting/
│   ├── apache/vhosts/<domain>.conf    mounted read-only, filename = domain
│   ├── apache/conf.d/                 global fragments
│   ├── logs/                          per-vhost logs, rotated weekly
│   ├── preview                        preview URL script
│   └── sites/<label>/public/          → /var/www/<label>/public  (docroot)
└── db-sites/                          MariaDB
    ├── conf.d/
    └── data/          DO NOT EDIT
```

The site folder name is a **free label**, not the domain. The vhost's filename is
the domain; its `DocumentRoot` points at the label. The two need not match, and a
mismatch is a normal, supported choice.

## Add a site

Three layers must line up; a missing one produces a confusing error, never a clear
one.

| Missing | Symptom |
|---|---|
| Apache vhost | 403 (empty dir) or 404 (wrong site) |
| Site directory | 403 `No matching DirectoryIndex` |
| NPM proxy host | default page or nothing |
| DNS record | certificate issuance fails |

Procedure:

```bash
mkdir -p /srv/containers/webhosting/sites/<label>/public
cp webhosting/apache/vhosts/_template.conf.disabled webhosting/apache/vhosts/<domain>.conf
# edit: ServerName, ServerAlias, DocumentRoot, ErrorLog, CustomLog
sg docker -c "docker exec webhosting apache2ctl -t"
sg docker -c "docker exec webhosting apache2ctl -k graceful"
```

Then add the NPM proxy host (UI on `127.0.0.1:81`, SSH tunnel only): scheme
**http**, forward hostname `webhosting`, port **80**, Force SSL on, Trust Upstream
Forwarded Proto Headers on (Cloudflare sits in front).

Directories are `2775 admin:admin` with setgid, so files PHP creates inherit the
group and stay editable without sudo. Do not `chown` to another user.

## Reload rules

- `apache2ctl -t` first, always. If it fails, every site breaks on reload.
- `apache2ctl -k graceful` — lets in-flight requests finish. Never `restart`, never
  SIGHUP (that is an immediate restart).
- NPM and Apache are both validated before they are reloaded by the preview script;
  a bad fragment cannot take the other sites down.

## Where things go wrong

| Symptom | Cause |
|---|---|
| 502 from NPM | scheme `https` on the proxy host, or wrong port |
| 403 `No matching DirectoryIndex` | docroot points at a folder with no index file |
| Every router URL 403 | `.htaccess` denying by extension — it matches the front controller too |
| Certificate fails | port 80 unreachable, or `.well-known` blocked by a dotfile rule |
| Site fine on `php -S`, broken on Apache | `.htaccess` is ignored by the built-in server |
| Redirect loop | `X-Forwarded-Proto` not trusted upstream |
| Stale content after deploy | the folder is not on the branch you think, or a cache in front |

## Cron

There is no reliable schedule owned by the site; the entry lives in root's crontab
and must be checked by whoever deploys when an entry point moves. Confirm the path
in the crontab still exists after any change to the document root or script layout;
a stale entry fails silently and only the logs will show it.

## Mail

Mail leaves through the host transport (`msmtp`). Its log is the only proof of what
actually left. A form that reports success has done nothing more than hand a message
to the transport.
