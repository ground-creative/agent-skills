# Secrets and AI disclosure

Use for credentials, API keys, tokens, passwords, private keys, connection strings, session
secrets and any configuration that contains them. The rules apply in every language and to
`.env`, PHP configuration, YAML, JSON, images and any other storage format.

## The boundary

An application may send its credential to the intended service over TLS. That is runtime
authentication, not permission to disclose the credential to an AI provider, another service
or a person. Anything placed in a prompt, file excerpt, tool argument, command output or
other supplied context may be sent to the AI provider.

- Treat actual secret values as **not for model context**. The model needs a key's name,
  purpose and storage location, not its value.
- Never include a secret in chat, code, commits, cards, issues, pull requests, logs,
  screenshots, fixtures, generated assets, shell history or command arguments.
- Never dump a real configuration or run `cat .env`, `env` or `printenv` for diagnosis.
  Command output is model context too.
- Reading a real secret requires explicit user authorization and a task that cannot be done
  with redacted metadata. If the only available method would reveal it to the model, ask the
  user to perform that step locally instead.
- Creating, changing or rotating a secret requires explicit user authorization. Use a local
  secret-aware mechanism whose output contains no value; otherwise ask the user to do it.
- Filesystem access is not authorization. Do not elevate privileges to inspect or edit a
  secret file.
- Redact errors, stack traces, HTTP headers, URLs, request bodies and process output before
  reporting them. Never copy a disclosed value while explaining the disclosure.

## What to check instead

Use the project's secret-aware settings loader or a purpose-built redacted check. Report
only the minimum result needed:

| Question                               | Safe result                                                                                             |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Is the required credential configured? | `API_KEY: present` or `missing`                                                                         |
| Is the settings file valid?            | parse result, without values                                                                            |
| Can the process read it?               | runtime account and pass/fail                                                                           |
| Is the file protected?                 | owner, group, mode; no contents                                                                         |
| Is it the intended environment?        | environment name, endpoint host and credential fingerprint only when the approved procedure requires it |

A fingerprint, prefix, suffix or partial value is still sensitive output; omit it unless the
user explicitly approved that exact comparison and it cannot expose a usable credential.
Do not invent ad-hoc parsers for real secret files.

## Implementation

- Read environment settings through one settings module. A missing required key fails
  closed and names the key, never its value or a silent default.
- Keep secrets outside source code and the served/document root. A PHP or other executable
  config file containing a secret has exactly the same disclosure restrictions as `.env`.
- Commit only non-secret configuration. Real secret files are ignored and excluded from
  archives, generated assets and build context; `.env.example` documents every key, its
  purpose, blank behaviour and an empty value.
- Browser-delivered JavaScript, HTML, source maps, public environment variables and build
  output are public. No secret may reach them, including through `NEXT_PUBLIC_*` or similar
  variables.
- Use separate least-privilege credentials for local, preview, CI/test and production.
  Never copy production credentials into those environments.
- Tests use synthetic credentials and isolated configuration. Do not connect tests to real
  production services merely to prove authentication.
- Logs and test reports redact credentials by default, including authorization headers,
  cookies, query parameters and connection strings.
- Keep a non-disclosing configuration check with the project's checks. It proves required
  keys are present and parse correctly without displaying their values.

## If disclosure happens

1. Stop reproducing or forwarding the value.
2. Tell the user which locations were exposed without including the secret.
3. Treat it as compromised: revoke it and rotate through the approved procedure.
4. Verify the replacement works and the old credential is invalid.
5. Clean exposed logs, artifacts or Git history where possible. Deletion or history rewriting
   does not replace revocation, and shared-history rewriting needs Reviewer/operator approval.

Record only the credential's name, affected environments, exposure locations and verification
outcome in the work record.
