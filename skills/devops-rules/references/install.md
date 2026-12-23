# Install and configure on a server

Use when adding anything to a running machine: a package, a database, a service, a
runtime, an integration.

Two requirements before you start: it can be reversed, and it does not break what is
already there.

## Before

1. **Say what and why** in one line. If you cannot, you are not ready to install.
2. **Check it is not already there**, in some form. Two implementations of one job is
   the most common cause of "it stopped working".
3. **Check the machine can take it**: disk, memory, and the runtime version it needs.
4. **Know how to remove it** before you add it. If there is no removal path, that is
   the first thing to solve.
5. **Agree it with the operator** when it changes what runs, opens a port, or costs
   money. Not for a package that only extends an existing runtime.

## Do

1. **Pin the version.** Not "latest". Note which version you installed and where that
   is recorded.
2. **Install the way the machine installs things** — its package manager, its image
   build, its stack definition. Not by downloading a binary into a served directory.
3. **Non-secret configuration in a host file**, outside anything served or committed,
   with explicit owner, group and mode. Secret-bearing PHP or other config follows the
   same rules as `.env`; no format is safe by extension.
4. **Secrets through the machine's approved secret mechanism**, never on the command
   line, in model context, in a committed stack definition or in shell history. Check
   presence and runtime access with redacted output. If the mechanism cannot accept a
   value without disclosure, the operator performs that step locally.
5. **Bind to what it needs and nothing more.** A database bound to loopback, not to
   the world. A service on the private network, not a published port.
6. **Validate before applying.** Whatever the service's own check is, run it.
7. **Apply, then verify from where the user is** — not from a shell on the same
   machine. A service that answers locally and not through the proxy is not installed.
8. **Record it**: what, which version, where its configuration lives, how to restart
   it, how to remove it, and the credential name/rotation procedure where applicable.
   Never record a secret value. Update the machine's documentation in the same session.
   Follow [secrets.md](secrets.md).

## After

1. Add it to the routine check if it can fail silently: a service to watch, a
   certificate to renew, a schedule to confirm.
2. Note the blast radius: what else stops if this stops.
3. If it stores data, it is on a volume or a directory that survives a restart, and
   that directory is in the backup.
4. Update the appropriate [environment record](environment-record.md) in the same change,
   with approval and read-back; do not create a local host document.

## Things that bite

| Trap                                            | What happens                                                           |
| ----------------------------------------------- | ---------------------------------------------------------------------- |
| Installed to `latest`                           | Next rebuild brings a different version and nothing records the change |
| Service bound to `0.0.0.0` by default           | It is on the internet before anyone decided that                       |
| Configuration edited inside a running container | Gone at the next restart, with the explanation                         |
| Installed as root, runs as root                 | A vulnerability in it is a vulnerability in the machine                |
| Data stored in the container's own filesystem   | Gone on recreate, and not in any backup                                |
| No removal path recorded                        | The next person cannot undo it, so it stays forever                    |
| Verified locally only                           | The proxy, the headers or the proxy's network disagree with your shell |
| Installed twice, differently                    | Neither owns the job, both run, whichever answers first                |

## When it does not work

1. Read the service's own log, not only the proxy's.
2. Check it is listening, and on what address.
3. Check the layer in front: proxy route, DNS, certificate.
4. Check permissions and ownership as the runtime user, not as yourself.
5. Check the version it actually started with, not the one you meant to install.
6. If it worked before the change, revert the change before investigating further.

## Never

- Install something that duplicates a capability the machine already has, without
  saying so.
- Publish a port to decide later whether it should be public.
- Leave a default password in place, even on a private network.
- Install, verify, and skip the documentation because the task is done.
