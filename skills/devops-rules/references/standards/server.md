# The server pattern

How a machine that runs projects is set up and kept. Independent of what runs on it:
containers, bare services or both. This is the rule; the machine's environment record says
which paths and commands apply there.

## The machine has a map

Every host has `[devops environment] host:<host-id>` when shared, or the dedicated project's
`[devops environment] <project>` record. It says what runs where, how to reach it, validate
and reload safely, which paths must not be edited, and the known quirks. Create and maintain
it through [../environment-record.md](../environment-record.md). A host nobody documented is
a host nobody can hand over.

## Access and privilege

- Day-to-day work happens as an unprivileged user. Root is for the operations that
  need it, not for exploring.
- Know which groups grant power beyond their name. Membership of the container
  runtime group is root-equivalent on most hosts; treat it as such and record it in the
  environment record.
- Prefer a mechanism that does not need a password for the small, repeated operations
  the role actually performs, and keep interactive elevation for the destructive ones.
- Every service that touches the network runs as a user that can only do its job.
- No shared accounts. If a secret is shared, it cannot be rotated.

## Names, not addresses

Services address each other by the name the platform gives them. An address changes
when something restarts; a name does not. A hard-coded address is a future outage
waiting for a reboot.

## Secrets on the host

- `.env`, PHP configuration and every other secret-bearing format are plaintext files unless
  encrypted storage is explicitly provided; no extension makes a secret safe.
- Production secrets come from deployment injection or a secrets manager; a documented
  encrypted host file is the fallback. Local secrets use the developer's user/runtime-readable
  ignored file or local secret store.
- Real files live outside anything served, committed or normally checked out. Owner, group,
  mode and parent-directory permissions grant only the runtime and authorized operator the
  required access. Never elevate privileges merely to inspect or edit one.
- Never in a repository, image, committed compose file, chat, card, log, shell history,
  command argument or AI-provider context. Diagnostics report key presence and redacted
  metadata, not values.
- One credential per concern, documented by a template with empty values. Local, preview,
  CI/test and production credentials are separate and least-privilege.
- Rotation uses the approved deployment mechanism without rebuilding anything; the replaced
  credential is revoked and the replacement verified. If the mechanism would disclose the
  value, the operator performs the secret-entry step locally.
- Backups containing secrets are encrypted, access-controlled, stored separately and covered
  by a tested restore. Accidental disclosure follows [../secrets.md](../secrets.md).

## TLS and the proxy

Traffic is decrypted in one place, and everything behind it speaks plain HTTP on a
private network. Two layers each trying to terminate TLS is a redirect loop and a
certificate nobody can renew.

- Certificates are issued and renewed automatically, with the renewal path tested
  rather than assumed.
- The proxy is configured by file or by API, never by hand-editing a database.
- A new route is added deliberately, and removing it leaves nothing behind.

## Configuration and reloads

- Validate before reloading. A rejected configuration takes down every service on
  the reload, not just the one that changed.
- Reload gracefully, so in-flight requests finish.
- Never edit a running service's configuration in place and hope. Change the file,
  validate, reload, verify.

## Logs

- Per service, on the host, rotated with a retention period.
- Outside anything served.
- Errors never reach the client; they reach the log.
- The transport log is the only proof that mail left the machine.
- A log line that contains a secret, a token or a customer's personal data is a
  defect, not a detail.

## Backups

- What cannot be rebuilt is backed up: data, secrets, configuration, routing.
- Stored separately from the production host. A backup on the same disk is not a
  backup.
- The restore path is tested, or the backup is a guess.
- Who may delete a backup is the operator, not the person running the deploy.

## Scheduled work

- One owner per schedule. Two schedulers running the same task is a silent duplicate.
- The schedule names a path that exists, and is checked after any deploy that moves
  an entry point.
- A failing job must be visible — a log line nobody reads is not monitoring.
- Long jobs do not overlap with themselves.

## Capacity and failure

- Watch disk and memory before they fill, not after.
- A service that dies must come back on its own, or its death must be loud.
- A full disk is a security event as well as an outage: sessions, uploads and mail
  all fail in different ways.

## Updates

- Versions are pinned and upgraded deliberately, not by a rebuild that happens to
  pull something newer.
- An upgrade is a change with a rollback: know what you are running, and know what
  you were running.

## What is not to be edited

