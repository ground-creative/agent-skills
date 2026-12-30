# Environment access and identity

Use before any environment operation, and whenever the machine or connection surprises you.
The full record schema and its board lifecycle are in
[environment-record.md](environment-record.md). Host SSH and first-contact procedures are below.

## Read the runbook, then identify the runner

1. Resolve the project declaration from repository `AGENTS.md` when working repository-first,
   or discover that repository URL from the board's `[devops scratchpad] <project>` when
   working board-first. Read instructions remotely; no clone is required. On a board-backed project,
   find `[devops environment] <project>` and any linked shared-host record. On a boardless
   project, resolve its declared approved environment/work/observation locations; ask once
   and write any missing references before operating.
2. Distinguish the **agent session**, the **command runner** executing your tools, and the
   **requested target environment**. An editor workspace, local checkout or remote directory
   does not establish any of them.
3. Identify the runner using non-secret evidence: `hostname`, `id -un`, OS, container markers
   and its stable identity file. Never dump processes, configuration or environment variables.
4. Compare the runner and target. State whether work is local or requires SSH, a pipeline or
   an authenticated host agent. Verify remote identity, account and host key before acting.
5. If the record, identity, host key, account or permission is missing or contradictory, stop
   ordinary work and ask once. Never guess from a hostname, repository name, directory or
   memory. **New-host exception:** before a record/identity exists, only the bounded authorized
   first-contact procedure below may perform host enrollment, non-secret identity discovery
   and identity-file creation. Reconnect, verify identity and create the environment record
   before ordinary operations.

The identity file is only a machine marker: `~/.config/agent-ops/identity` for a single-user
local machine, `/etc/agent-ops/identity` for a remote/shared host. It contains a stable
`host_id`, no credentials and no environment details. Devops provisions it with approval
during intake, records it in the environment record and verifies it at each connection.

## Remote-host SSH and identity

Git hosting authentication is not runtime access. For an existing environment, read its
[environment record](environment-record.md) for host ID, address, account, allowed operations
and host-verification policy before connecting.

1. **Use existing authorized access first.** Check local agent/credential availability through
   a non-disclosing check. Do not generate another key merely because one is not visible.
2. **If a dedicated key is needed, obtain operator approval.** Create it locally with
   `ssh-keygen -t ed25519`, protect it with the system credential manager/SSH agent and give
   the operator only the `.pub` public key. Never display or transmit the private key.
3. **Authorize only the documented remote account.** The remote administrator installs the
   public key for that account with least privilege: read-only diagnostics or the named
   deployment procedure, not unrestricted root by default. Record owner, purpose and rotation
   procedure in the environment record, never key material.
4. **Verify the host before authentication.** Use its configured known-hosts entry or SSH CA.
   If unknown or changed, stop and have the operator verify its fingerprint independently.
   Never use `StrictHostKeyChecking=no` or blindly accept a new key.
5. **Enroll or rotate trust explicitly.** After independent verification, the operator or
   approved local trust procedure writes that verified host key/CA into the user's known-hosts
   or SSH configuration. For rotation, preserve the old entry until the replacement connection
   verifies, then remove the obsolete entry with approval. Reconnect and repeat identity checks.
6. **Connect using the documented address/account and agent.** Confirm remote account and the
   identity file (`/etc/agent-ops/identity`; local equivalent `~/.config/agent-ops/identity`)
   with only its expected `host_id`. On mismatch, stop and ask which machine and named
   environment was reached. Do not try alternate accounts/addresses, change trust or perform
   further discovery until the mapping is resolved and approved.
7. **Test only the permitted operation** and return redacted results. A successful connection
   does not prove permission to deploy, edit configuration or access another project's data.

### First contact, before an environment record exists

This is a bounded intake exception, not permission to operate the host:

1. Obtain approval for first contact, intended address/account and independent host-fingerprint
   verification. Before connecting, the operator identifies the intended machine and purpose
   and approves its planned `host_id` and named project environment entry. If uncertain, stop.
