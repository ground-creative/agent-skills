# Troubleshooting

Use when something is broken and you do not know why.

Find the symptom, run the first command, believe the answer. Each entry is a
symptom you can see, the one command to run first, and what separates the possible
causes. If the answer points at another procedure, follow that one instead.

## The site answers, but the wrong thing

**404 on every URL, including `/`**

```bash
curl -sSI https://<domain>/ | head -3
sg docker -c "docker exec <proxy> cat /data/nginx/proxy_host/<id>.conf | grep -E 'server_name|proxy_pass|set \$server'"
```

No proxy host entry, or it dials the wrong container name. A correct entry sets
`$server` to the container name and `$port` to `80`.

**403 on every URL, including `/`**

```bash
curl -sSI https://<domain>/ | head -1
ls -la <docroot>            # first line of the served tree
```

Apache answering 403 itself means the server is reachable and something in its
config denies the request — a `<FilesMatch>` that matches more than intended, a
missing `DirectoryIndex`, or a directory without read permission. Check which file
matched before editing the deny rule.

**502 or 504**

```bash
sg docker -c "docker ps --format '{{.Names}}\t{{.Status}}'"
sg docker -c "docker exec <proxy> getent hosts <backend-name>"
```

502: the proxy reached out and the backend refused. 504: it timed out. Both mean
the backend is down, restarting, or unresolvable by name. Never an IP.

**The wrong site answers**

```bash
curl -sSI -H 'Host: <domain>' http://<backend>:80 | head -3
```

A catch-all or default vhost took the request. The `Host` header the proxy forwards
is what selects the vhost — if it is missing, the first configured vhost answers.

**TLS handshake failure, no certificate**

```bash
echo | openssl s_client -connect <domain>:443 -servername <domain> 2>&1 | grep -E 'subject=|verify'
```

No certificate is issued for that name. On a preview that has been removed, this is
the intended result, not a fault.

## The request arrives and the app fails

**500**

```bash
tail -50 <logdir>/<domain>_error.log
```

The stack trace is the answer. No log line at all means logging is off — that is the
finding, and fixing it comes before the 500.

**A page renders but nothing works** — a form that posts nowhere, a button that does
nothing, a widget that never appears.

```bash
curl -sSI https://<domain>/<page> | grep -i content-security-policy
```

Then the browser console. A CSP block, a cross-origin refusal and a missing handler
are indistinguishable from the outside. Fix the policy, not the code, when the
request was never sent.

**`No data found` where a list should be** — the upstream feed answered, in a shape
the parser does not read.

```bash
curl -sS '<feed-url>' | head -c 300
```

Compare the wrapper key and the field names with what the parser accepts. A live feed
that wraps its items in an envelope the parser has never seen looks exactly like an
empty feed.

## Nothing works at all

**Every site 500s, or every site is unreachable**

```bash
df -h /; df -i /
sg docker -c "docker ps --format '{{.Names}}\t{{.Status}}'"
sg docker -c "docker logs --tail 30 <container>"
```

Disk full and inode exhaustion produce every error at once. Check both before any
theory about code.

**The container is healthy but serves old code**

```bash
sg docker -c "docker exec <container> cat <the file the app reads>"
```

Read the file from inside the container and compare it with the host. The mount
order, the build, and the cache are the three answers, in that order.

**A config change had no effect**

```bash
sg docker -c "docker exec <container> <validate>"     # apache2ctl -t, nginx -t, php -l
```

Change on disk is not change loaded. Validate, reload, then look again.

## Access and credentials

401, 403, 404 on a private repository, `Permission denied (publickey)`, an expired
token — **`references/setup.md`**, *When it fails*. Do not diagnose these here; the
recovery steps are written there and paraphrasing them is how the token name gets
wrong.

## What to report

The symptom, the command, its output, and the one next step.

- Say which causes you ruled out, so nobody repeats them.
- If a step needs a human — a permission, a token, a DNS record — give the one block
  to act on, and point at where it is written rather than rewriting it.
- Never change something you do not understand to see whether it helps. That turns
  one fault into two, and the second has no error message.
