# Security Policy

## Credential boundaries

The sncli agent plugin does not store Simplenote credentials and does not add a
new authentication service. It delegates all note access to the local `sncli`
command-line client and the user's existing Simplenote configuration.

Supported credential sources are:

```ini
[sncli]
cfg_sn_username = <simplenote-email>
cfg_sn_password = <app-password-or-account-password>
```

or environment variables such as `SN_USERNAME` and `SN_PASSWORD` set by the user
outside the agent session.

## Agent safety rules

Agents using this plugin must not:

- print `~/.snclirc` or any file that may contain credentials;
- print environment variables that may contain Simplenote credentials;
- edit `~/.snclirc` unless the user explicitly asks and provides the exact safe
  replacement text;
- commit `.snclirc`, local note caches, logs, or exported private notes;
- run bare `sncli` unless the user asks for the terminal user interface.

Agents should use explicit `sncli` subcommands such as `list`, `dump`, `export`,
`create`, `edit`, `tag`, and `sync`.

## `cfg_sn_password_eval`

`cfg_sn_password_eval` can be used to retrieve a password from a local secret
manager. Treat it as trusted local code: only use commands the user wrote and
understands. Do not let an agent invent or rewrite this command.

## Logs and local cache

`sncli` may write a local cache and logs under the configured database path,
usually `~/.sncli/`. These files can reveal note metadata or contents. Do not
share them publicly or include them in issue reports without review.

## Reporting issues

When reporting a security issue, include the command, operating system, and
plugin version. Do not include real Simplenote credentials, note contents, auth
tokens, or full local cache files.