2. Establish verified host trust and authorized access as above. Run only `hostname`, `id -un`,
   OS/container identification and an identity-file presence check; no services, configuration,
   processes, data or environment dumps. Any unexpected identity stops discovery: ask before
   trying another target or account.
3. Confirm the reached machine is the approved target and its stable `host_id`, plus which
   named project environment instance(s) it hosts. With approval, the host administrator creates
   `/etc/agent-ops/identity` (or the single-user local equivalent), owned by that administrator
   and not writable by deployment accounts. It contains only `host_id`, no secrets or
   environment details.
4. Read it back, disconnect and reconnect through the verified trust path. Confirm account and
   `host_id` again.
5. Draft the complete environment record with one named entry per discovered instance from
   sanitized evidence and operator answers. Resolve any unknown machine/instance mappings
   before including them; obtain approval and read the record back. Only then perform
   ordinary environment operations.

The identity file is provisioned during this bootstrap; it is not a prerequisite for the
initial non-secret discovery connection. If any bootstrap verification fails, stop without
operating or creating a partial runbook.

## What it must contain

Anything missing is the first thing you raise, before the task you were given. Draft the
correction, stop and ask for missing facts; obtain approval, update the record and read it
back. Never infer machine identity, environment purpose or access from an encountered name.

| Section                                                                | Because                                                       |
| ---------------------------------------------------------------------- | ------------------------------------------------------------- |
| What this machine is — provider, OS, purpose                           | so a stranger knows whether they are on the right box         |
| What runs here — services, containers, processes, ports                | the map                                                       |
| How to reach it and how to act on it — the command prefix, the account | saves an hour of guessing per session                         |
| How to validate and reload — the exact commands                        | the difference between a change and an outage                 |
| Where the data is                                                      | what a backup must cover, and what a delete destroys          |
| What schedules exist, expected cadence and owner                       | defines what should run; observations live in routine records |
| What must not be edited                                                | the files whose loss is not a git checkout away               |
| Known quirks                                                           | the things that cost somebody a day                           |
| What was decided, and why                                              | so it is not re-decided next month                            |
| The date it was last reviewed                                          | a map with no date is a guess                                 |

## Local environments count

A developer's machine, build box or test device can host an environment too. Name each
project instance separately with its kind, purpose, machine identity and permitted use.
One machine may host development and preview instances; several machines may host staging
or production instances. The command runner itself is not automatically an environment
instance. Local checks never prove production behavior or inherit production data/credentials.

If staging is absent, record `Staging: none`; use a named local preview or explicitly
authorized isolated shared-host preview. Separate configuration, runtime identity, data and
credentials are required. Production is not the default staging substitute.

## Resolve every encountered machine or instance

Before operating, match each encountered hostname, `host_id`, container, URL, path, service
or account to exactly one named environment entry. Stable machine identity settles the
machine; the entry's URL, runtime and paths settle the project instance. Hostname, SSH alias,
repository name and current directory are only supporting evidence.

If none or several entries match, if identity conflicts, or if the instance's purpose is
unknown, stop and ask the operator/host owner: **which machine is this, and which named
project environment is it for?** Record the non-secret evidence and missing mapping in
**Unmapped discoveries**. Never guess or silently create an environment from the machine
you happen to be using. After the answer, obtain approval for the entry update and read it
back. Only the bounded new-host intake exception permits identity discovery before mapping.

## Recognising what you are on

Hostname, OS, current account, container markers and the stable identity file are supporting
evidence. A hostname can change or collide; a container hostname identifies a container, not
its host. A git remote identifies source, not the deployed target. A proxy or certificate
suggests a role but does not prove it.

Stable host identity, authenticated access and the selected environment record must agree
before work proceeds. Report the runner, target and connection, for example:

