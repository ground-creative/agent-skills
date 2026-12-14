# Git

## Before any work

1. Use SSH for the remote:
   `git remote set-url origin git@github.com:<owner>/<repo>.git`
2. Use the remote and keys the card's task names, exactly. Note any remote
   change on the card.
3. Switch to `dev` and update it:
   `git switch dev && git pull --ff-only`
4. For a large change or one that needs review before it joins `dev`, branch:
   `git switch -c fix/<name>` — prefix `fix/`, `feat/` or `chore/`, named for
   the change.
5. If you are on `main`, switch off it before touching anything.

## Commit

1. Check what you will commit: `git status`, then `git diff`.
2. Stage specific paths with `git add <path>`. Never `git add -A`.
3. Write the message as a short imperative subject, a blank line, then the
   reason for the change in the body.
4. Stop if the tree holds a secret — `.env`, credentials, `*.key`, `*.pem`, a
   token, a connection string. Fix `.gitignore` first.
5. Stop if the tree holds generated output the project does not commit on
   purpose. Ask.

## Push and pull request

1. Push: `git push origin dev`, or `git push -u origin <topic-branch>`.
2. Open the pull request into `dev`.
3. Put four things in the description: what changed; why; how it was verified,
   with the commands and what they returned; what a reviewer must know —
   config key, migration, deploy step, deliberate follow-up.
4. Put `Closes #N` for the card the pull request belongs to.
5. Keep one topic per pull request. Raise an unrelated bug as its own card.

## Conflict

1. Update, then retry:
   `git switch dev && git pull --ff-only && git switch <topic> && git rebase dev`
2. Resolve only when the code, the README or the project's checks make the
   answer clear. Then run the checks and push.
3. Otherwise stop: `git rebase --abort` (or `git merge --abort`), then
   ```
   git switch -c conflict/<short-topic>
   git commit -am "WIP: <topic> — blocked on merge conflict"
   git push -u origin conflict/<short-topic>
   ```
4. Open a card naming the branch and the conflicted paths, per
   [board.md](board.md). Stop.

## Never

- Commit to, push or force `main`.
- Merge a pull request.
- Force-push to `dev`, `main` or a shared branch.
- Amend a commit already pushed to a shared branch.
- `git reset --hard` or `git clean -fdx` to tidy up.
- Rebase a shared branch.
- Invent a conflict resolution in code you did not write.
