#!/usr/bin/env python3
"""Create a GitHub Projects board for the Developer and Devops roles, in an organisation.

    python3 create_board.py --org <org> --title <title> --project "<name>" [--project "<name>" ...]
                            --developer <login> [--dry-run]

Run it only after the operator has said yes. It creates one new board, gives it
the fields, options and views both roles need, checks the board with one card, and
prints the board's URL. It changes nothing that already exists.

What you must know before running it:
  --org        the organisation that will own the board. It must already exist.
  --project    one option per repository or client of this team. "New Project" and
               "Miscellaneous" are added for you; do not pass them.
  --developer  the account of the developer. The "Developer" view shows every card
               that is not assigned to this account.

It needs the GitHub CLI (gh), logged in to an account that may create boards in
the organisation.

It cannot give people access to the board. GitHub has no API for adding board
members. After it runs, link the board to a team in the organisation; see the
skill's board reference.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

STATUS = [
    ("Waiting", "BLUE", "Waiting for the devops to approve."),
    ("In review", "PURPLE", "The devops is reviewing it now."),
    ("Requires followup", "RED", "Not approved - the reviewer asked for changes."),
    ("Todo", "GREEN", "Approved. Waiting for the developer to start."),
    ("In progress", "YELLOW", "The developer is working on it."),
    ("Done", "GRAY", "Development finished."),
    ("Production", "GRAY", "Pushed to production"),
    ("Paused", "BLUE", "The issue/task is paused for some reason"),
]
PRIORITY = [("High", "ORANGE", "Urgent — ahead of everything else."), ("Medium", "ORANGE", "Normal work."), ("Low", "ORANGE", "Not urgent. A new project starts here.")]
PROJECT_FIXED = [("New Project", "PINK", "Where ideas and conversations for new projects live."), ("Miscellaneous", "BLUE", "Any questions or clarifications outside that are not projects")]
VIEWS = ["Developer", "Devops", "Production", "Done"]
TEST_CARD = "Board check: delete this card"


class BoardError(RuntimeError):
    """A step failed. The message says which one."""


def gh_json(args: list[str]) -> dict:
    """Run a gh command that answers in JSON, and return the answer."""
    result = subprocess.run(["gh", *args], capture_output=True, text=True)
    text = result.stdout.strip()
    try:
        start, end = text.find("{"), text.rfind("}")
        if start < 0 or end < start:
            raise ValueError("no JSON object in the output")
        return json.loads(text[start : end + 1])
    except ValueError as exc:
        message = (result.stderr or text or f"gh exited with status {result.returncode}").strip()
        raise BoardError(f"{' '.join(args[:3])} failed: {message.splitlines()[-1][:200]}") from exc


def graphql(query: str) -> dict:
    """Send one GraphQL request. Ids are written into the query text, because gh
    sends values passed with -F as text unless it recognises their format, and an
    option id is a short hash it does not recognise."""
    doc = gh_json(["api", "graphql", "-f", "query=" + query])
    if "errors" in doc:
        first = doc["errors"][0].get("message", "")
        raise BoardError(first[:240])
    return doc.get("data", {})


def check_login(org: str) -> None:
    me = graphql('query { viewer { login } }').get("viewer", {}).get("login")
    if not me:
        raise BoardError("the GitHub CLI is not logged in. Run: gh auth status")
    allowed = graphql(f'query {{ organization(login: "{org}") {{ viewerCanCreateProjects }} }}')
    info = allowed.get("organization")
    if info is None:
        raise BoardError(f'no organisation named "{org}" is visible to {me}, or {me} is not a member of it')
    if not info.get("viewerCanCreateProjects"):
        raise BoardError(f'{me} may not create boards in the organisation "{org}". An organisation admin has to allow it')
    print(f"logged in as {me}; it may create boards in {org}")


def create_board(org: str, title: str) -> dict:
    doc = gh_json(["project", "create", "--owner", org, "--title", title, "--format", "json"])
    url = doc.get("url") or ""
    match = re.search(r"/projects/(\d+)/?$", url)
    if not match:
        raise BoardError(f"the board was created, but its URL was not understood: {url!r}. Look for it in the organisation's projects")
    number = int(match.group(1))
    board = graphql(f'query {{ organization(login: "{org}") {{ projectV2(number: {number}) {{ id title url public creator {{ login }} }} }} }}').get("organization", {}).get("projectV2")
    if not board:
        raise BoardError(f"the board {url} could not be read back")
    if board.get("public"):
        raise BoardError(f"the board {url} is public. Make it private before putting work on it")
    print(f"created {url} (number {number}, private)")
    return board


def select_fields(board_id: str) -> dict[str, dict]:
    doc = graphql(f'query {{ node(id: "{board_id}") {{ ... on ProjectV2 {{ fields(first: 50) {{ nodes {{ ... on ProjectV2SingleSelectField {{ id name }} }} }} }} }} }}')
    fields = {}
    for field in doc.get("node", {}).get("fields", {}).get("nodes", []):
        if field and field.get("name"):
            fields[field["name"]] = field
    return fields


def set_options(field_id: str, options: list[tuple[str, str, str]]) -> None:
    """Replace a single-select field's options. Every option needs a colour and a description."""
    rendered = ", ".join('{name: %s, color: %s, description: %s}' % (json.dumps(n), c, json.dumps(d)) for n, c, d in options)
    graphql(f'mutation {{ updateProjectV2Field(input: {{ fieldId: "{field_id}", singleSelectOptions: [{rendered}] }}) {{ projectV2Field {{ ... on ProjectV2SingleSelectField {{ name options {{ name }} }} }} }} }}')


