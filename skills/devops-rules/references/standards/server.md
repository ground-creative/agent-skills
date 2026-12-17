# The server pattern

How a machine that runs projects is set up and kept. Independent of what runs on it:
containers, bare services or both. This is the rule; the machine's own document says
which paths and commands apply there.

## The machine has a map

Every host carries a document saying what runs where, how to reach it, how to
validate and reload safely, which paths must not be edited, and what the known quirks
are. If it does not exist, that is the first task — not a later one. A host nobody
documented is a host nobody can hand over.

## Access and privilege

- Day-to-day work happens as an unprivileged user. Root is for the operations that
  need it, not for exploring.
- Know which groups grant power beyond their name. Membership of the container
  runtime group is root-equivalent on most hosts; treat it as such and say so in the
  map.
- Prefer a mechanism that does not need a password for the small, repeated operations
  the role actually performs, and keep interactive elevation for the destructive ones.
- Every service that touches the network runs as a user that can only do its job.
- No shared accounts. If a secret is shared, it cannot be rotated.

## Names, not addresses

Services address each other by the name the platform gives them. An address changes
when something restarts; a name does not. A hard-coded address is a future outage
waiting for a reboot.

## Secrets on the host

- Secrets live on the host, outside anything served or versioned, readable only by
  the account that needs them.
- Never in the repository, never in an image, never in a compose file that is
  committed, never in a chat message or a log line.
- One file per concern, documented by a template with empty values.
- Rotation must be possible without rebuilding anything. If it is not, the secret is
  in the wrong place.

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

The map names them: the container runtime's database, certificate stores, private
keys, the data directories of stateful services. Reading is fine. Writing is how a
host is lost.
