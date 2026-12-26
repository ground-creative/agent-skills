# Git from the operations side

Use when branching for a release, deploying from a repository, reading history to
answer what is live, or recovering from a bad state.

This is the operations side of git — what you do to what someone else made — not the
flow for authoring a change.

## The branches

| Branch | Who writes | What it is       |
| ------ | ---------- | ---------------- |
| `dev`  | developer  | where work lands |
| `main` | you        | released         |

**`main` is always the default branch.** A new repository starts with both branches,
in the same session as its first commit: `main` holds the first commit (the code that
is live, or the scaffold when nothing is live), `dev` is branched from `main`, and
`main` is set as the default.

Look at this before you create anything: **a repository with no `main` or no `dev` is
a problem to fix** — create the missing branch at the right commit and set `main` as
default. A repository with only `dev` has no release line: the developer's pull
requests have nowhere to be merged to, and nothing says what is deployed.

**The normal direction is `dev` into `main`.** That is the direction that keeps the
track testable: work is proved on `dev`, then promoted. Follow it unless there is a
reason not to, and say the reason when you don't.

The direction is the operator's to change, not this skill's to forbid. We build the
track while driving on it; some days the fix has to go straight to `main` because
`dev` is broken, or because a release is live and the fix is one line. That is a
decision with a reason, not a rule violation.

When you go the other way, the cost has to be paid explicitly:

- Say which direction you are taking and why, before or in the same breath as doing
  it.
- Know what it means: `main` is what is deployed, so work merged into `main` without
  passing `dev` has not been through the review that `dev` represents.
- Record it on the card, so the next person sees how the branch got that commit.
- `main` and `dev` must not be left diverged. Bring them back together in the same
  session, or name the divergence and who will close it.

**`main` is the release line, so a commit onto it is a release.** That part is not
negotiable: whatever direction the work arrived from, the thing that lands on `main`
must have been reviewed and verified, because it is about to be deployed and people
will use it.

## Working while the rules are being built

The rules in this skill describe the track once it exists. Some sessions are spent
building the track — the skill, the standard, the environment record — and during those
the work jumps around: a fix straight on `main`, a branch abandoned, a rule rewritten
twice in an hour.

That is not the rules failing. It is what the operator does when they are conducting
rather than performing. The distinction that matters:

- **The operator may go in any direction.** They are building the thing, and they can
  see the whole board.
- **The developer may not.** They follow the workflow, because their work is one
  change at a time and surprises in a shared branch cost more than they save.
- **You follow the operator, and you keep the record.** Where you went in an unusual
  direction, say so; where a rule and reality disagree, report the disagreement
  rather than silently obeying the rule or silently breaking it.

When a rule gets broken by the operator on purpose, that is data about the rule:
either it is wrong, or it needs a stated exception. Update the rule, do not pretend
it was followed.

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

## When to enforce the guidelines

- **Before merging a pull request:** read the repo's merge guidelines and enforce
  them. They live in `AGENTS.md` or `docs/MERGE-GUIDELINES.md`. If none exist,
  create them — that is your job as devops.
- **Before deploying a commit:** verify the commit passed the repo's checks and
  matches the merge guidelines. A commit on `main` is a release; it must have been
  reviewed and verified.
- **When the developer commits or pushes:** they follow the repo's commit/push
  guidelines, which live in `docs/COMMIT-GUIDELINES.md` or `docs/DEVELOPMENT.md`.
  You do not enforce those at commit time — that is the developer's job. You enforce
  the merge guidelines at review time.

The guidelines are the repo's own rules. Your job is to read them and enforce them
at the right moment: merge guidelines before merging, commit guidelines before the
developer commits.

## Working alongside a developer

- The deployed tree is yours to move between commits; the repository is theirs to
  write. Do not commit on their behalf.
- If a fix is needed on a deployed tree to keep a service up, that fix is temporary,
  said out loud, and recorded on the card — then it goes through the developer like
  anything else. A hotfix nobody recorded is a difference between repository and
  production that will surface at the worst moment.
- When you read their history, read the commit messages for the why. A commit that
  says only what changed is a commit whose reason is lost.
