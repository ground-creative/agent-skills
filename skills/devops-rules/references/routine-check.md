# The routine check

Use before a release, after a release, or on the operator's cadence.

Run one group at a time when asked a specific question ("how is disk?"); run all of
them for a full check. Each group stands alone — nothing depends on reading the others.
Record the result where the next person will find it.

## Where the record lives

The host, next to its own documentation — not in the board, not in a card, not in a
chat. It is where the subject is, an operator with shell access can read it, and it
survives the conversation.

**One file per check, named by date.** Not one growing file:

```
<sitemap>/routine/2026-12-17.md
<sitemap>/routine/2026-12-10.md
```

Why this and not an append-only file: an append-only log needs prepending to keep
newest first, which is a rewrite of the whole file every time, and it grows without
bound while going unread. A dated file is written once and never edited.

## Reading it

Recent history is the last few files — no parsing, no scrolling:

```bash
ls -1 <dir>/routine/ | sort | tail -5          # the last five checks
cat <dir>/routine/$(ls -1 <dir>/routine/ | sort | tail -1)   # the latest
grep -l "Open:" <dir>/routine/*.md              # every check that left something open
```

The latest file is the current state of the machine. Nothing else needs to be
maintained.

## Trimming it

Each file is a few lines; a year of weekly checks is about 2 KB, so this is not a
space problem. Trim on age, not size:

```bash
find <dir>/routine -name '*.md' -mtime +365 -delete    # keep a year
```

Run it from the same place the check runs — a calendar reminder, a scheduled job, or
a line in the check itself. Or keep the last N files:

```bash
ls -1t <dir>/routine/*.md | tail -n +53 | xargs -r rm    # keep the newest 52
```

Two rules: never edit a dated file after writing it, and never let the directory grow
without a deletion rule — an unread log with no retention is the same mistake as an
unrotated log.

## What an entry contains

```markdown
# Routine check — <date>

Space: 8% used, 176G free.
Growth: logs 12M, backups 0, sites 74M. No unbounded file found.
Exposure: 80/443 public, 8443 public, 81 loopback.
Certificates: 41 days to the soonest; renewal last ran <date>.
Scheduled work: 2 jobs; 1 points at a missing file.
Runtime health: 3 services up, 0 restarts.
Backups: none since <date>.
Updates: 0 held back.

Open: no backup of any kind. Reported to the operator.
```

A check that found nothing still records the numbers — "all fine" alone is
indistinguishable from a check that never happened.

The board gets a card only when a check finds something that needs doing. The record
itself does not belong there — a growing list inside a project is noise.

## The check

Eight groups. Run them in order for a full check, or pick the one you were asked
about. None depends on another.

| Group            | Question it answers                                  |
| ---------------- | ---------------------------------------------------- |
| 1 Space          | Is the disk filling?                                 |
| 2 Growth         | What is getting bigger, and is it bounded?           |
| 3 Exposure       | What is reachable that should not be?                |
| 4 Certificates   | What expires soonest, and did renewal run?           |
| 5 Scheduled work | Did the jobs run and succeed?                        |
| 6 Runtime health | Are the services up, and why did they restart?       |
| 7 Backups        | When was the last one, and has a restore been tried? |
| 8 Updates        | What is held back or unpinned?                       |

Each group below says what to run and what is worth noticing.

**Space, before anything else**

- Free space on the disk holding the deployments.
- The largest directories, with the deployment, log and backup directories broken
  out — they are the usual suspects.
- Inode usage. Exhaustion looks exactly like a full disk while space remains.

**Growth**

- Size and age of the log directory, and the largest single log.
- Size and age of the backup directory, and when the newest backup was taken.
- Anything with no retention rule is a finding, not a future problem.

**Exposure**

- Published ports on the runtime, and which are bound to loopback rather than to the
  public address.
- Anything reachable from the internet that should not be: admin panels, database
  ports, diagnostic endpoints.

**Certificates**

- What expires soonest, and by how long.
- When renewal last actually ran — a renewal timer that exists but has never
  succeeded is worse than none, because it is believed.

**Scheduled work**

- Every scheduled job: does its target still exist, did it run, did it succeed.
- The ones that write to a path a deploy may have moved.

**Runtime health**

- Every container running, restart policy set, and the restart count since it started.
- Resource usage: memory and CPU against limits, if limits are set.

**Backups**

- The newest one, its size, and where it is stored. On the production disk is not
  stored.
- When a restore was last tried. Never is a finding.

**Updates**

- Host packages held back or pending a reboot.
- Base images behind their source.
- Anything whose version is not pinned.

## Reporting

To the operator, in four lines at most:

```
Checked <host> <date>. Space 8% (14G of 197G). Logs 12M, backups 0.
Findings: <the one or two that matter, or "none">.
Needs: <the action, or "nothing">.
```

That is enough to decide. A long report is not a better check.

## Recording

Write the entry to `<dir>/routine/<date>.md` in the shape shown under _What an entry
contains_. One file per check, written once, never edited afterwards.

Then update the host's own map if the check revealed that the map is wrong — a port
that moved, a service that is not where it is described, a job that nobody knew was
scheduled. A check that finds nothing wrong but leaves the map stale has done half its
job.

## The project records

Only when the operator explicitly authorized a host-wide check: read each board-backed
project record on this host — `[devops record] <project>`. Records retain their devops
assignee and current status; do not set every record to `In progress`. Skip boardless
projects, unrelated cards and other hosts. Read what each project is, where it is at,
which _Checked_ dates are stale and what is open. A stale row is a finding for the report;
updating that row is the record's own edit.
