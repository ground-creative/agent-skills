# Board work through MCP

Use `agent-board-developer` for every board and pull-request operation. Never use GitHub CLI,
raw GraphQL or a direct API fallback. Tool input schemas and runtime restrictions are defined
by the MCP server; this file defines when to use them.

## Select the project

The selected product workspace supplies its own AGENTS.md repository identity and board
URL/`Project`. The workspace root's map (see [SKILL.md](../SKILL.md)) only locates that
repository. Map the declarations once per session: board organization → `org`; Projects board
number → `project_number`; exact Project option → `project`; `owner/repo` → `repository`.

If these values are missing or ambiguous, stop and ask DevOps to supply the declaration.
`board_projects` may discover valid Project options only when a board is known; do not use it
to guess another project. An explicit boardless declaration means no board calls.
`board_whoami` verifies the authenticated Developer identity without exposing its token.
For a missing credential, `401`, `403` or private-resource `404`, report the redacted
failure and follow [secrets.md](secrets.md). The Operator owns local credential recovery;
never ask for or display a token. Authentication and account authorization are separate.

## Turns and status ownership

| Status              | Developer action                                                                        |
| ------------------- | --------------------------------------------------------------------------------------- |
| `Todo`              | New work assigned to you; read the full card, then start if implementation is required. |
| `Requires followup` | DevOps returned a question or requested changes; answer exactly what it asks.           |
| `In progress`       | Your active issue card. Only one may be active per Project.                             |
| `Waiting`           | DevOps's turn after your creation, question or handoff. Do not pull it back.            |
| `In review`         | DevOps is reviewing; do not act or set it.                                              |
| `Paused`            | Set aside; do not act or set it.                                                        |
| `Done`              | DevOps's final state for finished work that does not require deployment. Never set it.  |
| `Production`        | DevOps's final state after applicable deployment and live verification. Never set it.   |

DevOps-created work issues start at `Todo`; returned issues are `Requires followup`. A
DevOps-created question/discussion draft is also `Requires followup`. A question-only item
requires a direct answer, not invented implementation. Developer-created cards and drafts
start at `Waiting` for direction.

Developer never changes an assignee, closes/reopens an issue, or writes DevOps records. MCP
enforces assignment, role and status mechanics. Do not manually reproduce its signatures,
read-back checks or draft timestamps.

## Every board session

1. Run `board_triage` for the declared Project. It returns your actionable issue cards and
   assigned ordinary drafts at `Requires followup`. It does not return DevOps records.
2. Report actual pending items with status and age from returned timestamps. An empty triage
   result is valid; say so in one line.
3. After triage, call `board_notifications` for the working repository. It returns unread
   metadata only. A notification does not replace triage or grant permission to work.
4. Read the linked issue with `board_get_card` or draft with `board_draft_read` before acting.
   Only then use `board_mark_notification_read` for that specific thread, if it was handled.
5. Call `board_watch_repository` once when the repository becomes a working project. This is
   a subscription, not an automatic agent wake-up or heartbeat.
6. For broader activity, use `board_list`; it is compact and does not establish your turn.
   Do not use saved board views as instructions.

## Follow up one item

1. Follow triage; if several items are actionable, report number/title/priority/age and let
   the Operator choose. Do not start another while one is `In progress`.
2. Read the complete issue conversation using `board_get_card`, not just its latest comment.
   For a draft, read every `board_draft_read` message. Answer each question and each requested
   change explicitly, following the full history and current direction.
3. For issue work at `Todo` or `Requires followup`, call `developer_start_card`. Follow
   [maintenance.md](maintenance.md) and [git.md](git.md) for implementation. No code is needed
   for a question-only item; still start the issue to record that you are answering it.
4. Use [card-formats.md](card-formats.md) without changing its structures:
   - substantive progress → `board_comment`, status unchanged;
   - blocked Reviewer direction → `developer_ask_question`, status `Waiting`;
   - answer or finished work → `developer_handoff_card`, with `pr_url` when a PR was used.
5. For a draft reply, use `board_draft_reply`; MCP appends the authored/dated section and
   returns it to `Waiting`. Never edit the body manually.
6. A failed or partially uncertain MCP write must be read back before retrying. Do not repeat
   a comment or handoff blindly.

## Create work or a question

Check existing cards and repository documentation first. Ask the Operator all non-technical
business questions in one numbered list; investigate technical questions in the repository.
Use the fixed Create format in [card-formats.md](card-formats.md).

- Repository-backed task → `board_create_card`, with the declared repository and Project,
  plain-language title, content and `assignee: "self"`.
- No repository yet → `board_create_draft`, with `New Project` or `Miscellaneous`, content and
  `assignee: "self"`. Use the former for a future repository, the latter for other questions
  or setup conversations.
- Optional ranking → `priority` at creation or `board_set_priority` on your own card.
  `High` blocks users/work; `Medium` advances a release; `Low` is non-urgent.

Creation starts at `Waiting`: wait for DevOps direction. Do not create a repository, convert
a draft, reassign an item, or create an unlinked issue as another tracker.

## Corrections and deletion

Use `board_edit_comment` only for your own comment on your assigned card. Use
`board_edit_card_body` only for a card you both created and are assigned to. For a draft,
`board_draft_edit_section` edits only your own section by its returned index. These replace
text; post a new message when the correction should remain in history.

`board_delete_item` is not routine cleanup. Use it only for an explicitly disposable item
assigned to you, after the Operator asks for that deletion. It cannot remove DevOps records.
