Agent Plugins
#############

``sncli`` can be distributed as a local agent plugin for Codex and Claude Code.
The plugin does not change the Python package or Simplenote protocol behavior.
It provides metadata, marketplace entries, a shared skill, and a Claude Code
slash command that instruct agents to call the existing ``sncli`` CLI safely.
The public plugin boundary is local-only: the plugin does not store credentials,
does not run a hosted service, and scopes the Claude Code slash command to
``sncli`` invocations rather than arbitrary shell setup.

Repository Layout
*****************

::

  .agents/plugins/marketplace.json        Codex local marketplace
  .claude-plugin/marketplace.json         Claude Code local marketplace
  plugins/sncli/.codex-plugin/plugin.json Codex plugin manifest
  plugins/sncli/.claude-plugin/plugin.json Claude Code plugin manifest
  plugins/sncli/skills/sncli/SKILL.md     Shared agent workflow instructions
  plugins/sncli/commands/sncli.md         Claude Code /sncli command

Codex Installation
******************

From the repository root, add this repository as a local marketplace and install
the plugin:

.. code-block:: shell

  codex plugin marketplace add .
  codex plugin add sncli@personal

The Codex marketplace entry points to ``./plugins/sncli`` and the plugin
manifest points to ``./skills/``. After installation, start a new Codex thread
so the ``sncli`` skill is loaded.

Claude Code Installation
************************

From the repository root, add this repository as a local marketplace and install
the plugin:

.. code-block:: shell

  claude plugin marketplace add . --scope user
  claude plugin install sncli@sncli-local --scope user

Use ``--scope project`` or ``--scope local`` instead of ``--scope user`` when
you want Claude Code to declare or install the plugin only for a project or
local checkout. After installation, restart Claude Code or open a new session
so plugin skills and commands are refreshed.

Windows Installation
********************

``sncli`` is distributed as a Python command-line package. On Windows, installing
the package creates a ``sncli.exe`` console-script shim on ``PATH``; the plugin
does not require a separate native Windows binary.

From PowerShell:

.. code-block:: powershell

  py -3.12 -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  python -m pip install -e .
  sncli --help
  where.exe sncli

For a released package instead of a checkout, use:

.. code-block:: powershell

  py -m pip install sncli
  sncli --help

Codex and Claude Code marketplace installation commands are the same from the
repository root:

.. code-block:: powershell

  codex plugin marketplace add .
  codex plugin add sncli@personal
  claude plugin marketplace add . --scope user
  claude plugin install sncli@sncli-local --scope user

Configuration
*************

``sncli`` still uses its normal authentication and cache paths. The plugin does
not store or request credentials. Review ``SECURITY.md`` before letting an agent
operate private notes and ``PRIVACY.md`` for the local-storage and sync boundary.

Config file lookup order:

1. ``sncli -c <file>`` or ``sncli --config=<file>``
2. ``SNCLIRC``
3. ``$HOME/.snclirc``

The selected config file must exist. Credentials can be set in that file.
``SN_USERNAME`` and ``SN_PASSWORD`` are also used as defaults when the selected
config file omits ``cfg_sn_username`` or ``cfg_sn_password``.

Start from the placeholder-only example and keep the real file out of source
control:

.. code-block:: shell

  cp .snclirc.example ~/.snclirc

A minimal ``~/.snclirc`` looks like this:

.. code-block:: ini

  [sncli]
  cfg_sn_username = <simplenote-email>
  cfg_sn_password = <app-password-or-account-password>

On Windows, the default config and cache paths are:

- ``%USERPROFILE%\.snclirc``
- ``%USERPROFILE%\.sncli``

PowerShell environment variables can be set for the current session. Set
``SN_USERNAME`` and ``SN_PASSWORD`` only when you intentionally want credentials
in the process environment:

.. code-block:: powershell

  $env:SNCLIRC = "$env:USERPROFILE\.snclirc"

If you do not want a plaintext password in the config file, use
``cfg_sn_password_eval`` with a local secret command such as ``gpg``. Protect any
file or shell environment that contains Simplenote credentials.

Cache and Sync
**************

``sncli`` stores its local note cache under ``~/.sncli/`` by default. Agent
workflows should use explicit subcommands so they do not accidentally launch the
interactive terminal GUI:

.. code-block:: shell

  sncli -n list "query"
  sncli -k <key> dump
  printf '%s\n' "# Title" "" "Body" | sncli create -
  sncli -k <key> tag add project notes
  sncli sync

Use ``-n`` for cached reads when a server sync is unnecessary. After create,
edit, trash, untrash, pin, markdown, or tag operations, run ``sncli sync``
before relying on a follow-up read.

Non-interactive Update Workflow
*******************************

For machine edits, avoid round-tripping ``dump`` output into ``edit``. Export
the note content, modify it, and use an ``EDITOR`` replacement:

.. code-block:: shell

  sncli -n list "query"
  sncli -n -k <key> export | jq -r '.content' > /tmp/sncli-edit.md
  # update /tmp/sncli-edit.md
  EDITOR="cp /tmp/sncli-edit.md" sncli -k <key> edit
  sncli -k <key> tag add project notes
  sncli sync

Always confirm note keys from ``sncli list`` output instead of guessing them.

PowerShell can also pipe note content into ``sncli create -``:

.. code-block:: powershell

  @"
  # Title

  Body text
  "@ | sncli create -

Validation
**********

Validate the plugin manifests and basic CLI entry point:

.. code-block:: shell

  python3 ~/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py plugins/sncli
  claude plugin validate plugins/sncli
  sncli --help

The Codex validator imports ``PyYAML``. If the active Python environment does
not provide it, run the validator from a temporary virtual environment that has
``PyYAML`` installed.

Limitations
***********

- The plugin is an agent packaging layer; it does not include an MCP server.
- Simplenote network sync still requires valid credentials and network access.
- Bare ``sncli`` starts the terminal GUI. Agent workflows should use explicit
  subcommands unless the user asks for the GUI.
- Windows support relies on Python's generated ``sncli.exe`` console script.
  A standalone PyInstaller-style executable is a separate release artifact and
  is not required for Codex or Claude Code plugin installation.
