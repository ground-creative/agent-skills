# The routine check

Use before a release, after a release, or on the operator's cadence.

Run one group at a time when asked a specific question ("how is disk?"); run all of
them for a full check. Each group stands alone — nothing depends on reading the others.
Record the result where the next person will find it.

## Where the record lives

The host, next to its own documentation — not in the board, not in a card, not in a
chat. A scratch pad on the machine is right: it is where the subject is, an operator
with shell access can read it, and it survives the conversation.

Keep one file per host, append-only, newest entry first. Each entry carries the date,
the findings, and what was done. "All fine" with no date is not a record; it is a
guess that nobody can audit.

The board gets a card only when a check finds something that needs doing. The record
itself does not belong there — a growing list inside a project is noise.

## The check

Eight groups. Run them in order for a full check, or pick the one you were asked
about. None depends on another.

| Group | Question it answers |
| --- | --- |
| 1 Space | Is the disk filling? |
| 2 Growth | What is getting bigger, and is it bounded? |
| 3 Exposure | What is reachable that should not be? |
| 4 Certificates | What expires soonest, and did renewal run? |
| 5 Scheduled work | Did the jobs run and succeed? |
| 6 Runtime health | Are the services up, and why did they restart? |
| 7 Backups | When was the last one, and has a restore been tried? |
| 8 Updates | What is held back or unpinned? |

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

## Recording, so the next person knows

Append to the host record:

```
## <date> — routine check
Ran: space, growth, exposure, certificates, schedules, runtime, backups, updates.
Findings: <what was wrong>.
Done: <what was fixed>.
Open: <what needs a decision>.
```

Then update the host's own map if the check revealed that the map is wrong — a port
that moved, a service that is not where it is described, a job that nobody knew was
scheduled. A check that finds nothing wrong but leaves the map stale has done half its
job.
