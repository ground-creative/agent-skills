# Show unreleased work before its domain moves

A site whose domain does not point at the host yet still has to be seen and verified.
The rule is the same everywhere: **unreleased code runs somewhere other than the
live tree, at an address you can hand to a person.**

The mechanism differs per environment — a temporary hostname, a tunnel, a staging
host. What does not differ:

## The rules

1. **Never check out another branch in the deployed tree.** The deployed tree is
   served as it is; a checkout is a deploy, and an experiment is not a deploy.
2. **Give it its own deployment.** Its own directory, its own server or virtual host
   entry, its own configuration, and its own data location. Sharing any of those
   with production makes the preview a modification of production.
3. **Give it an address a person can open.** Not a port on your machine, not a
   directory on a path. A URL you can send to the operator, that works on their
   device over a real certificate.
4. **Give it a configuration, not the production one.** Separate credentials, a
   separate data directory, and write permissions confirmed for the user the server
   actually runs as.
5. **Access-control it.** Unreleased work is not public. Authentication at the web
   server is the protection; an obscure address is not, and a `noindex` header is a
   hint to crawlers rather than a control.
6. **Teardown is part of the job.** When the work ships or is dropped, remove the
   address, the entry and the directory. A preview left running is a second
   production nobody watches.

## What a preview proves

- Routing and every server rule that a development server would ignore.
- The application under the real server runtime, with the real configuration path.
- External assets, widgets and scripts under the real security headers.
- The error pages.
- Whether the thing is presentable at all — the part that no assertion covers.

## What it cannot prove

- DNS, the CDN or proxy behaviour, or anything about the domain the work will
  actually live on.
- Load, scale, or anything that depends on production data and credentials.

Those are verified after the move, from outside the network, over the public address.
Say which of the two you verified; do not blur them.

## Cleanup failures you will meet

The runtime user owns the data directory, so a host-side delete of the preview
directory fails on those files. Delete from inside the runtime first, then remove the
directory. Confirm the server configuration still validates after removal, and
reload gracefully, before you report the preview gone.
