# The container pattern

How services are packaged and run when containers are part of the picture. The rules
hold whether the runtime is Docker, Podman or something else; only the commands
change.

## One image, one job

- A container runs one process. Several long-running processes in one container is a
  machine pretending to be a container: it cannot restart one of them, cannot scale
  one of them, and its logs are interleaved.
- The image builds from a committed definition, not from a running container that
  was edited and saved. If it is not in the definition, it does not exist.
- A rebuild produces the same image from the same inputs. If it does not, something
  unpinned is inside.

## Images

- Pin what you depend on — base images by digest or a specific version, dependencies
  by lockfile. `latest` is a moving target with no rollback.
- The image contains the application and its runtime, nothing else. No build tools,
  no client data, no secrets, no test fixtures.
- A non-root user runs the application. The image is not a place to be convenient.
- Layers that change most often go last, so a small change does not rebuild
  everything.
- Small is good, but correct is better: a squeezed image that cannot run its own
  health check is a broken image.

## Secrets

- Never in the image, build context, repository, committed compose file, logs, entrypoint
  output or another container's process listing. Exclude real secret files explicitly.
- Injected at run time — a mounted file, runtime secret or environment variable from a
  non-versioned source. A committed reference to a runtime secret is configuration; its value
  is not.
- Do not inspect runtime environment variables or secret mounts for diagnosis. Check the
  required key's presence and the runtime's access through a redacted project check.
- Creating, changing or rotating a secret uses the approved runtime/secret-management
  mechanism with explicit operator authorization and no value in arguments or output.
- Local, preview, CI/test and production use separate credentials. Never copy production
  credentials into those environments.
- One secret per concern, so one can be rotated and revoked without the others. Follow
  [../secrets.md](../secrets.md) for storage, backups, AI disclosure and incident response.

## Volumes and state

- Anything that must survive a container is on a volume or a bind mount that exists
  for that purpose. If the container writes it and needs it back, it is a volume.
- Data lives outside the served or executable tree.
- Permissions are arranged so the runtime user can write and a human can still read.
  A data directory only root can touch is a data directory that will be lost.
- A volume's contents are backed up by whatever backs up the host — name the backup
  procedure in the appropriate project or shared-host environment record.

## Networking

- Containers find each other by service name on a shared network. Never by address.
- Publish only what has to be published. A port opened for debugging is a port
  somebody will find.
- The thing at the edge terminates TLS; the things behind it speak plain HTTP on the
  private network.
- A container that needs the host's filesystem is a decision, not a shortcut.

## Lifecycle

- Restart policy explicit: a service that should always run comes back by itself.
- Health check where the platform supports one, and it checks the thing serving
  traffic, not that the process exists.
- Graceful stop, so in-flight requests finish.
- Read-only root filesystem where the application allows it; write only where it
  must.
- Resource limits where the host is shared. One container that eats the machine
  takes the others with it.

## Compose, or whatever describes the stack

- The stack is described in one file, committed, and the same file runs everywhere
  the stack runs.
- Ports, volumes, networks and environment in that file; values that differ per
  environment come from a file that is not committed.
- The description is reviewed like code, because it is code.
- A change to the stack is deployed the same way an application change is: validated
  first, then applied, then verified.

## Observability

- Logs to stdout and stderr; the platform collects them. Writing logs to a file
  inside the container loses them with the container.
- One request id per request, carried through the layers, so a log line can be
  traced to a user action.
- A restart is an event worth seeing, not something to discover from a user report.

## After any change

- Validate the configuration before applying it.
- Apply, then verify the service answers.
- Verify from outside the network, because that is the path a user takes.
- Know how to get back: the previous image is still there, or the previous definition
  is in version control.

## What not to do

- Run a database in a container whose volume is on the container's own filesystem.
- Bake a config file into an image that differs per environment.
- Use the container runtime's own database as something to edit by hand.
- Treat a container as a pet: exec into it, change what is running, and call it
  deployed. That change disappears at the next restart and takes the explanation
  with it.
