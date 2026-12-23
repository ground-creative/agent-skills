# Troubleshooting git and pull requests

Use when a git call or a pull request does not work.

Run the failing command yourself first, in the repository it fails in. Git errors are
literal; the message names the reason.

## Push refused

| Message                                               | Cause                                             | Fix                                                                         |
| ----------------------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------------------- |
| `non-fast-forward` / `rejected`                       | the remote has commits you do not                 | fetch, then rebase or merge deliberately. Never force on a shared branch    |
| `Permission denied (publickey)`                       | the key offered is not the one the remote accepts | Confirm which key the tree uses before generating another                   |
| `protected branch`                                    | branch protection                                 | Push to the working branch. `main` is not yours unless the operator says so |
| `GH006` / `refusing to allow a Personal Access Token` | the token lacks write, or the org enforces SSO    | The scope is the finding. `setup.md`                                        |

## The pull request will not open

Three different faults, one sentence:

- **"No commits between"** — head and base are the same, or the work is already there.
- **"Not authorized"** — no push right on the head branch, or a fork without permission.
- **"Pull request already exists"** — name it, and comment there instead of opening a
  second one.

## The merge is blocked

Read the protection rules, then say which of these it is by name:

- required checks not passing — name the check, not "CI failed"
- required review missing — name who owes it
- a conflict — name the files
- a stale base — rebase, then re-run

"I cannot merge" is not a finding.

## History looks wrong

- **A commit is missing** — check which branch you are on, then the remote. Do not
  reset to fix a missing commit until you know where it went.
- **A commit should not be there** — revert on a shared branch, never reset. Reset
  rewrites what others already have.
- **A file keeps reappearing** — it is in `.gitignore` but was committed before the
  rule. Committing the ignore does not untrack it.
- **Working tree dirty and you do not know why** — `git diff` before anything else.
  Never `checkout .` on a live tree.

## Never

- Never force-push a branch that others may have pulled.
- Never reset a shared branch to fix a mistake — revert it.
- Never commit a secret to make an error go away, not even in a scratch commit on a
  branch you intend to delete.
- Never paste a credential into a command, chat or report while troubleshooting
  authentication. Report key presence, required scopes, endpoint and redacted errors only.
- A committed or displayed credential is compromised: follow [../secrets.md](../secrets.md),
  revoke and rotate it. Deleting a branch or rewriting history does not revoke it, and
  shared-history rewriting needs explicit operator approval.
- Never `git clean -fdx` where the runtime data lives. It is not tracked, so it is not
  recoverable.

The repository layout, branch model and checks remain repository instructions. Host-specific
connection and runtime facts are in the selected [environment record](../environment-record.md);
verify identity before manipulating a deployed tree.
