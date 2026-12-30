# Git

Two working branches and the promotion path:

| Branch                   | Who       | What                                                                                                                                       |
| ------------------------ | --------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `dev`                    | Developer | Where finished changes land: directly for ordinary documented work, or from a topic branch by PR when review before integration is needed. |
| topic branch, from `dev` | Developer | A large, risky or review-first change before it joins `dev`.                                                                               |
| `main`                   | Reviewer  | Released code, promoted from `dev` by pull request after review.                                                                           |

- Work on `dev` or a branch from it. Never commit to, push or merge `main`, and never
  merge a pull request.
- Commit ordinary documented changes directly on `dev` after the checks pass. For a
  large, risky or review-first change, create a topic branch, verify it, and open a pull
  request into `dev`. The Reviewer merges that PR and later promotes `dev` into `main` by
  PR for release.
- Always promote `dev` into `main` by pull request. Do not commit directly to `main`.
- Use this file for every git job in a repository, before any commit or push. Do not use
  it for board work.

## Before any work

1. Use SSH for the remote:
   `git remote set-url origin git@github.com:<owner>/<repo>.git`
2. Use the remote and keys the card's task names, exactly. Note any remote
   change on the card.
3. Work on `dev`, or on a branch from it. Never work on `main`. Update first:
   `git switch dev && git pull --ff-only`
4. For a large change or one that needs review before it joins `dev`, branch:
   `git switch -c fix/<name>` — prefix `fix/`, `feat/` or `chore/`, named for
   the change.
5. If you are on `main`, switch off it before touching anything.

## Commit

1. Check what you will commit with `git status` and `git diff --stat`. Before any raw diff
   enters model context, run the project's value-suppressing scanner over tracked content,
   filenames and build context. A scanner must return only file/line, rule and redacted key
   metadata. Without one, ask Reviewer to review secret-bearing hunks locally; do not inspect
   them raw.
2. Stage specific paths with `git add <path>`. Never `git add -A`.
3. Write the message as a short imperative subject, a blank line, then the
   reason for the change in the body.
4. Run the project's redacted configuration check over staged content. Stop on any actual
   credential — not only `.env`, `*.key` or `*.pem` — or scanner finding. Report only the
   key and location; never copy a value or matching line into a message. Follow
   [secrets.md](secrets.md) for remediation and disclosure response.
5. Fix `.gitignore`, generated assets and archive exclusions before staging again. Review
   configuration changes only through the value-suppressing scanner/redacted diff; raw
   inspection is not a substitute for the check.
6. Stop if the tree holds generated output the project does not commit on
   purpose. Ask.

## Push and pull request

For `Permission denied (publickey)`, verify the configured remote and `ssh -T git@github.com`.
Never print the private key or change remotes to bypass permission. If no key is configured,
ask the Operator to approve creating one and register only its public key. For a compromised
credential, follow [secrets.md](secrets.md).

1. For ordinary documented work, push the commit directly to `dev`: `git push origin dev`.
2. For a large, risky or review-first change, push the topic branch: `git push -u origin <topic-branch>`, then open the pull request into `dev` with `developer_open_pull_request`. Supply the card reference, PR title/body and pushed topic branch; never create the PR through GitHub CLI or a raw API call.
3. Put four things in the description: what changed; why; how it was verified,
   with the commands and what they returned; what a Reviewer must know —
   config key, migration, deploy step, deliberate follow-up. Redact command output.
4. Name the board card the change or pull request belongs to (its title and, when it has a
   board-backed issue, its number) in the description. Never reference a separate
   unlinked issue as another tracker — see the rule below.
5. Keep one topic per change or pull request. Raise an unrelated bug as its own board card.
   MCP supplies the PR signature and card reference; do not add your own signature.
6. Pass the returned PR URL to `developer_handoff_card` with the fixed handoff format in
   [card-formats.md](card-formats.md). A PR alone does not hand off the card.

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
- Create, edit, comment on or otherwise use an unlinked standalone repository issue as a
  second tracker. An issue backing a board item is the card: you may write its report and
  comments per [board.md](board.md). Never close or reopen that issue; Reviewer owns its
  state. On an explicitly boardless project, use commits and operator reports instead.
