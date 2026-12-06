#!/bin/bash
# Daily commit-and-sync of the vault to GitHub (added 2026-12-06).
#
# Once a day launchd runs this. It commits everything that changed in the vault, takes in
# anything newer on GitHub, and pushes `main`. It never force-pushes and never rewrites history.
#
# Three things it will not do, because the repository is public and the job runs unattended:
#   - push a file whose new lines look like a key or password (or contain one of this Mac's own
#     keys). The file is held back, the rest is pushed, and the status line names the file.
#   - push a file GitHub would refuse (over 95 MB).
#   - commit tools/divergence-desk, which is a git repository of its own; git could only record
#     it as a pointer to a repository GitHub does not have.
#
# The result of each run is one line in logs/vault-git-sync.status, shown on the desk pane's
# health section as "GitHub backup". Full history: logs/vault-git-sync.log.
#
#   bash .claude/schedule/vault-git-sync.sh            commit, merge, push
#   bash .claude/schedule/vault-git-sync.sh --dry-run  show what it would do; change nothing
set -uo pipefail

VAULT="/Users/alexcohen/InvestmentVault"
BRANCH="main"
SKIP="tools/divergence-desk"
LOCK_WAIT_MIN=60

export HOME="${HOME:-/Users/alexcohen}"
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
# the keychain helper finds the stored GitHub sign-in by user name
export USER="${USER:-$(id -un)}"
export LOGNAME="${LOGNAME:-$USER}"
# an unattended job must fail, not sit waiting for a password
export GIT_TERMINAL_PROMPT=0

DRY=0
[ "${1:-}" = "--dry-run" ] && DRY=1

LOGDIR="$VAULT/.claude/schedule/logs"
mkdir -p "$LOGDIR"
LOG="$LOGDIR/vault-git-sync.log"
STATUS="$LOGDIR/vault-git-sync.status"
ts() { date '+%Y-%m-%d %H:%M'; }

TMP_INDEX=""
cleanup() { [ -n "$TMP_INDEX" ] && rm -f "$TMP_INDEX" "$TMP_INDEX.lock"; }
trap cleanup EXIT

finish() {   # finish <ok|FAILED> <text>
  local line
  line="$(ts) $1: $2"
  if [ "$DRY" = 1 ]; then
    echo "dry run, nothing changed. Would report: $line"
  else
    echo "$line" >"$STATUS"
    echo "$line" >>"$LOG"
    echo "$line"
  fi
  [ "$1" = "ok" ] && exit 0
  exit 1
}

cd "$VAULT" || finish FAILED "the vault folder is missing"

on="$(git rev-parse --abbrev-ref HEAD 2>/dev/null)"
[ "$on" = "$BRANCH" ] || finish FAILED "the vault is on branch '$on', not $BRANCH; nothing was committed"
gitdir="$(git rev-parse --git-dir)"
if [ -e "$gitdir/MERGE_HEAD" ] || [ -d "$gitdir/rebase-merge" ] || [ -d "$gitdir/rebase-apply" ]; then
  finish FAILED "a merge or rebase is unfinished in the vault; finish it in GitHub Desktop, then this runs again tomorrow"
fi

# A vault skill that is half-way through a write should finish first, so a half-written note is
# not what goes to GitHub. A lock that never clears does not stop the backup for ever.
busy=""
if [ "$DRY" = 0 ]; then
  waited=0
  while :; do
    locks="$(find . -maxdepth 1 -name '.vault-lock*' ! -name '.vault-lock.readonly' 2>/dev/null | head -1)"
    [ -z "$locks" ] && break
    if [ "$waited" -ge "$LOCK_WAIT_MIN" ]; then busy=" (a vault skill still held its lock after ${LOCK_WAIT_MIN} min)"; break; fi
    sleep 60
    waited=$((waited + 1))
  done
fi

# A dry run stages into a copy of the index, so the real one is untouched.
if [ "$DRY" = 1 ]; then
  TMP_INDEX="$(mktemp -t vault-git-sync)"
  cp "$gitdir/index" "$TMP_INDEX"
  export GIT_INDEX_FILE="$TMP_INDEX"
fi

