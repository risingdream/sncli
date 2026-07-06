import json
import re
from pathlib import Path

import pytest

from simplenote_cli import sncli as sncli_module

ROOT = Path(__file__).resolve().parents[1]

JSON_FILES = [
    ROOT / ".agents/plugins/marketplace.json",
    ROOT / ".claude-plugin/marketplace.json",
    ROOT / "plugins/sncli/.codex-plugin/plugin.json",
    ROOT / "plugins/sncli/.claude-plugin/plugin.json",
]

BROAD_ALLOWED_TOOL_PATTERNS = [
    "Bash(command:*)",
    "Bash(python:*)",
    "Bash(python3:*)",
    "Bash(pip:*)",
    "Bash(pip3:*)",
]

SECURITY_ARTIFACTS = [
    ROOT / "SECURITY.md",
    ROOT / "PRIVACY.md",
    ROOT / ".snclirc.example",
]

SECRET_ASSIGNMENT = re.compile(
    r"(?i)(password|passwd|token|secret|api_key)\s*=\s*([^\s#]+)"
)


def test_plugin_json_files_are_valid():
    for path in JSON_FILES:
        assert path.exists(), f"missing {path}"
        json.loads(path.read_text(encoding="utf-8"))


def test_claude_command_uses_narrow_sncli_permission_only():
    command_file = ROOT / "plugins/sncli/commands/sncli.md"
    content = command_file.read_text(encoding="utf-8")

    for pattern in BROAD_ALLOWED_TOOL_PATTERNS:
        assert pattern not in content

    assert "allowed-tools: Bash(sncli:*)" in content


def test_claude_command_rejects_shell_control_syntax():
    command_file = ROOT / "plugins/sncli/commands/sncli.md"
    content = command_file.read_text(encoding="utf-8")

    assert "shell control syntax" in content
    assert "Run exactly one Bash tool call" in content
    assert "Do not chain commands" in content
    assert "sncli $ARGUMENTS" not in content
    for token in [";", "&&", "||", "|", "<", ">", "$(`", "`${"]:
        assert token.replace("`", "") in content


def test_public_security_artifacts_exist_and_use_placeholders_only():
    for path in SECURITY_ARTIFACTS:
        assert path.exists(), f"missing {path.name}"
        content = path.read_text(encoding="utf-8")
        assert content.strip(), f"{path.name} is empty"

        for match in SECRET_ASSIGNMENT.finditer(content):
            value = match.group(2).strip().strip('"\'')
            assert value.startswith("<") and value.endswith(">"), (
                f"{path.name} appears to contain a non-placeholder secret value"
            )


def test_invalid_edit_line_exits_before_config_and_without_name_error(capsys):
    with pytest.raises(SystemExit) as excinfo:
        sncli_module.main(["-k", "dummy", "edit", "+abc"])

    assert excinfo.value.code != 0
    output = capsys.readouterr().out
    assert "invalid" in output.lower()
    assert "line" in output.lower()
