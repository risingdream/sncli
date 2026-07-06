# Privacy

The sncli agent plugin is a local wrapper around the existing `sncli` command.
It does not run a plugin server, does not create a hosted account, and does not
store plugin-side copies of Simplenote notes or credentials.

## What leaves the machine

Simplenote note data leaves the machine only through the normal `sncli` client
when it talks to Simplenote and Simperium APIs for authentication and sync.
Those requests are governed by the user's Simplenote account and Automattic's
Simplenote service terms and privacy policy.

## What stays local

The plugin metadata, agent instructions, local `.snclirc` configuration, local
`~/.sncli/` cache, and `sncli` logs stay on the user's machine unless the user or
another tool copies, publishes, or commits them.

## Agent visibility

An agent may see note contents returned by explicit `sncli` commands such as
`dump` or `export`. Do not ask an agent to read private notes unless that is the
intended task. Do not ask an agent to display credential files or environment
variables.
