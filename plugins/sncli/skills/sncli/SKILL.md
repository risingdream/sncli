---
name: sncli
description: Use when the user mentions Simplenote, sncli, personal notes, notes, memos, saving a note, updating a note, searching notes, tags, local note cache, or note sync.
version: 0.1.0
---

# sncli

Use the `sncli` command-line client to work with Simplenote notes. Prefer existing CLI behavior and do not reimplement Simplenote access.

## Availability

1. Check whether `sncli` is available with `command -v sncli`.
2. If it is unavailable inside this repository, install the package in the active Python environment with `python -m pip install -e .`.
3. If credentials are missing, explain the supported configuration paths without printing or storing secrets in logs.

## Authentication and Cache

- `sncli` first selects a config file in this order:
  1. `sncli -c <file>` or `sncli --config=<file>`
  2. `SNCLIRC`
  3. `$HOME/.snclirc`
- The selected config file must exist.
- Credentials can be set in the selected config file. `SN_USERNAME` and `SN_PASSWORD` are used as defaults when the config file omits the matching values.
- The usual local cache is under `$HOME/.sncli/`.
- On Windows, the default config and cache paths are `%USERPROFILE%\.snclirc` and `%USERPROFILE%\.sncli`.
- A minimal config file is:

```ini
[sncli]
cfg_sn_username = user@example.com
cfg_sn_password = app-password-or-account-password
```

- `cfg_sn_password_eval` can be used instead of a plaintext password when the local environment has a secret command such as `gpg`.

## Safe Agent Usage

- Always call a subcommand such as `list`, `dump`, `export`, `create`, `edit`, `tag`, or `sync` in non-interactive automation.
- Do not run bare `sncli` unless the user explicitly asks for the terminal GUI.
- Use `sncli -n` for offline cache reads when a fresh server sync is unnecessary.
- Use `sncli sync` after mutations before depending on follow-up reads.
- Never guess note keys. Get keys from `sncli -n list "<query>"` or `sncli list "<query>"`.
- Do not expose config contents or environment variables containing credentials.

## Common Workflows

Search cached notes:

```bash
sncli -n list "query"
```

On Windows, use PowerShell syntax for environment variables and paths:

```powershell
$env:SNCLIRC = "$env:USERPROFILE\.snclirc"
$env:SN_USERNAME = "user@example.com"
$env:SN_PASSWORD = "app-password-or-account-password"
where.exe sncli
sncli --help
```

View one note after confirming its key from `list`:

```bash
sncli -k <key> dump
```

Create a note non-interactively:

```bash
printf '%s\n' "# Title" "" "Body text" | sncli create -
sncli sync
sncli -n list "Title"
sncli -k <key-from-list> tag add tag1 tag2
sncli sync
```

PowerShell equivalent for note creation:

```powershell
@"
# Title

Body text
"@ | sncli create -
sncli sync
```

Update an existing note non-interactively:

```bash
sncli -n list "query"
sncli -n -k <key> export | jq -r '.content' > /tmp/sncli-edit.md
# modify /tmp/sncli-edit.md with the intended content
EDITOR="cp /tmp/sncli-edit.md" sncli -k <key> edit
sncli -k <key> tag add tag1 tag2
sncli sync
```

Prefer `export | jq -r '.content'` for machine edits. `dump` includes display metadata in some flows and should not be round-tripped into `edit`.

## Tagging

- When creating or updating notes, manage tags in the same workflow.
- If the user provides tags, apply those tags exactly.
- If no tags are provided, infer one to three short tags from the title and body.
- Add tags only after confirming the note key with `sncli -n list`.

## Reporting

Summarize the command run, whether sync completed, and any notes that still need user credentials or network access. Do not include secret values.