def add_field(board_id: str, board_number: int, org: str, name: str, options: list[tuple[str, str, str]]) -> None:
    """Add a single-select field. The CLI gives every option the same grey, so the
    colours and descriptions are set straight afterwards."""
    names = ",".join(n for n, _, _ in options)
    gh_json(["project", "field-create", str(board_number), "--owner", org, "--name", name, "--data-type", "SINGLE_SELECT", "--single-select-options", names, "--format", "json"])
    created = select_fields(board_id).get(name)
    if not created:
        raise BoardError(f'the field "{name}" was not found after it was created')
    set_options(created["id"], options)


def set_status_options(fields: dict[str, dict]) -> None:
    """A new board already has a Status field with three options. Replace them; a second Status is refused."""
    status = fields.get("Status")
    if not status:
        raise BoardError("the new board has no Status field, which is unexpected. Add it by hand in GitHub before continuing")
    set_options(status["id"], STATUS)
    print("Status: set the eight options")


def add_views(board_id: str, developer: str) -> None:
    """Views, each with its filter. GitHub accepts a filter only when a view is updated."""
    filters = {
        "Developer": f"-status:Production -status:Done -assignee:{developer}",
        "Devops": "-status:Production status:Done",
        "Production": "status:Production",
        "Done": "status:Done",
    }
    for name in VIEWS:
        view = graphql(f'mutation {{ createProjectV2View(input: {{ projectId: "{board_id}", name: "{name}", layout: TABLE_LAYOUT }}) {{ projectV2View {{ id }} }} }}').get("createProjectV2View", {}).get("projectV2View")
        if not view:
            raise BoardError(f'the view "{name}" was not created')
        graphql(f'mutation {{ updateProjectV2View(input: {{ viewId: "{view["id"]}", filter: "{filters[name]}" }}) {{ projectV2View {{ name filter }} }} }}')
    print("views: created Developer, Devops, Production and Done with their filters")


def remove_default_view(board_id: str) -> None:
    """A new board comes with an empty default view. Remove it when it is still empty."""
    doc = graphql(f'query {{ node(id: "{board_id}") {{ ... on ProjectV2 {{ views(first: 30) {{ nodes {{ id name filter }} }} }} }} }}')
    views = [v for v in doc.get("node", {}).get("views", {}).get("nodes", []) if v]
    names = {v["name"] for v in views}
    for name in VIEWS:
        if name not in names:
            raise BoardError(f'the view "{name}" is missing after creation')
    for view in views:
        if view["name"] not in VIEWS and not view.get("filter"):
            graphql(f'mutation {{ deleteProjectV2View(input: {{ viewId: "{view["id"]}" }}) {{ clientMutationId }} }}')
            print(f'removed the empty default view "{view["name"]}"')
            break


