#!/bin/bash
# Compatibility shim. Every vault launchd job now runs via grok.
# Kept so a leftover plist or muscle-memory `run-vault-skill.sh lint` still works.
exec "$(dirname "$0")/run-grok-skill.sh" "${1:?usage: run-vault-skill.sh <skill>}"
