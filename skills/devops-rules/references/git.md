# Git from the operations side

The developer's flow is written from the side of making a change. This is the other
side: what you do to what they made, and the operations where git is how you put
something on a server or take it off.

## The branches

| Branch | Who writes | What it is |
| --- | --- | --- |
| `dev` | developer | where work lands |
| `main` | you | released. Only ever advanced from `dev` |

- Merge `dev` into `main` for a release. Never the other direction, and never a
  commit straight onto `main`.
- If `main` needs a fix and `dev` has moved on, the fix goes through `dev` like
  anything else — unless the operator says otherwise, in which case say what you are
  doing and why.
- A branch that the operator names is the one you use. Do not invent one.

## Deploying from git

A deployed tree that tracks a branch is a deployment, not a working copy.

```bash
git fetch origin
git log --oneline -1 origin/<branch>     # the commit you are about to ship
git status --short --branch              # clean? which branch?
git reset --hard origin/<branch>         # or: git pull --ff-only on a clean tree
```

- `--ff-only` and `--hard` are deliberate choices. Never merge on a deployed tree,
  and never resolve a conflict there — a conflict on a server means someone edited
  what was deployed, and that is the finding, not the obstacle.
- After the switch, look at what is left behind: `git status --ignored`. Remove what
  the new tree no longer uses. Keep anything ignored that it needs.
- Never commit on a deployed tree. If a file must differ per host, it is
  configuration and it is ignored, not committed.

## Reading history to answer "what is live"

- `git log --oneline -5 origin/<branch>` — what is about to be.
- `git log --oneline -1` on the deployed tree — what was actually taken.
- `git show <commit>:<path>` — the file as it is in a commit, without checking it
  out. This is how you compare a deployed file to its source without touching the
  tree.
- `git diff <old>..<new> --stat` — the shape of a change before reading it.

On a deployed tree, `git status` showing modifications is always a finding: either
the deploy did not finish, or someone edited production.

## Remote problems

- A remote that redirects is a stale URL; update it once, note it, move on.
- Authentication failures are a token or key problem, not a git problem. Do not
  retry with different flags; fix the credential.
- Never force-push a shared branch. Never force-push anything on a deployed tree.
- If a pull fails because local changes exist, the changes are the question: find out
  what they are before discarding them. `git stash` is a last resort, and a stashed
  change on a server is one nobody will remember.

## Recovering

- The previous commit is the first thing to reach for, and it is not always
  deployable: a rebuild's predecessor may need a builder or a layout that no longer
  exists. Check before you promise a revert.
- A backup of the served tree and its data is the real rollback. Git restores code;
  it does not restore data, uploaded files, or the configuration the old version read.
- `git reflog` is how a lost local commit is found. It does not help with a deployed
  tree that was reset — the remote is the record there.

## Working alongside a developer

- The deployed tree is yours to move between commits; the repository is theirs to
  write. Do not commit on their behalf.
- If a fix is needed on a deployed tree to keep a service up, that fix is temporary,
  said out loud, and recorded on the card — then it goes through the developer like
  anything else. A hotfix nobody recorded is a difference between repository and
  production that will surface at the worst moment.
- When you read their history, read the commit messages for the why. A commit that
  says only what changed is a commit whose reason is lost.
