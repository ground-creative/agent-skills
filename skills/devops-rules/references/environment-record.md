# The environment record

Use before connecting to, deploying, troubleshooting, backing up, restoring or changing any
project environment. This is the standing specification of **where the project runs and how
to work there**, not a task or activity diary.

## One record per project, one per shared host

A board-backed project has one persistent draft:

```text
[devops environment] <project>
```

| Field     | Value                                                                                     |
| --------- | ----------------------------------------------------------------------------------------- |
| `Project` | the project's declared value                                                              |
| `Status`  | `Todo` until complete, then `Done`; `Paused` only when the operator parks its maintenance |
| Assignee  | the authenticated devops account, always                                                  |

A shared machine's common facts have one separate persistent draft:
`[devops environment] host:<host-id>`, with `Project: Miscellaneous` and the same devops
owner. Project environment records link to it rather than duplicating shared host details.
A machine dedicated to one project needs no separate host record.

These are reference records, not active work. Their statuses do not represent a deployment
or a developer's turn. Do not convert, close or delete them as ordinary work. Their creation
and substantive changes are standing-policy changes: show the complete draft to the operator
and obtain approval first. Read every write back. The developer does not edit them.

Environment records contain sensitive infrastructure metadata. They must be readable only by
authorized devops and operator accounts. If the board cannot enforce that visibility, do not
store sensitive details there: ask the operator for an approved access-controlled location
and record only that reference. Never put credentials, private keys, session data or personal
data in a record. Follow [secrets.md](secrets.md).

## What it contains

A project record contains **one named entry for each known environment instance**. A project
can have several development, review, staging, preview, testing or production instances.
`none` is an explicit answer for an absent environment type; an empty section is not. Never
turn one observed machine into the project's generic local or staging environment.

An **environment instance** is one project deployment or working context. A **machine** is
the physical/virtual host or container runner beneath it. One machine may host several
instances; several machines may serve instances with the same role. Machine hostname,
stable `host_id`, connection alias, environment name and project URL are different facts.

Repeat this block with a distinct stable name for every instance:

```markdown
devops environment — standing environment policy, not tasks or activity.

## Project references
Repository: <repository URL>
Board: <board URL>
Project: <declared Project value>
Current scratchpad: [devops scratchpad] <project>

## Environment index
| Environment ID | Kind | Purpose | Machine host_id | Hostname / container | URL or none |
| --- | --- | --- | --- | --- | --- |
| <project>-<purpose>-<machine>-<instance> | development / review / staging / preview / test / production | <what this instance is for> | <verified stable ID or unknown> | <observed names or none> | <URL or none> |

Staging: <one or more entry IDs, or none>
Production: <one or more entry IDs, or none>

## Environment: <environment ID>
Kind: <development / review / staging / preview / test / production>
Purpose: <what this instance is for, and what it must not be used for>
Machine: <stable host_id>; shared-host record: <exact board + title, or none>
Observed identity: <hostname, container name/ID where relevant; never a substitute for host_id>
Address: <DNS name/IP, or local>
URL: <URL or none>
Access: <local / ssh / pipeline / authenticated host agent>; alias: <connection alias or none>
Account: <runtime/deployment/diagnostics account, or none>
Checkout and working directory: <approved paths, or none>
Document root: <path or not applicable>
Runtime and services: <what executes or serves this instance>
Configuration and secrets: <locations and rotation procedure, never values>
Data, logs and backups: <locations, isolation and retention, or none>
Deploy, validate and reload: <approved commands/procedure, or none>
Verify: <redacted checks for this instance>
Rollback and recovery: <procedure, owner and emergency route, or none>
Allowed: <permitted operations>
Forbidden: <operations, data, credentials and paths never to use here>
Identity file: <location and expected host_id, or missing>

## Unmapped discoveries
| Observed fact | Where encountered | What is unknown | Owner to ask |
| --- | --- | --- | --- |
| <hostname, container, URL, path, service or account> | <non-secret source> | <machine and/or environment entry> | <operator/host owner> |

## Access requirements
Required accounts, roles, permissions, host verification and tools for each named entry.

## Reviewed
<date and evidence>
```

Environment IDs name instances, not physical machines. Use stable, meaningful IDs with an
instance discriminator; every ID is unique in the index and never reused for a different
instance. Update an entry when its facts change. If a host has several roles, its shared-host
record says so; the project record names each role as a separate entry. Do not infer staging
from a preview or development from the machine where the editor happens to open.

### Resolve what you encounter before acting

Whenever you encounter a hostname, `host_id`, container, URL, path, service or account, match
it to the **environment index** and its exact entry, even when the request named it:

1. Match verified stable machine identity first, then the instance's URL, container/service,
   paths and purpose. An SSH alias or current directory alone is not a match.
2. If exactly one entry matches, report that entry and machine before operating.
3. If none matches, several match, evidence conflicts, or the entry has unknown identity or
   purpose, **stop ordinary work and ask the operator/host owner which machine and environment
   it is**. Record the non-secret evidence under **Unmapped discoveries** and ask for the
   missing mapping; do not guess, connect to another environment or create a replacement
   entry as though it were confirmed.
4. After the answer, show the proposed entry/mapping for approval, update and read back the
   record. The bounded first-contact exception below permits identity enrollment only, not
   ordinary operations against an unknown instance.

