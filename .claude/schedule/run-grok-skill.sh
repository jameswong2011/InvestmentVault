#!/bin/bash
# Unattended grok skill runner for every vault launchd job.
#
#   Usage: run-grok-skill.sh <skill>
#   e.g.:  run-grok-skill.sh catalyst
#          run-grok-skill.sh event-sweep
#          run-grok-skill.sh watchlist-sync
#          run-grok-skill.sh lint
#
# All weekly jobs run via `grok -p --always-approve` (one runner, one permission
# model). Quartr-backed skills need Grok's MCP server; lint does not, but stays
# on the same path so a Mac without `claude` still health-checks.
set -uo pipefail

SKILL="${1:?usage: run-grok-skill.sh <skill>}"
VAULT="/Users/alexcohen/InvestmentVault"
export HOME="${HOME:-/Users/alexcohen}"
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$HOME/.local/bin:$HOME/.grok/bin"

GROK="${GROK:-$HOME/.grok/bin/grok}"
LOGDIR="$VAULT/.claude/schedule/logs"
mkdir -p "$LOGDIR"
LOG="$LOGDIR/$SKILL.log"
start_ts="$(date '+%Y-%m-%d %H:%M:%S %Z')"

cd "$VAULT" || { echo "[$start_ts] FATAL: cannot cd to $VAULT" >>"$LOG"; exit 1; }

if [ ! -x "$GROK" ]; then
  echo "[$start_ts] FATAL: grok not executable at $GROK (PATH=$PATH)" >>"$LOG"; exit 127
fi

{
  echo ""
  echo "========================================================================"
  echo "=== [$start_ts] START /$SKILL  (grok --always-approve) ==="
  echo "========================================================================"
} >>"$LOG"

if [ "$SKILL" = "lint" ]; then
  # /lint is a read-only report — capture JSON and publish Daily Intel so the
  # headless run is visible in Obsidian. Publisher falls back to the log if
  # the envelope cannot be parsed.
  JSON="$LOGDIR/lint.last.json"
  "$GROK" -p "/lint" --always-approve --cwd "$VAULT" --output-format json --no-plan >"$JSON" 2>>"$LOG"
  RC=$?
  today="$(date +%F)"
  python3 "$VAULT/.claude/schedule/publish-lint-note.py" \
      "$JSON" "$VAULT/Daily Intel/$today - Vault Health - lint.md" "$today" >>"$LOG" 2>&1
else
  "$GROK" -p "/$SKILL" --always-approve --cwd "$VAULT" --output-format plain --no-plan >>"$LOG" 2>&1
  RC=$?
fi

echo "=== [$(date '+%Y-%m-%d %H:%M:%S %Z')] END /$SKILL  rc=$RC ===" >>"$LOG"
exit $RC
