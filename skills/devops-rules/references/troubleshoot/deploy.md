# Troubleshooting a deploy

Use when a deploy fails, or when it went out and something is wrong.

## Before you debug, establish what is live

```bash
<the deployed tree>  → which commit is checked out
<the runtime>        → which artefact it is serving
```

Those two are often different. Until you know both, every theory is a guess.

## The smoke test fails

Do not roll back on the first failure. Find the class:

| Failure              | Usually                                           |
| -------------------- | ------------------------------------------------- |
| one page, one locale | the change itself                                 |
| every page, one site | the runtime, the configuration, or a bad artefact |
| every site           | the machine: disk, container, proxy               |
| intermittent         | state — cache, a connection pool, a lock          |

Ruling out the last two first is cheap and prevents rolling back a good release.

## It is live and wrong

1. **Stop the bleeding before diagnosing.** If the previous version is known good, roll
   back, then investigate with the pressure off. Say plainly that you rolled back.
2. **Compare the two.** The diff between what served and what serves now names the
   candidate.
3. **Check the configuration migration.** A deploy that moves a config file, a data
   directory or an entry point fails in a way code review cannot see.
4. **Re-run the same check that failed.** Not a similar one.

## Rollback

Rolling back is a deploy, and the same rules apply:

- back up what you are rolling back to, so the forward path is not lost
- the previous commit is often **not directly deployable** — its builder, its docroot
  or its configuration may be gone. Say so before anyone counts on it
- verify after rolling back, exactly as you did after deploying

## Scheduled jobs after a deploy

The one thing a deploy breaks silently. If the entry point moved, an existing schedule
now points at a file that does not exist and fails without saying anything.

Check every scheduled job after any deploy that moves a file. Check that it names
something that exists, not that the schedule is still there.

## What to report

The commit that is live, what you verified and how, what you rolled back and why, and
what remains. Numbers belong in the report to the operator, not on the developer's
card.

The paths for the machine you deployed to are in the selected
[environment record](../environment-record.md). Verify the command runner, target and
connection through [environment identity](../environment.md) before acting.