The shared-host record owns host identity, OS/purpose, shared proxy/runtime/database/mail,
shared paths/accounts, ports, permissions, expected schedule definitions/cadence, logs/backups,
forbidden edits, reload and emergency procedures and durable decisions. Dated observations
belong in routine records. It also maintains a **Project environment records** list linking
each project that uses the host; add/remove that link whenever a project's host association
changes. A dedicated host is reached through its sole project environment record instead.

## Find it, create it, edit it

1. In board-first work, find `[devops scratchpad] <project>` on the selected board and use its
   repository URL to read repository `AGENTS.md` remotely when repository instructions are
   needed. In repository-first work, read its `AGENTS.md` for the board and project.
2. Find `[devops environment] <project>` before the first environment operation and whenever
   resuming the project. If present, read it and its shared-host reference.
3. If absent, gather evidence and ask the operator **once, in one numbered list**, for every
   missing essential: environments present; host identity/address/URL; connection/account;
   deployment/runtime/paths; configuration/data; allowed/forbidden operations; verification;
   backup/rollback; access owner; emergency procedure.
4. Show the complete proposed record and obtain approval before creating or substantively
   changing it. Create it assigned to devops, then read it back.
5. Update it in the same session when standing facts or policy change: a moved host, address,
   URL, account, path, runtime, pipeline, permission, verification, backup or recovery rule.
   Replace stale facts and advance `Reviewed`; do not append daily activity.
6. Ordinary task progress, deployments, incidents and verification results belong on work
   cards. The `[devops scratchpad]` draft holds current work, outstanding items and next action;
   it does not duplicate environment facts.

## Identify where commands actually run

Three identities are different and must be named before acting:

- **Agent session:** where the conversation runs.
- **Command runner:** where the available terminal/tool actually executes commands.
- **Target:** the project environment requested by the operator.

The terminal is not necessarily the machine shown by the editor, and an open directory never
proves production. Use the runner's non-secret identity evidence:

```bash
hostname
id -un
cat /etc/os-release
```

Check container markers (`/.dockerenv`, runtime metadata/cgroup) without dumping processes or
environment variables. Read the stable identity file when present:

- single-user local machine: `~/.config/agent-ops/identity`;
- remote/shared host: `/etc/agent-ops/identity`.

It contains only a stable `host_id`, for example:

```yaml
host_id: production-vps-1
```

Do not infer a host is only staging or production from its hostname. A shared machine has one
host ID and may host several isolated environments. `hostname`, OS and account support the
check; the stable ID and verified connection settle it. If identity is missing, disagrees or
cannot be established, stop and ask once. Never proceed from memory, repository name or path.

Report the result before work:

```text
Runner: container `runner-1` on machine `laptop-1`.
Target entry: `project-staging-bastion-1`; purpose: pre-release verification.
Target machine: `staging-vps-1`. Connection: ssh deploy@staging-vps-1.
Identity verified: yes.
```

## Establish identity during intake

1. Ask the operator to confirm the physical/virtual machine and its role(s).
2. Assign a stable `host_id`; do not reuse another machine's identifier.
3. With approval, create the minimal identity file with restricted ownership and no secrets.
   It identifies the machine; it is not a runbook or a second environment record.
4. Record its location and expected value in the environment record.
5. Read it back on every local operation or remote connection.

## Connect and work

1. Select the exact environment from the **project environment record** and read any
   shared-host environment record.
2. Identify the command runner as above; do not assume it is the target.
3. Use the documented access method and least-privilege account. For SSH setup or failure,
   follow [setup.md](setup.md); never improvise credentials.
4. Verify the remote host using its configured known-hosts/CA policy. Never disable host-key
   verification or accept an unknown key silently.
5. Verify remote account and `host_id`; confirm the working directory and target environment.
6. Execute only permitted operations through the documented pipeline/versioned script. A
   future authenticated host agent is an alternative constrained executor, not a second
   autonomous decision-maker.
7. Return only redacted results. Verify externally, record the work on its card and update
   standing facts in the environment record when necessary.

For a new host with no environment record or identity file, use only the explicitly authorized
first-contact/bootstrap procedure in [setup.md](setup.md). It permits verified host enrollment,
non-secret identity discovery and approved identity-file creation—not ordinary operations.
After reconnecting and verifying the new identity, create the environment record before work.

If the record, connection, identity or permission cannot be verified, stop ordinary work. Do
not operate from cached instructions or a remembered server. Only the bounded new-host intake
exception above may precede the environment record and identity file.

## Local previews and production

Local development can run tests and an isolated preview when the project environment record
permits it. If no dedicated staging instance exists, record `Staging: none`. Use a separately
named local or explicitly authorized isolated shared-host preview. Separate configuration,
runtime identity, data and credentials are required; sharing production configuration, data
or credentials is never isolation. Do not use production as staging by default.

Production changes use the reviewed pipeline or versioned deployment procedure. SSH may invoke
that procedure or provide authorized read-only diagnostics. Direct production changes require
explicit break-glass authorization, before/after evidence and verification, then reconciliation
into version control and the normal deployment path. Record that work on its card, or in the
approved work-record location for an explicitly boardless project.

## Boardless projects

A boardless project cannot use board records. Before any environment operation, repository
`AGENTS.md` must name the approved access-controlled environment runbook plus its work-record
and immutable-observation locations. These must have equivalent ownership, contents and
verification rules. Ask once if absent. Never silently fall back to repository `AGENTS.md`,
a README or a machine's agent instruction file.