```text
Runner: container `runner-1` on machine `laptop-1`.
Target entry: `project-staging-bastion-1`; purpose: pre-release verification.
Target machine: `staging-vps-1`. Connection: ssh deploy@staging-vps-1.
Identity verified: yes.
```

## When it does not exist

1. Ask the operator once for the missing environment, host identity, address, URL, connection,
   account, deployment, permissions, configuration/data, verification, recovery and access
   owner — all in one numbered list.
2. With approval, create the minimal `host_id` identity file and the complete environment
   record through [environment-record.md](environment-record.md).
3. Read both back. Missing identity or an unreadable record blocks the environment operation.

## How to write it

Work from evidence, never from habit. Everything below is a command whose output you put
in the document.

| Section                      | Get it from                                                                                                       |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| What this machine is         | `hostname`, `cat /etc/os-release`, the provider's panel                                                           |
| What runs here               | `systemctl list-units --type=service --state=running`, or `docker ps`; process identity without command arguments |
| Ports and what listens       | `ss -tlnp`, or the runtime's own port mapping                                                                     |
| Mounts and where the data is | `findmnt`, then the directories that grow                                                                         |
| Schedules                    | approved redacting schedule reader or operator-supplied sanitized inventory; never raw `crontab -l` output        |
| What must not be edited      | the files that are root-owned, or hold secrets, or are not in git                                                 |
| Quirks                       | whatever surprised you — write it the moment it does                                                              |

Never copy raw process arguments, environment values, configuration or credentials into
command output or this document. Process listings can contain passwords and tokens; use a
non-disclosing system view. If an observation command cannot suppress them, ask the operator
for the sanitized result. Follow [secrets.md](secrets.md).

**Write it in the order you learned it**, and say where each fact came from when it is
not obvious. A future reader can then tell a fact from an inference.

**Show it before it is used.** The operator knows facts you cannot detect: what the
machine is for, what is scheduled to change, what was deliberately left broken.

## How to update it

**Devops maintains the board environment record.** The developer does not edit it. Creation
and substantive standing-policy changes require operator approval and read-back.

- **Same session, same change.** A moved path, opened port, new service, changed schedule or
  newly learned standing quirk updates the record with the work.
- **Update, do not append.** Replace stale facts and advance the reviewed date. A dated
  routine record owns observations; a work card owns actions and verification.
- Project records link to their shared-host record rather than copying its services, paths,
  accounts, schedules, logs, backups or durable decisions.
- If the record cannot be read or required standing changes cannot be saved, the environment
  operation is incomplete. No local runbook fallback.

## Production and emergencies

Production uses its reviewed pipeline/versioned deployment procedure. SSH may invoke that
procedure or provide authorized read-only diagnostics. Direct changes require explicit
break-glass approval, before/after evidence, verification and reconciliation into version
control and the normal deployment path. Record the work on its card, or in the approved
work-record location for an explicitly boardless project.

A future authenticated host agent may act as a constrained executor for status, validation,
deployment, rollback and smoke tests. It does not independently choose scope, acceptance or
policy. Local devops retains coordination and board accountability.

## Boardless projects

Boardless projects have no board environment record. Before operating their environments, ask
the operator for an explicitly approved access-controlled runbook with equivalent ownership,
identity, access, deployment and recovery information. Never silently substitute repository
`AGENTS.md`, a README or an arbitrary machine agent file.

## What it is not

- **Not a task or activity diary.** Work goes on work cards.
- **Not a copy of repository instructions.** Code and checks belong with the code.
- **Not a skill.** A skill holds rules for every host; the environment record holds one
  project or shared host's facts.

## Never

- Never put a machine's paths, ports or quirks into a skill. They are wrong on the next
  machine.
- Never operate when runner identity, target identity, host key, account or permission is
  unverified.
- Never store secrets, private keys, session data or personal data in environment or identity
  records.
- Never let a discovered standing quirk stay only in chat or memory.
