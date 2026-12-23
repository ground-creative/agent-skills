# Secrets, deployment and AI disclosure

Use for credentials, API keys, tokens, passwords, private keys, connection strings, session
secrets and any configuration containing them. This applies to `.env`, PHP configuration,
YAML, JSON, container configuration, images and every other format.

## Never expose a value to the model

An application may send its credential to its intended service over TLS. That runtime
authentication does not authorize disclosure to an AI provider, another service or a person.
Anything placed in a prompt, supplied file content, tool argument, command output or other
model context may be sent to the AI provider.

- Actual secret values never belong in model context, chat, cards, issues, pull requests,
  commits, logs, screenshots, generated assets, shell history or command arguments.
- Never dump real configuration or run `cat .env`, `env`, `printenv`, an environment-inspection
  command or a configuration dump for diagnosis. Returned output is model context too.
- Redact authorization headers, cookies, URLs, connection strings, request bodies, traces and
  errors before reporting them. Do not copy a secret while explaining its disclosure.
- Filesystem access is not authorization. Never elevate privileges just to read or edit a
  secret file.
- Reading an actual secret requires explicit operator authorization and a task that cannot be
  completed with redacted metadata. If the available method would disclose it to the model,
  ask the operator to perform that step locally instead.
- Creating, editing or rotating a real secret requires explicit operator authorization. Use
  the approved deployment or secret-management mechanism with non-disclosing output. If none
  exists, the operator performs the secret-entry step locally.

## Storage and permissions

- No format is inherently safe: `.env` and `config.php` are both plaintext when they contain
  credentials. Apply the same disclosure and permission rules to both.
- Keep real configuration outside the document/served root, outside committed source and
  normally outside the application checkout. PHP execution is not an access-control boundary.
- Local development uses a user/runtime-readable ignored secret file or local secret store.
  Production uses deployment injection or a secrets manager; an encrypted, access-controlled
  host file is the documented fallback.
- File ownership, group and mode grant only the runtime and authorized operator the access
  they require. Parent directories must not permit unintended traversal or writes. Check
  metadata, not contents.
- Real secret files are excluded from version control, image/build context, archives and
  artifacts. Templates contain key names, purpose, blank behaviour and empty values only.
- Backups containing secrets are encrypted, access-controlled, stored separately and included
  in tested restore procedures. A backup is another disclosure surface.
- Use separate least-privilege credentials for local, preview, CI/test and production. Never
  copy production secrets into those environments or expose them in CI debug output.
- Browser-delivered configuration, JavaScript, source maps and public build variables are
  public and can contain no secrets.
- Rotation must not require rebuilding an image. A secret shared by unrelated services cannot
  be revoked or rotated independently.

## Operate without disclosure

Use the project's approved secret-aware tool or deployment mechanism. Do not invent ad-hoc
parsers for real secret files. Return only the minimum result needed:

| Operation                      | Safe evidence                                                 |
| ------------------------------ | ------------------------------------------------------------- |
| Required key configured        | key name and `present` or `missing`                           |
| File syntax and runtime access | parse result, runtime account and pass/fail                   |
| File protection                | owner, group, mode and parent-directory access; no contents   |
| Configuration migration        | old/new required key names and presence comparison            |
| Deployment/rotation            | environment, action, verification result and completion time  |
| Authentication failure         | credential name, required scopes, endpoint and redacted error |

Do not output prefixes, suffixes or fingerprints unless the operator explicitly approved that
exact non-reversible comparison and it cannot expose a usable credential. Never print or ask
the user to paste a token into chat. Authentication uses a local browser flow or a secret
entry performed by the operator; afterwards verify account and scopes without displaying a
token.

Every authorized create/edit/rotation records the credential name, environment, approved
action, verification result and affected systems in the operational work record. Record no
secret value. Production credential changes follow the deployment procedure, including
service impact, verification, revocation of the replaced credential and rollback planning.

## Disclosure response

1. Stop reproducing or forwarding the value.
2. Tell the operator which systems, contexts or artifacts were exposed without repeating it.
3. Treat it as compromised: revoke it and rotate through the approved procedure.
4. Verify the replacement and confirm the old credential is invalid.
5. Clean exposed logs, artifacts and history where possible. Deletion or history rewriting
   does not replace revocation; shared-history rewriting needs operator approval.
6. Record the exposure locations, credential name, affected environments, rotation and
   verification outcome without recording the value.
