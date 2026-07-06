---
description: Run sncli for Simplenote notes
argument-hint: "[sncli options and command]"
allowed-tools: Bash(sncli:*)
---

# sncli

Use this command to run the already installed `sncli` CLI from Claude Code.
The public plugin command is intentionally limited to `sncli` invocations; it
must not install packages, read credential files, or run arbitrary shell setup.

Arguments provided by the user:

```text
$ARGUMENTS
```

## Procedure

1. If `$ARGUMENTS` is empty, run `sncli --help` instead of bare `sncli` so the terminal GUI does not open unexpectedly.
2. Before running non-empty `$ARGUMENTS`, reject the request if it contains shell control syntax: newline, `;`, `&`, `&&`, `||`, `|`, `<`, `>`, backticks, `$(`, or `${`.
3. Run exactly one Bash tool call that starts with `sncli` and contains only the requested `sncli` options/subcommand/arguments. Do not chain commands, redirect output to files, perform command substitution, or read credential files.
4. If `sncli` is unavailable, tell the user to install the CLI manually from the repository root with `python -m pip install -e .` or from PyPI with `python -m pip install sncli`; do not run setup commands from this slash command.
5. For note mutations, remind the user to run or confirm `sncli sync` if the command did not sync.

## Safety

- Do not print Simplenote credentials, `~/.snclirc`, `SN_USERNAME`, or `SN_PASSWORD`.
- Do not edit credential files from this command.
- Do not guess note keys. Use `sncli -n list "<query>"` before key-based operations.
- Prefer non-interactive commands in agent workflows.
