# Preview a site before DNS

A site whose domain does not point here yet still has to be shown and verified. The
host solves it with `nip.io`: any hostname embedding an IP resolves to that IP, so
the name exists the moment it is typed, and a normal HTTP-01 certificate can be
issued for it. Real HTTPS, real NPM → Apache → PHP path, no DNS changes.

```
https://<label-com-with-dashes>.<ip-with-dashes>.nip.io/
```

## Enable

The site needs a folder under `sites/` and a vhost whose `DocumentRoot` points at
it. Then:

```bash
cd /srv/containers/webhosting
./preview on <label>          # adds the alias, writes the proxy config, issues a cert
./preview list                # what is enabled, with certificate expiry
./preview off <label>         # removes both, leaves the files and the cert
./preview passwd [user]       # set the shared preview password
```

The script validates Apache and nginx before each reload and restores the vhost if
either rejects the config, so a bad preview cannot take the other sites down.

## Previewing unreleased code

Never check out another branch in the live site folder — the live site is served
from that folder, so a checkout deploys instantly. Instead:

1. Copy the code to its own site folder and give it its own vhost, so it is a
   separate site with a separate docroot.
2. Give it its own config outside the docroot, with its own `data_dir`, and confirm
   the container user can write there:

```bash
sg docker -c "docker exec webhosting sh -c 'echo ok > /var/www/<label>/data/.t'"
```

3. Run `./preview on <label>`.
4. When the work ships or is abandoned, `./preview off <label>` and delete the
   folder. A preview left running is a second copy of production nobody watches.

The certificate is kept on `off` so re-enabling is instant; it is not in NPM's
database and will not renew itself unless `preview renew` runs. That is why previews
are temporary.

## Access control

A vhost with the preview password block answers `401` until the shared preview
password is entered. That is intentional: a preview shows unreleased work, and it
does not rely on obscurity. Previews also send `X-Robots-Tag: noindex`, which is a
hint to crawlers, not a protection — the password is the protection.

## What a preview proves, and what it does not

Proves: routing, `.htaccess` rules, PHP under mod_php, the real config path, TLS,
the widget and third-party origins under the real CSP, and the error pages.

Does not prove: DNS, Cloudflare behaviour, or anything about the domain the site
will actually live on. Those are verified after the move, from outside the host.

## Teardown

```bash
cd /srv/containers/webhosting
./preview off <label>
rm apache/vhosts/<label>.conf
sg docker -c "docker exec webhosting apache2ctl -t"
sg docker -c "docker exec webhosting apache2ctl -k graceful"
rm -rf sites/<label>
```

If `rm -rf` fails on the data folder, the container user owns it: delete it from
inside the container first.
