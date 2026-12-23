# The routine check

Use before a release, after a release, or on the operator's cadence.

Run one group at a time when asked a specific question ("how is disk?"); run all of
them for a full check. Each group stands alone — nothing depends on reading the others.
Record the result where the next person will find it.

## Where the record lives

Every check produces one immutable board draft after its result is complete and approved:

```text
[devops routine] <host-id> / <YYYY-MM-DD>T<HH-mm-ss>Z / <check-id>
```

For a project-only check use `[devops routine] <project> / <YYYY-MM-DD>T<HH-mm-ss>Z /
<check-id>`; include its `host_id` and unique check ID in the body. The timestamp and check ID
distinguish separate groups, repeated checks and corrections on one date.

Keep active progress on the work card while the check runs. Once complete, create the draft
already at `Done`, assigned to the authenticated devops account, with the project value when
project-scoped and `Miscellaneous` for a host-only check. Show the complete result before
creation, read it back, then never edit it. A correction is a new unique record whose body
contains `Supersedes: <check-id>`; never rewrite the original.

These records contain infrastructure observations and are restricted to authorized
devops/operators. If board visibility cannot enforce that, ask for an approved
access-controlled equivalent before recording. Never include secrets or personal data.

Read recent records by exact title/timestamp, check ID and project/host scope. The latest
non-superseded record is the latest observation, not proof of current state; current activity
still comes from cards and repository/deployment evidence.

Retention is a policy decision recorded in the environment record. Any archival or deletion
requires operator approval; never run automatic deletion from the check itself.

On an explicitly boardless project, use the approved runbook's named access-controlled
observation store and work-record location instead. Its environment runbook must name both;
otherwise stop and ask before the check. The same unique IDs, result approval, read-back,
immutability and supersession rules apply.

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

A finding that needs action also gets a work record linking the dated observation: a work
card on a board-backed project, or the boardless project's approved work-record location.
That record owns subsequent progress; the observation remains unchanged. Do not copy a
growing history into an environment or project record.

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

Create the dated board record in the shape shown under _What an entry contains_. One record
per check, approved, read back and never edited afterwards.

If the check reveals that a standing fact is wrong — a moved port, changed service or unknown
schedule — propose the correction to the appropriate `[devops environment]` record, obtain
approval and read it back. Do not duplicate observations into that standing record.

## The project records

Only for an explicitly authorized host-wide check: read the shared-host environment record
and follow its maintained **Project environment records** links. A dedicated host instead
uses its sole project environment record. Do not scan unrelated cards or other hosts.
Boardless projects require their explicitly approved runbook. Read each project's current
next action, open work and stale verification dates; update only records whose current state
actually changed.
