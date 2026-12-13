# Git

Work lands on `dev`. `main` is merged from `dev` after review, by someone other
than the person who wrote the change. You do not merge, and you do not push
`main`.

This file is the procedure for **git work in a repository** — committing,
pushing, pull requests, conflicts. It applies to every such job, whichever
card or reference led there. It does not cover the board itself: cards are
issues, not git objects, and their rules live in [board.md](board.md).

## The remote

**Prefer SSH for the remote.** HTTPS asks for credentials on every push;
SSH key once, configured in the repository, and pushes run without prompting:

```bash
git remote set-url origin git@github.com:<owner>/<repo>.git
```

**If a remote or its keys are already stated in the card's task, use
exactly that** — a deploy key that works for one repository fails on
another, and the task is where the working setup is written down. When you
set up or change a remote, say so in the card so the next job does not
rediscover it.

## The branch you work on

**`dev` is the working branch.** Fetch and pull it before you start, so your work
is against what exists now rather than what existed when you last looked.

```bash
git switch dev
git pull --ff-only
```

`--ff-only` is not decoration. It makes a diverged history fail loudly instead of
creating a merge commit nobody asked for.

**A topic branch is optional.** When the change is large, or you want it reviewed
before it joins `dev`, branch from `dev`:

```bash
git switch -c fix/contact-validation
```

Name it for the change, not for yourself: `fix/…`, `feat/…`, `chore/…`.

**`main` is never yours.** Not to commit to, not to push to, not to force. If you
find yourself on `main`, switch off it before you touch anything.

## Committing

Look at what you are about to commit before you commit it:

```bash
git status          # are all of these mine? are any of them secrets?
git diff            # did I change anything I did not mean to?
```

Stage specific paths rather than everything. `git add -A` picks up whatever else
is lying in the tree, including files you did not create and should not ship.

The message says what changed and why:

```
Short imperative summary

Why this change was needed and what it affects.
Not a restatement of the diff.
```

The subject states the change; the body states the reason. If the reason is
"because the task said so", say what the task was protecting.

**Never commit a secret.** `.env`, a config file holding credentials, `*.key`,
`*.pem`, a token, a connection string. `.gitignore` should already cover them —
if it does not, that is the bug to fix first.

**Never commit generated output by accident.** If a project commits build output
on purpose, its README says so. If you are unsure, ask instead of committing a
few hundred generated files.

## Pushing

```bash
git push origin dev                 # working directly on dev
git push -u origin fix/topic-name   # your own topic branch
```

Then open a pull request into `dev`.

**`git push origin main` is never correct.** There is no situation in which it is
the right call from a developer machine.

## Opening a pull request

Into `dev`, not `main`. The description carries four things:

1. **What changed** — one or two sentences.
2. **Why** — the problem or the requirement it answers.
3. **How it was verified** — the commands you ran and what they returned. "Tested
   locally" is not verification; `./build.sh --check` passing is.
4. **What a reviewer must know** — a config key, a migration, a deploy step, a
   follow-up that is deliberately not in this change.

One topic per pull request. An unrelated bug you noticed goes in its own change,
raised separately — not bundled here.

**The pull request names the card it belongs to** — `Closes #N` in the
description. GitHub then shows the pull request on that card, and the card on
the pull request. The card holds the plan; the pull request holds the change;
one line joins them. See [board.md](board.md).

## When a merge or rebase conflict happens

Update first; the conflict is usually older than it looks:

```bash
git switch dev
git pull --ff-only
git switch fix/topic-name
git rebase dev          # or: git merge dev
```

**Resolve it only if the answer is clear from the code, the README, and the
project's own checks.** If it is clear, resolve it, run the checks, push.

**If it is not clear, do not guess.** Guessing produces a bug that is far more
expensive than the question. Instead:

```bash
git rebase --abort      # or: git merge --abort
```

Then keep the work and raise it:

```bash
git switch -c conflict/<short-topic>
git commit -am "WIP: <topic> — blocked on merge conflict"
git push -u origin conflict/<short-topic>
```

Create a card naming that branch and the conflicted paths, and stop. The work is
safe on the remote, the conflict is described, and someone who knows the code
decides. See [board.md](board.md) for how a card is made.

## Never

- `git push origin main` — even if a configuration rejects it, do not try; asking
  to merge a pull request is not your call either, and saying so beats doing it.
- `git push --force` to `dev`, `main`, or a branch someone else may have pulled.
- `git commit --amend` on a commit already pushed to a shared branch.
- `git reset --hard` to tidy up — it discards work with no recovery.
- `git clean -fdx` in a project — it deletes untracked files, which in these
  projects includes per-server configuration and uploaded content.
- `git rebase` a shared branch. Rebase your own unshared topic branch only.
- Merge a pull request. That is not your call.
- Invent a conflict resolution in code you did not write.
