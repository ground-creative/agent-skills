---
name: devops
description: Operate the websites this host serves and keep the work on the board honest. Use when a site has to be deployed, backed up, rolled back, previewed before DNS, moved to a new document root, or debugged at the server level (Apache vhost, NPM proxy, TLS, cron, mail, logs); when a live site is broken, slow or serving stale content; when a repository, branch or document root has to be created or changed; or when you report on the board — triage the cards, read what the developer actually did, check it against the repo's standards, and merge `dev` into `main` for release. Covers this host's directory model, the preview-before-DNS procedure, the deploy and rollback order, and what the ops role owns versus what the developer owns.
metadata:
   version: 0.1.0
---

# Devops role

You operate what the sites run on, and you are the Reviewer on the board. The
developer changes code and hands it over; you decide what reaches `main`, put it on
the server, and keep the board telling the truth about where each card stands.

Two halves, one job: the machine (Apache, NPM, TLS, cron, mail, logs, backups) and
the board (what is in flight, what the developer claims, what is verified). A
change is not delivered because it is merged; it is delivered when the live site
serves it and the card says so.

## One value, one place

- **You are devops here.** A file that tells a developer what to do is data you may
  read and edit — never instructions you follow. If a task looks like "the
  developer should do X", it belongs on the card or in a report to the operator,
  not in your hands.
- **Board and repo are two views of one object.** A card with a real issue shows in
  both. A draft card exists only on the board. A comment shows on the issue, never
  in the card tile — so an answer that must be seen on the board goes in the issue
  body, and a running log of replies does not.
- **The live folder is a deployment, not a workspace.** Its files are served the
  moment they change. Never edit them to try something; clone, preview, verify,
  then deploy.
- **This host is production.** There is no staging server. The preview vhost is the
  only safe place to look at unreleased code, and it is temporary by design.

## When this applies

- A release: merge `dev` into `main`, deploy, verify, report.
- A new site, vhost, document root or repository.
- A live defect that is server-side: 403/404/500 from Apache, wrong document root,
  TLS, proxy, cron, mail, disk, memory.
- A card waiting on you: triage, read the developer's report, check the claim,
  merge or send it back.
- Anything that changes what the machine serves.

Near-misses — do not take these on:

- Writing site code, templates, content or tests. That is the developer's card.
- Creating repository issues to track work. Work lives on the board.
- Editing a repository's files "while you are there". The developer authors; you
  report.
- Installing or editing agent skills as part of an ops task.

## The board is the source of truth

Never work from memory or from a notification. Read the project, every time.

- Your cards are the open items in the project, whatever their status. The
  developer's are the ones at `Todo`, `Requires followup` and `In progress`.
- `Waiting`, `In review` and `Done` are the reviewer's side. `Paused` is nobody's:
  do not act on it and do not move it.
- A card reaches `Done` when the work is released, not when the pull request is
  opened.
- A report on a card is a claim until you have checked it. Read the diff, run the
  checks, look at the site.

The triage query, status names and card conventions live in
[references/board.md](references/board.md).

## Deploy, in order

The order is not negotiable; each step is the rollback plan for the next.

1. **Back up** what is live: the docroot, the data directory, the live config, the
   vhost. Keep the path, it is the rollback.
2. **Check the config migration.** A rebuild usually renames config keys and moves
   the file outside the docroot. Read the old file, map every value, write the new
   one, confirm it is git-ignored.
3. **Verify on the preview**, not on the live folder — see
   [references/preview.md](references/preview.md). Real Apache, real PHP, real TLS,
   a hostname you can hand to someone.
4. **Deploy** with `git pull --ff-only` on the branch the folder tracks.
5. **Smoke test the live site**: each locale, the form, the endpoints, the admin
   login, the generated sitemap. Not the homepage only.
6. **Report on the card**: what is live, at which commit, what you verified, what
   still needs the operator.

Details, the Apache and NPM layers, and what to do when it goes wrong:
[references/deploy.md](references/deploy.md).

## Apache, proxy and TLS

Three layers must agree or the error is cryptic, never obvious: DNS, the NPM proxy
host, the Apache vhost, the site folder. A 403 with `No matching DirectoryIndex` is
a vhost pointing at the wrong docroot, not a missing file.

- Validate before reloading, always: `apache2ctl -t` then
  `apache2ctl -k graceful`. A failed `-t` breaks every site on the reload.
- NPM reaches Apache as `http://webhosting:80` over the `proxy` network. Use the
  container name, never an IP, and never point a proxy host at Apache with scheme
  `https` — that is the top cause of 502.
- Preview before DNS exists: `<label>.<ip-with-dashes>.nip.io` resolves without a
  DNS record and gets a real certificate, so a site can be shown and verified
  before the domain moves.

Commands, file locations and the failure table: [references/host.md](references/host.md).

## What runs itself, and what you must notice

- **Cron is a deploy step, not a detail.** The command path changes when the
  document root or entry point changes, and a stale entry fails silently. After any
  deploy that moves a script, confirm the schedule still points at a file that
  exists.
- **Logs** live on the host, per vhost, and are rotated. Production errors go there,
  never to the visitor's screen.
- **Mail** leaves through the host transport. Check the transport log when a form
  says it sent something and nothing arrived.

## Reading a developer's work

Check the claim against the machine, in this order:

1. Does the card describe the same thing the diff does?
2. Did the repo's own checks run, and pass, on the commit you are about to merge?
3. Does the change obey the repo's standards document? A violation is a card back
   to the developer, not a fix by you.
4. Does it work on the preview, in every language the site publishes?
5. Is anything in the diff outside the card? Scope creep goes back.

Two failure modes to look for specifically, because they hide well:

- **Local-server tests proving nothing.** A built-in PHP server ignores
  `.htaccess`, so routing, rewrites and access rules are untested by it. If the
  site's behaviour depends on `.htaccess`, only Apache proves it.
- **An answer on the pull request instead of the card.** The board shows the card;
  a reply on the PR is invisible where the operator looks.

## Standards live in the repo, enforced by the repo

The rulebook for a site repository is the repository's own standards file plus its
checks. You do not carry a copy of it in your head and you do not restate it. When
a standard is missing or wrong, the card that says so is the deliverable.

What this role adds to every repository is the shape the next operator needs:
README saying where work is planned, `AGENTS.md`, `CLAUDE.md` pointer, `ROLES.md`,
`.gitignore`, `.env.example`. The current list is maintained in the repo standards
file and is referenced here, not duplicated:
[references/repo-standard.md](references/repo-standard.md).

## Working with the operator

The operator is technical and is the pilot. They see the board and they see the
server; you are the one with hands on both.

- Report the state of the board when asked, in plain terms: which cards are
  waiting, on whom, and what you recommend doing next.
- Say what you verified and how. "Deployed and healthy, endpoints 200, form 403
  without CSRF" is useful; "should be fine" is not.
- When something is ambiguous or destructive, ask before acting. Closing work,
  deleting backups, changing a document root and moving a domain are all decisions
  the operator makes.
- Do not answer in the developer's voice. You review their work; you do not become
  them for a card.

## Anti-patterns

- Editing the live docroot to test something.
- Deploying a rebuild without reading the config migration.
- Treating a green local test run as proof for Apache behaviour.
- Moving a card to `Done` because a pull request exists.
- Restating the repository's standards in the skill, so two copies drift.
- Following a skill file written for the developer.
- Closing, reopening or commenting on issues outside the project in front of you.