staged=0
for try in 1 2 3 4 5; do
  if git add -A -- . ":(exclude)$SKIP" 2>>"$LOG"; then staged=1; break; fi
  sleep 20      # another git program (GitHub Desktop, Obsidian Git) had the index
done
[ "$staged" = 1 ] || finish FAILED "could not stage the changes (another git program had the vault open); see the log"

# Hold back what must not go to a public repository. Prints one "path<TAB>reason" line each.
held_list="$(/usr/bin/python3 "$VAULT/.claude/schedule/vault-git-scan.py" 2>>"$LOG")"

held_n=0
held_text=""
if [ -n "$held_list" ]; then
  while IFS=$'\t' read -r path why; do
    [ -z "$path" ] && continue
    git reset -q -- "$path" 2>>"$LOG"
    held_n=$((held_n + 1))
    held_text="$held_text $path ($why);"
  done <<<"$held_list"
fi
held_note=""
[ "$held_n" -gt 0 ] && held_note=", $held_n file(s) HELD BACK and not pushed:${held_text%;}"

# Commit.
n_all="$(git diff --cached --name-only | wc -l | tr -d ' ')"
n_new="$(git diff --cached --name-only --diff-filter=A | wc -l | tr -d ' ')"
n_del="$(git diff --cached --name-only --diff-filter=D | wc -l | tr -d ' ')"
what="nothing new to commit"
if [ "$n_all" -gt 0 ]; then
  what="$n_all file(s) committed ($n_new new, $n_del deleted)"
  if [ "$DRY" = 1 ]; then
    echo "would commit $n_all file(s):"
    git diff --cached --name-status | sed 's/^/  /'
  else
    git commit -q -m "Vault sync $(ts)" -m "$n_all file(s): $n_new new, $n_del deleted. Daily backup by .claude/schedule/vault-git-sync.sh." 2>>"$LOG" \
      || finish FAILED "the commit failed; see the log"
  fi
fi
[ -n "$held_text" ] && [ "$DRY" = 1 ] && echo "would hold back:${held_text%;}"

# Take in anything newer on GitHub.
git fetch -q origin "$BRANCH" 2>>"$LOG" || finish FAILED "$what, but GitHub could not be reached; it stays on this Mac until the next run$held_note"
behind="$(git rev-list --count "HEAD..origin/$BRANCH" 2>/dev/null || echo 0)"
merged=""
if [ "$behind" -gt 0 ]; then
  if [ "$DRY" = 1 ]; then
    echo "would merge $behind newer commit(s) from GitHub"
  elif git merge -q --no-edit "origin/$BRANCH" >>"$LOG" 2>&1; then
    merged=", merged $behind newer commit(s) from GitHub"
  else
    clash="$(git diff --name-only --diff-filter=U | head -5 | tr '\n' ' ')"
    [ -e "$gitdir/MERGE_HEAD" ] && git merge --abort 2>>"$LOG"
    finish FAILED "$what, but GitHub has $behind newer commit(s) that clash with this Mac's copy${clash:+ in: $clash}; nothing was pushed, sort it out in GitHub Desktop$held_note"
  fi
fi

# Push.
ahead="$(git rev-list --count "origin/$BRANCH..HEAD" 2>/dev/null || echo 0)"
if [ "$DRY" = 1 ]; then
  if out="$(git push --dry-run origin "$BRANCH" 2>&1)"; then
    echo "GitHub sign-in works for $BRANCH ($ahead commit(s) already waiting to be pushed)"
  else
    finish FAILED "the push would fail: $(echo "$out" | head -2 | tr '\n' ' ')"
  fi
  finish ok "$what$merged$held_note$busy"
fi
pushed=""
if [ "$ahead" -gt 0 ]; then
  if out="$(git push -q origin "$BRANCH" 2>&1)"; then
    pushed=", pushed to GitHub as $(git rev-parse --short HEAD)"
  else
    echo "$out" >>"$LOG"
    case "$out" in
      *"could not read Username"*|*"Authentication failed"*|*"403"*) why="the stored GitHub sign-in was refused (the token may have expired)" ;;
      *) why="$(echo "$out" | head -1)" ;;
    esac
    finish FAILED "$what, but the push failed: $why; it stays on this Mac until the next run$held_note"
  fi
fi
finish ok "$what$merged$pushed$held_note$busy"
