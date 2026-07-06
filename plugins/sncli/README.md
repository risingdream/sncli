# sncli Agent Plugin Bundle

This directory is the installable agent plugin bundle for `sncli`.

It assumes the `sncli` Python CLI is installed on `PATH` and provides only the
agent-facing packaging files: manifests, a shared skill, and the Claude Code
slash command. Credentials remain in the normal `sncli` config locations.

## Bundle Layout

```text
plugins/sncli/
├── .codex-plugin/plugin.json
├── .claude-plugin/plugin.json
├── commands/sncli.md
└── skills/sncli/SKILL.md
```

## Runtime Requirements

- Python 3
- `sncli` on `PATH`, or this repository installed with
  `python -m pip install -e .`
- A readable config file selected by `-c`, `SNCLIRC`, or `~/.snclirc`
- Simplenote credentials in the selected config file, or in `SN_USERNAME` and
  `SN_PASSWORD`
- A writable local cache, normally `~/.sncli/`

## Install From Repository Root

Codex:

```bash
codex plugin marketplace add .
codex plugin add sncli@personal
```

Claude Code:

```bash
claude plugin marketplace add . --scope user
claude plugin install sncli@sncli-local --scope user
```

Open a new agent session after installation so the plugin metadata is loaded.

## Quick Checks

```bash
sncli --help
sncli -n list "example"
```

Use `sncli sync` after write operations before relying on a follow-up read.

## More Documentation

See `../../README.md` for the repository overview, `../../docs/plugins.rst` for
detailed plugin workflows, `../../SECURITY.md` for credential handling, and
`../../PRIVACY.md` for the local sync and storage boundary.
