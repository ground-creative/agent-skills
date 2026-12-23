# The environment document

Use before touching anything, and whenever something about a machine surprises you.

Every environment carries one document saying what it is and how to work on it. It is
the first thing you read and the first thing you update. Local laptop, build box,
staging, production, a device on a bench — each one has its own.

## Find it, in this order

1. **`AGENTS.md`** at the root of the working tree or the host's config directory. This
   is the usual name, and it is the agent's file.
2. **`CLAUDE.md`, `.github/copilot-instructions.md`, `README.md`** at the root, if there
   is no `AGENTS.md`. A repo may use one of these as its machine-or-project note.
3. **The operator's answer.** Nothing found: ask once — "where is the document for this
   machine: what runs here, how to reload it, what must not be edited?" Do not guess from
   what you remember of another machine.

One document per environment. A repository's own README describes the code; the
environment document describes the machine the code runs on. Two machines, two
documents, never one shared file with sections for each.

## What it must contain

Anything missing is the first thing you write, before the task you were given.

| Section                                                                | Because                                               |
| ---------------------------------------------------------------------- | ----------------------------------------------------- |
| What this machine is — provider, OS, purpose                           | so a stranger knows whether they are on the right box |
| What runs here — services, containers, processes, ports                | the map                                               |
| How to reach it and how to act on it — the command prefix, the account | saves an hour of guessing per session                 |
| How to validate and reload — the exact commands                        | the difference between a change and an outage         |
| Where the data is                                                      | what a backup must cover, and what a delete destroys  |
| What schedules exist, when they last ran, when they are next due       | the only answer to "is it alive"                      |
| What must not be edited                                                | the files whose loss is not a git checkout away       |
| Known quirks                                                           | the things that cost somebody a day                   |
| What was decided, and why                                              | so it is not re-decided next month                    |
| The date it was last reviewed                                          | a map with no date is a guess                         |

## Local environments count

A developer's machine, a build box, a test device — they are environments too, and they
fail differently: a different runtime version, an extension nobody installed, a path that
only exists on one laptop.

- **A local environment gets the same document**, shorter: what is installed, which
  versions, how to run the checks, how to reach the shared services, and which of the
  project's assumptions are not true there.
- **Never assume the local machine resembles production.** "It works on my machine" is
  a statement about the local document, not the code.
- **When a local environment is the only one**, say so plainly. A check that only ever
  ran locally has not been run where it matters.

## Recognising what you are on

Before the document is found — or when there is none — read the machine from what it
tells you. This is not the document; it is how you know which document to look for.

| Evidence                                                           | What it means                                                              |
| ------------------------------------------------------------------ | -------------------------------------------------------------------------- |
| `/.dockerenv`, a container hostname, `cgroup` naming docker or k8s | you are inside a container, not on the host. The host has its own document |
| `docker ps` returns services you did not start                     | a host running others' work — read before touching anything                |
| `systemctl` exists and has units                                   | a long-lived server, likely production if it has a proxy and certificates  |
| no `systemctl`, a laptop hostname, a desktop environment           | somebody's workstation; production facts do not apply                      |
| the tree is a git checkout with a remote                           | the code came from somewhere, and that somewhere is authoritative          |
| the tree has no `.git`                                             | the code was copied, and this copy is the only one — say so before editing |
| a `Makefile`, `package.json`, `composer.json`, `requirements.txt`  | the project's own commands exist; use them, not your habits                |
| `/etc/nginx`, `/etc/apache2`, a proxy on 80/443                    | something routes traffic here; find out what before deploying              |
| certificates with dates                                            | something renews them, or nobody does. Find which, and when                |

Two questions the evidence must answer before any work:

1. **Is this the machine the work runs on, or a copy of it?** Acting on a copy and
   reporting it as done is the most expensive mistake available.
2. **Who else is on here?** A shared machine means every change has a second audience.

State which it is, once, at the start. "This is a container on a shared host; the host
document is elsewhere" prevents an hour of editing the wrong layer.

## When it does not exist

Do not proceed on assumptions. That is how a session spends an hour on the wrong host.

1. **Ask the operator once**, naming what you need: "which machine is this, and where is
   its document?"
2. **Write the document from what you can see** — OS, running services, listening ports,
   mounts, schedules — then show it and have it corrected.
3. **Say it was missing.** A machine that arrived undocumented is a finding, and the
   operator should know it was true today.

## How to write it

Work from evidence, never from habit. Everything below is a command whose output you put
in the document.

| Section                      | Get it from                                                                                                       |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| What this machine is         | `hostname`, `cat /etc/os-release`, the provider's panel                                                           |
| What runs here               | `systemctl list-units --type=service --state=running`, or `docker ps`; process identity without command arguments |
| Ports and what listens       | `ss -tlnp`, or the runtime's own port mapping                                                                     |
| Mounts and where the data is | `findmnt`, then the directories that grow                                                                         |
| Schedules                    | `systemctl list-timers`, `crontab -l`, or whatever the runtime uses, with secret values redacted before output    |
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

**You maintain it.** Not the developer — he does not own the machine, he reads the map
to know what he deploys to, and tells you when it is wrong.

The document is not written once. It changes with the machine.

- **Same session, same change.** The moment you move a path, open a port, add a service,
  change a schedule or learn a quirk, the document changes too. Not "later", not "in the
  PR description".
- **Update, do not append.** A changed fact replaces the old line. A document with both
  the old and the new truth is worse than no document, because it looks authoritative.
- **The Decisions section grows, the map is corrected.** A decision is added and dated;
  a path is replaced.
- **Move the reviewed date** at the top. It is how a reader judges how much to trust the
  rest.
- **Say what changed and why in the commit** if the document is versioned. It is the one
  file whose history someone will want.

## What it is not

- **Not a place for the task.** Work goes on the board. The document says how the machine
  is, not what was done to it today.
- **Not a copy of the project's README.** Code and checks belong with the code.
- **Not a skill.** It is true of one machine, and it is wrong everywhere else.

## Never

- Never put a machine's paths, ports or quirks into a skill. They are wrong on the next
  machine.
- Never write the document from memory of a different machine.
- Never let a discovered quirk stay in the conversation. It goes in the document, or it
  is lost.
