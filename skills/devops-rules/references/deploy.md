# Deploy and rollback

Use when putting a known commit onto a running system, or taking it back off.

Run the steps in order; each is the rollback for the next. Machine paths and commands
belong in that machine's host document, not here.

## Before anything

Know three things before you touch the system:

1. **Which deployment this is.** Which branch the deployed tree tracks, and which
   commit you are about to ship.
2. **That it is clean.** No uncommitted changes, no hand-edited files, no "just this
   one fix" made directly on the server.
3. **That it was reviewed.** The commit you deploy is the commit that passed review.

## Back up first, and record where

Back up what cannot be recovered from the repository:

- the served tree, as it is now;
- the data the application writes;
- the live configuration, including secrets;
- whatever routes traffic to it — server config, proxy config, DNS records;
- the record of where the backup went, in a place you will still find tomorrow.

The repository is recoverable. Data, configuration and routing are not.

## Configuration migration

A rebuild renames keys, moves a file out of the served root, or changes which
configuration file is read. Treat that as a migration, not a copy.

- Read the old configuration and list every key and whether it holds a value. Never
  print secret values.
- Write the new configuration at the path the new code expects, outside the served
  root.
- Confirm it is ignored by version control, and confirm the application can read it
  from the environment it actually runs in — not from your shell alone.
- Keep the old file in the backup. Never leave two configuration files where one
  application might read the wrong one.

## Verify before it is live

Unreleased code runs where production-like conditions exist, not on the machine you
happen to be typing on, and not through a development server that ignores server
rules. If a preview mechanism exists, this is what it is for.

- The real web server, so rewrite rules and access rules apply.
- The real configuration path.
- The real TLS path, if the change touches headers, cookies or external assets.
- Every locale the product publishes.
- The failure paths: missing token, wrong method, oversize body, missing key.

## Deploy

Deploy the known commit, not a working tree.

- Take the commit from the remote, not from local uncommitted work.
- After switching the tree, remove what the new version no longer uses and the old
  version left behind — dead build directories, vendored folders, obsolete paths.
  Check what is ignored by version control before deleting; anything ignored that the
  new version needs must stay.
- Fix permissions and ownership the way the runtime expects, and confirm the runtime
  user can write where the application writes.

## Smoke test what is live

Response codes on the homepage are not a smoke test.

- Every public entry point, every locale, in one sweep.
- Each endpoint the change touches, including the ones that should refuse.
- The administrative or back-office entry, if it can be affected.
- Generated artefacts — sitemaps, feeds, index files — if the change feeds them.
- From outside the network, over the public address, because that is the path a
  visitor takes.
- In the logs: errors caused by your own smoke requests, not just their status codes.

A redirect where a language is negotiated is correct. A refusal on an endpoint
without a token is correct. A server error anywhere is not.

## What runs itself

Anything scheduled is part of the deployment. After a deploy that moves an entry
point, confirm:

- the schedule still names a file that exists;
- the job still runs as the right user with the right permissions;
- the last run actually succeeded, rather than existing in the schedule.

A stale scheduled path fails silently and only the logs will say so.

## Rollback

A rollback restores the whole working state, not just the code:

- the served tree as it was;
- the data as it was, if the change wrote to it;
- the configuration the old version reads;
- whatever routes traffic, if that changed.

Then confirm the thing serves again, from outside, over the public address.

Two truths worth stating before anyone counts on a rollback:

- A rebuilt version's previous commit is usually not directly deployable: its
  builder, document root and configuration layout are gone. Restoring a backup is the
  rollback; reverting a commit is not.
- A backup that was deleted on request is not a backup. If that has happened, say so
  explicitly rather than implying a safety net exists.

## After

Two different messages, to two different readers. Do not merge them.

**On the card — to the developer.** What changed, the commit, and what he must do
next. Nothing about the server, nothing about what to confirm, nothing that is not
his to fix. Two lines is a good card comment.

**To the operator — in the conversation.** The commit, what was verified and how,
what he must confirm on the live site, what is still open. This is where the check
results, the locale counts and the host changes belong.

Move the card only when the thing that serves it is verified.
