# Agent Skills

A **collection** of portable skills for our agents, in the
[Agent Skills](https://agentskills.io) format: one folder per skill, a `SKILL.md`
with YAML frontmatter, Markdown instructions, and optional `scripts/`,
`references/` and `assets/`.

A skill is not a prompt. Prompts are per-conversation; a skill is versioned,
validated, loadable by many agents, and loaded only when a task matches its
description. Invariants live in the skill; the specific task stays in the agent's
prompt.

## Catalog

| Skill              | What it is for                                                                                                                                                                                                                                                                                                                                                                |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `agent-front-door` | project knowledge for the open specification on direct agent-to-business communication — the problem, the proposal, the protocol, the ladder, what exists, what is unresolved                                                                                                                                                                                                 |
| `moltbook-ops`     | operating our Moltbook presence — notifications on our posts, posts about a subject, a ranked feed page, and drafting a post, comment or reply; four jobs, four references                                                                                                                                                                                                    |
| `web-access`       | getting information off the open web — a page read, a site walked for its own services and terms, a question answered from sources — and finishing it                                                                                                                                                                                                                         |
| `dev-rules`        | developer guidelines for coding and for the project board when working in a team — where files belong, configuration and secrets, dependencies, the git workflow (work on dev, never main, never unlinked repository issues as a second tracker), how work is planned and tracked as board items, and per-language practice; four jobs, four references plus one per language |
| `devops-rules`     | running what the projects run on and holding the line on how they are built — deploy and rollback order, previewing before DNS, the server and proxy layers and their failure modes, checking and merging a developer's change, running the board end to end, and the standards a change must meet; one file per pattern, never one for everything                            |

The catalog is the human index; each skill's frontmatter `description` is the
machine index. What you install is one folder under `skills/` — everything else
in this repository is for the people maintaining it, see
[CONTRIBUTING.md](CONTRIBUTING.md).

## Install

### 1. Get the repository

```bash
git clone https://github.com/ground-creative/agent-skills.git
cd agent-skills
```

Without git, download
`https://github.com/ground-creative/agent-skills/archive/refs/heads/main.tar.gz`
and unpack it. Every command below is relative to that checkout, so `cd` in first.

### 2. Put the skill where a host looks

One skill folder works on every host that supports the Agent Skills format. How
it gets there differs, because some hosts read a directory and others take an
upload.

| Host              | Reads                                                                           | Install                                                      |
| ----------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| VS Code (Copilot) | `~/.agents/skills/<name>/SKILL.md`                                              | `python3 tools/install.py`                                   |
| Claude Code       | `~/.claude/skills/<name>/` (personal) or `.claude/skills/` (project, committed) | `python3 tools/install.py --target ~/.claude/skills`         |
| claude.ai         | an uploaded **zip** of the skill folder                                         | `python3 tools/package.py`, then upload `dist/<name>.zip`    |
| Claude API        | an uploaded skill, referenced by `skill_id`                                     | `python3 tools/package.py`, then `client.skills.create(...)` |
| another client    | whatever directory its own docs name, same folder shape                         | copy or symlink `skills/<name>/` there                       |

Links beat copies where the host reads a directory: this repository stays the
single source, so editing a skill here changes what the agent loads and the two
cannot drift. Claude Code follows a symlinked skill folder, so `install.py` is
safe there as well as here.

```bash
python3 tools/install.py                 # link into ~/.agents/skills
python3 tools/install.py --target ~/.claude/skills
python3 tools/install.py --check         # verify a host, change nothing
```

`--check` exits non-zero when a skill is missing or points somewhere else, which
is how you verify a host instead of assuming it.

The whole installation, if you would rather not run a script:

```bash
mkdir -p ~/.agents/skills
ln -s "$PWD/skills/web-access" ~/.agents/skills/web-access
```

### Uploading to claude.ai or the API

Those paths do not read a directory, so the folder has to be packaged:

```bash
python3 tools/package.py            # writes dist/<name>.zip for every skill
```

The upload rules are stricter than the filesystem ones, and this is where a
"portable" skill usually stops being portable:

- `SKILL.md` at the upload root, or at the top of a single enclosing folder;
- total size under 30 MB uncompressed;
- **only the six spec fields** in the frontmatter — `name`, `description`,
  `license`, `compatibility`, `metadata`, `allowed-tools`. Claude Code accepts
  extra fields such as `disable-model-invocation`; an upload rejects them with a
  hard error instead of ignoring them. `package.py` fails on any extra field, so
  a skill that packages is a skill that uploads;
- at most 20 skills per request.

Skills uploaded through the API are **workspace-scoped**: any key with access to
the workspace can use, and delete, them. Upload through a workspace-scoped key if
that matters.

## Using a skill from an agent

A host's prompt format is the host's business — Claude Code, VS Code and others
each define their own, and none of them is the Agent Skills format. So this
repository ships skills and nothing else. An agent prompt should be three things:

1. the role, in one sentence;
2. "activate `web-access`" — the description is what does the activating;
3. the rules that are true of _this_ agent and not of every agent that reads the
   web.

Anything general belongs in the skill. If you find yourself writing the budget,
a citation rule or a failure table into a prompt, it is in the wrong file: the
skill is versioned and validated, the prompt is neither.

## Driving the dev-rules skill: the phrases

A task does not need a memorised incantation — the skill's description routes
plain words, and the sentences below are the tested ones. On a board-backed project,
the agent asks what is needed in plain words, opens one board item carrying the answers,
and waits — the reviewer's reply on the board carries the actions. Board-backed issues
are cards; unlinked standalone issues are never a second tracker. Explicitly boardless
projects use commits and operator reports instead.

| You say                                                              | What the agent does                                                                                                                                                                                                                                                   | Reference                        |
| -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| `load skills` / `load skills dev-rules`                              | list what the **installed** skills can do, matched to what is being worked on, and say which applies — the installed set is `agent-front-door`, `dev-rules`, `devops-rules`, `moltbook-ops`, `web-access`                                                             | — (reads the skill descriptions) |
| `check the board`, `check activity`, `anything happen on the board?` | run triage, read the cards assigned to the agent at `Todo` / `Requires followup` / `In Progress`, report in plain words — card, status, whose turn — name the specific reply the reviewer owes, and if more than one card is the agent's turn, ask which card to take | `board.md`                       |
| `check the board for {project}`                                      | the same, scoped to one repository                                                                                                                                                                                                                                    | `board.md`                       |
| `follow up: {card}`                                                  | read the last comment first — the reply carries the actions — do the work, answer, set the status back to `Waiting`                                                                                                                                                   | `board.md`                       |
| `create a task: {what}`                                              | ask what is needed and why in plain words, open the `Change:`/`Fix:` board item at `Waiting`, assigned to the agent, then wait                                                                                                                                        | `board.md`                       |
| `the client wants {x}`                                               | the same item, but the agent never asks a technical question — deduce it from the repository                                                                                                                                                                          | `board.md`                       |
| `start a project: {name}`                                            | one plain question plus a deduced pattern, then the draft item and the wait                                                                                                                                                                                           | `new-project.md`                 |
| `change/fix {x} in {repo}`                                           | read-first and search-before-add on existing code                                                                                                                                                                                                                     | `maintenance.md`                 |
| `commit this` / `merge the PR for card #N`                           | the git flow — `dev`, never `main`; _merging is the reviewer's act, so asking for it surfaces that boundary_                                                                                                                                                          | `git.md`                         |

**The one gap: a sentence with no project in it, spoken from outside the
repository's folder.** "Check the board" survives it by reading _all_ board
items assigned to the agent, whatever repository they touch — that is always a
sane default. But a request whose meaning _is_ one project's progress cannot
be resolved from the sentence alone. The rule when a request needs a project
and the folder does not give it: **ask which project, once — then record the board
URL and `Project` value, or the explicit boardless choice, in that repository's
`AGENTS.md`**. The README and skill references never hold a second board declaration.

## License

Apache-2.0. The verbatim text is in `LICENSE`; `NOTICE` carries the attribution.
