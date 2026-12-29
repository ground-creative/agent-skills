# Authentication and connection troubleshooting

Use this only when MCP authentication or Git SSH fails. Installation, PAT creation,
host-specific registration and version checks are owned by the Developer role's installation
instructions and the agent-board MCP installer. Do not recreate that procedure here.

## MCP board access

1. Read the redacted MCP error. Do not inspect credential files or print environment values.
2. `401` means the supplied credential is missing, invalid or expired. Ask the Operator to
   provide a replacement through the documented local environment mechanism. Never ask for
   a token in chat or pass it as a command argument.
3. `403` can mean insufficient repository, Project or organization permission. A
   private-resource `404` can mean either missing or unauthorized; do not claim which.
4. Ask for one precise operator action: the intended Developer account, repository, board,
   redacted failure, and whether read or write permission is needed. Authentication alone
   does not grant organization, board or repository access.
5. After a change, restart/reload the harness if required, then use `board_whoami` and a
   read-only board call. Do not attempt an arbitrary write to prove read access.
6. Use `board_notifications`, `board_mark_notification_read` and `board_watch_repository`
   for notification work. These are MCP operations, not Git authentication or a heartbeat.

The board and PR paths never require GitHub CLI. Do not install or authenticate it as a
fallback. The MCP token and Git SSH identity are separate; success in one proves nothing
about the other.

## Git SSH

For a Git SSH failure, verify the repository remote and the SSH connection without displaying
private material:

```bash
ssh -T git@github.com
```

A successful response identifies the GitHub account. If no key is available, the Operator
must approve creating one; use the operating environment's supported key-generation procedure
and give only the public key for GitHub registration. Never expose the private key.

If SSH authentication succeeds but push is denied, report the repository and redacted
permission error. Do not switch remotes, credentials, protocols or projects to bypass it.

Follow [secrets.md](secrets.md) for every credential or connection string. If a credential is
exposed, stop reproducing it and have the Operator revoke and rotate it through the approved
local mechanism.
