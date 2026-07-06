---
description: Run sncli for Simplenote notes
argument-hint: "[sncli options and command]"
allowed-tools: Bash(command:*), Bash(sncli:*), Bash(python:*), Bash(python3:*), Bash(pip:*), Bash(pip3:*)
---

# sncli

Use this command to run the installed `sncli` CLI from Claude Code.

Arguments provided by the user:

```text
$ARGUMENTS
```

## Procedure

1. Run `command -v sncli`.
2. If `sncli` is not available and the current directory is this repository, tell the user to run `python -m pip install -e .` or run it only if the user explicitly asked for setup.
3. If `$ARGUMENTS` is empty, run `sncli --help` instead of bare `sncli` so the terminal GUI does not open unexpectedly.
4. Otherwise run `sncli $ARGUMENTS`.
5. For note mutations, remind the user to run or confirm `sncli sync` if the command did not sync.

## Safety

- Do not print Simplenote credentials.
- Do not guess note keys. Use `sncli -n list "<query>"` before key-based operations.
- Prefer non-interactive commands in agent workflows.
