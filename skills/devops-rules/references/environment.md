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

| Section | Because |
| --- | --- |
| What this machine is — provider, OS, purpose | so a stranger knows whether they are on the right box |
| What runs here — services, containers, processes, ports | the map |
| How to reach it and how to act on it — the command prefix, the account | saves an hour of guessing per session |
| How to validate and reload — the exact commands | the difference between a change and an outage |
| Where the data is | what a backup must cover, and what a delete destroys |
| What schedules exist, when they last ran, when they are next due | the only answer to "is it alive" |
| What must not be edited | the files whose loss is not a git checkout away |
| Known quirks | the things that cost somebody a day |
| What was decided, and why | so it is not re-decided next month |
| The date it was last reviewed | a map with no date is a guess |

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

## Who maintains it

**You do.** The agent keeps the map true; that is part of the job, not a favour.

- Every change to the environment updates the document **in the same session**: a new
  service, a moved path, a new port, a new schedule, a quirk found the hard way.
- A fact you discovered and did not write down is a fact the next session pays for
  again.
- The developer reads the same document. He does not maintain the machine, so he does
  not own its map — he reads it to know what he is deploying to, and tells you when it
  is wrong.
- The document is not a board card and not a chat message. A card records work; this
  records the machine.

## When it does not exist

Do not proceed on assumptions. That is how a session spends an hour on the wrong host.

1. **Ask the operator once**, naming what you need: "which machine is this, and where is
   its document?"
2. **Write the document from what you can see** — OS, running services, listening ports,
   mounts, schedules — then show it and have it corrected.
3. **Say it was missing.** A machine that arrived undocumented is a finding, and the
   operator should know it was true today.

## Never

- Never put a machine's paths, ports or quirks into a skill. They are wrong on the next
  machine.
- Never write the document from memory of a different machine.
- Never let a discovered quirk stay in the conversation. It goes in the document, or it
  is lost.