The environment record names them: the container runtime's database, certificate stores,
private keys and the data directories of stateful services. Metadata inspection is fine;
secret contents follow [../secrets.md](../secrets.md), including explicit authorization and
non-disclosure. Writing is how a host is lost.

## Things that grow, and what to do about them

Every one of these fills up eventually, and each fails in a different way.

| What grows                               | How it fails                                                                | What keeps it bounded                                                         |
| ---------------------------------------- | --------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Application logs on a bind mount         | disk fills; the runtime stops writing and the failure is silent for a while | a rotation rule installed on the host, with a retention count and compression |
| Runtime logs written to stdout           | the runtime's log store grows unbounded                                     | a log driver with rotation, or a size cap per container                       |
| Uploaded files and generated documents   | disk, and backups get slower and larger                                     | a retention rule, or an owner who archives them                               |
| Database tables                          | query time, backup size, restore time                                       | a retention or archive policy, decided before it hurts                        |
| Backups themselves                       | the disk they were protecting                                               | rotation with a retention rule, and storage that is not the production disk   |
| Old images and build cache               | disk, and a slow runtime                                                    | periodic removal of what is not in use — with the rollback image kept         |
| Certificate stores, logs of certbot runs | small, but they hide the real failure                                       | renewal tested, not assumed                                                   |
| Temp directories used by the application | inode exhaustion, which looks like "no space" while there is space          | cleanup on a schedule, not on a hunch                                         |

Checking is cheap and should be routine: free space, the largest directories, inode
usage, and the age of the oldest log file. Do it on a cadence, not when someone
notices.

## Security, in the small list that actually matters

Not a wall of theory — the things that are specific to a host like this:

- **What is exposed.** Know which ports are published to the public address and
  which are bound to loopback. Verify it, do not assume the description matches.
  Anything that must never be public is bound to loopback and reached through a
  tunnel.
- **Automatic security updates** on the host, and a known cadence for the base image
  of each container. Neither is optional and neither is "someone's job later".
- **One place terminates TLS**, and certificates renew by themselves. Renewal that
  nobody has tested is the outage you will get next quarter.
- **Accounts and keys**: no shared accounts, no key inside a served tree, no secret
  in a repository or image, and a rotation that does not require rebuilding.
- **The surface you serve** — anything reachable from the internet gets the header
  baseline, a patched runtime, and directory listing off. An admin panel is bound to
  the operator's reach, not to the world.
- **Logs do not contain secrets or customer data**; if they do, that is a defect with
  a fix, not a note.

## The environment record is a living thing

A machine's environment record is accurate on the day it is reviewed and rots from then on.

- Every standing change updates it in the same session: a new service, moved path,
  certificate, changed port, new scheduled job or durable quirk. Approval and read-back
  follow [../environment-record.md](../environment-record.md).
- It names its last-reviewed date; dated observations are separate routine records.
- A host without an environment record has no handover and no second operator.

## Standing up the same pattern elsewhere

The stack is not one machine's accident; it is a pattern. When it has to exist on a
second host, the shape is the same and only the names change:

1. A reverse proxy at the edge, terminating TLS, routing by hostname to backends
   that speak plain HTTP on a private network.
2. A runtime per concern — a web runtime, a database — each with a defined config,
   no unnecessary published ports, and its state on a volume outside the image.
3. Sites as data, not as images: a directory per site bound into the runtime, with
   the document root as the only served path.
4. Configuration files per site or per service, validated before every reload.
5. One place for logs, rotated; one place for backups, off the host.
6. Credentials through the approved deployment/secret mechanism, never baked into images;
   encrypted host files only as the documented fallback.
7. A host environment record from day one, created during setup, not after.

What does not transfer: paths, container names, ports, and the quirks. Those go in
the new host's environment record.

## The routine check

A checklist is only useful if it is the same one every time and its last result is
visible. Keep dated observations in [../routine-check.md](../routine-check.md), with:

- Space: free on the disk, biggest directories, inode usage.
- Growth: the oldest log, the biggest log, the backup directory's size and age.
- Exposure: published ports, and which are loopback-bound.
- Certificates: what expires soonest, and when renewal last succeeded.
- Schedules: every scheduled job's last run and last result.
- Runtime health: every container running, with a restart policy, and any recent
  restarts.
- Backups: when the last one was taken, and whether a restore has ever been tried.
- Pending updates: host packages held back, and base images behind.

Record the date and the findings, not just "all fine" — a check with no date is
indistinguishable from a check that never happened.
