# sncli Agent Plugin

This plugin packages the existing `sncli` command-line client for Codex and Claude Code agent environments.

It does not replace the Python package or bundle credentials. It adds agent-facing metadata and instructions so an installed agent can safely call the existing `sncli` CLI for Simplenote note search, creation, updates, tags, and sync.

## Layout

```text
plugins/sncli/
├── .codex-plugin/plugin.json
├── .claude-plugin/plugin.json
├── commands/sncli.md
└── skills/sncli/SKILL.md
```

## Requirements

- Python 3
- `sncli` installed on `PATH`, or this repository installed with `python -m pip install -e .`
- A readable config file selected by `-c`, `SNCLIRC`, or `~/.snclirc`
- Simplenote credentials in that config file, or in `SN_USERNAME` and `SN_PASSWORD` as config defaults
- A writable local cache, normally `~/.sncli/`

## Quick Checks

```bash
sncli --help
sncli -n list "example"
```

Use `sncli sync` after write operations before relying on a follow-up read.
