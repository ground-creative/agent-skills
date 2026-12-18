# Troubleshooting

Use when something does not work and you do not yet know why.

Two rules before anything else:

1. **Find the layer.** Every failure sits in one of five, and each has its own
   diagnostic. Guessing a layer is how a one-line fix becomes an afternoon.
2. **Read the actual error.** Not the summary of it, not what it usually means. The
   text names the thing that refused.

## The five layers

| Layer | Ask | Tell |
| --- | --- | --- |
| **Credentials** | who am I, with what rights? | 401, 403, 404 on a private repo, `Permission denied (publickey)` |
| **Route** | does the request arrive at the right place? | 404, 502, 504, wrong site answering, TLS handshake failure |
| **Application** | does the code do what it says? | 500, an empty page, a page that renders but does nothing |
| **Runtime** | is the thing that serves it running? | container down, restarting, healthy but stale |
| **State** | is the data what you think? | works once then not, correct file wrong contents, cache |

Work down that list. A credential problem looks like a route problem looks like an
application problem, and the cheap checks are at the top.

## Credentials

`references/setup.md` — the rights the role needs, the block to give a human, the
expired and compromised recovery.

- **401** — expired or revoked. Renew, then delete the old one.
- **403 on a board write** — a missing scope, or an account without access. Check
  which before minting anything.
- **404 on a private repository** — almost always authentication. Do not conclude
  the repository is gone.
- **`Permission denied (publickey)`** — the key offered is not the one the remote
  expects. Confirm which key the tree uses before generating another.

## Route

The request reached a server, but not the right one, or not with the right name.

```bash
curl -sSI https://<domain>/                      # status, server header, redirects
curl -sS  https://<domain>/ -o /dev/null -w '%{http_code} %{remote_ip}\n'
dig +short <domain>                              # what it resolves to
```

- **404 from the proxy, not the app** — no proxy host for that name, or it points at
  the wrong container.
- **502 / 504** — the proxy reached out and nothing answered. The backend is down, or
  the name it dials does not resolve.
- **TLS handshake failure** — no certificate for that name. On this pattern it is
  also how a removed preview is meant to disappear.
- **The wrong site answers** — a catch-all vhost or a default server is taking it.
  Check the `Host` header the proxy forwards before editing anything.

## Application

The server answered and the code failed.

- **500** — read the error log for that site, not the access log. The stack trace is
  the answer; a 500 with no log line means logging is off, which is the real finding.
- **A page that renders and does nothing** — the form posts, the button is inert, the
  response is silently empty. Check the network tab before the code: a blocked CSP, a
  cross-origin refusal and a missing handler look identical in the browser.
- **Works locally, fails live** — the difference is the environment, and there are
  only a few: file permissions, a missing extension, a different PHP version, a
  configuration file that only exists in one place. Find which one before changing
  code.
- **A local development server is not evidence.** `php -S` ignores `.htaccess`, has no
  proxy in front and runs as your user. Anything it proves, it proves about itself.

## Runtime

The container, service or process that serves it.

```bash
docker ps --format '{{.Names}}\t{{.Status}}'
docker logs --tail 50 <container>
docker exec <container> <the command the app would run>
```

- **Restarting** — the logs show why, and the first line after the restart is a lie;
  read the lines before it.
- **Healthy but stale** — the code on disk is not the code being served. Check the
  mount, then the build, then the cache, in that order.
- **Up and unreachable from its neighbour** — container DNS, not the network. Use the
  service name, never an IP.

## State

It worked, and now it does not, or it worked once.

- **Cache** — the single most common cause of "I changed it and nothing happened".
  Confirm the change is on disk, then that it is being served, then that it is not
  cached.
- **Permissions** — a file that cannot be written looks like an application bug. Check
  the owner and the mode of the file that failed, not of its directory.
- **Disk** — a full disk produces every error at once. `df -h` and inode usage first,
  before any theory.
- **Data** — the file is there and its contents are wrong. Read it.

## What to report

The layer, the evidence, and the smallest next step.

- Name the command you ran and what it returned. "It is probably the proxy" is not a
  finding.
- Say which layers you ruled out, so nobody repeats them.
- If it needs a human — a permission, a token, a DNS record — give the one block to
  act on, per `references/setup.md`. Do not explain it around the block.

Never fix by changing something you do not understand to see if it helps. That turns
one fault into two, and the second one has no error message.