def check_board(org: str, board_number: int, board_id: str) -> None:
    """Put one card on the board, set its status, and read it back. Then remove the card."""
    card = gh_json(["project", "item-create", str(board_number), "--owner", org, "--title", TEST_CARD, "--format", "json"])
    card_id = card.get("id")
    if not card_id:
        raise BoardError("the test card could not be added to the board")
    status = select_fields(board_id)["Status"]
    doc = graphql(f'query {{ node(id: "{board_id}") {{ ... on ProjectV2 {{ fields(first: 50) {{ nodes {{ ... on ProjectV2SingleSelectField {{ name options {{ id name }} }} }} }} }} }} }}')
    options = next(f for f in doc["node"]["fields"]["nodes"] if f and f.get("name") == "Status")["options"]
    todo = next((o for o in options if o["name"] == "Todo"), None)
    if not todo:
        raise BoardError("the Status field has no Todo option")
    graphql(f'mutation {{ updateProjectV2ItemFieldValue(input: {{ projectId: "{board_id}", itemId: "{card_id}", fieldId: "{status["id"]}", value: {{ singleSelectOptionId: "{todo["id"]}" }} }}) {{ projectV2Item {{ id }} }} }}')
    item = graphql(f'query {{ node(id: "{card_id}") {{ ... on ProjectV2Item {{ content {{ ... on DraftIssue {{ title }} }} fieldValues(first: 10) {{ nodes {{ ... on ProjectV2ItemFieldSingleSelectValue {{ name field {{ ... on ProjectV2SingleSelectField {{ name }} }} }} }} }} }} }} }}').get("node", {})
    found = [v["name"] for v in item.get("fieldValues", {}).get("nodes", []) if v and v.get("name")]
    if found != ["Todo"]:
        raise BoardError(f'the test card was created but its status could not be set to Todo (read back: {found})')
    graphql(f'mutation {{ deleteProjectV2Item(input: {{ projectId: "{board_id}", itemId: "{card_id}" }}) {{ deletedItemId }} }}')
    print("board check: a card was added, set to Todo, read back and removed")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--org", required=True, help="organisation that will own the board")
    parser.add_argument("--title", required=True, help="title of the new board")
    parser.add_argument("--project", action="append", required=True, help="a Project option name, one per repository or client; repeat for each")
    parser.add_argument("--developer", required=True, help="GitHub login of the developer account")
    parser.add_argument("--dry-run", action="store_true", help="print what would be created and exit")
    args = parser.parse_args(argv)
    names = list(dict.fromkeys(args.project))
    if {n for n, _, _ in PROJECT_FIXED} & set(names):
        parser.error('do not pass "New Project" or "Miscellaneous"; they are always added')
    for name in names:
        if "," in name or '"' in name:
            parser.error(f"project name may not contain a comma or a quote: {name!r}")
    if not re.fullmatch(r"[A-Za-z0-9-]+", args.developer):
        parser.error("developer must be a GitHub login: letters, digits and hyphens")
    project_options = [(n, "GREEN", "A repository or client of this team.") for n in names] + PROJECT_FIXED
    print(f"organisation: {args.org}")
    print(f"title:       {args.title}")
    print(f"developer:   {args.developer}")
    print(f"fields:      Status (8 options), Priority (3 options), Project ({len(project_options)} options)")
    print("views:       Developer, Devops, Production, Done, with their filters")
    print("access:      none is granted here; the board must be linked to a team afterwards")
    if args.dry_run:
        print("dry run: nothing was created")
        return 0
    try:
        check_login(args.org)
        board = create_board(args.org, args.title)
        number = int(board["url"].rstrip("/").rsplit("/", 1)[-1])
        fields = select_fields(board["id"])
        set_status_options(fields)
        if "Priority" not in fields:
            add_field(board["id"], number, args.org, "Priority", PRIORITY)
            print("Priority: created with three options")
        if "Project" not in fields:
            add_field(board["id"], number, args.org, "Project", project_options)
            print(f"Project: created with {len(project_options)} options")
        add_views(board["id"], args.developer)
        remove_default_view(board["id"])
        check_board(args.org, number, board["id"])
    except BoardError as exc:
        print(f"create_board: stopped: {exc}", file=sys.stderr)
        print("The board may exist by now. Look at it in GitHub before running this again.", file=sys.stderr)
        return 1
    print(f"done: {board['url']}")
    print("Next: give the team access to the board, then record this URL in the repository's AGENTS.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
