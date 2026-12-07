---
type: shared-contract
purpose: Canonical pre-flight checks every skill runs before modifying vault state. Covers vault locking (concurrency), rename-marker awareness, and name normalization.
last_reviewed: 2026-12-06
---

<!--
This file is a load-bearing contract. Every skill that writes to the vault must call the appropriate pre-flight checks defined here BEFORE any destructive operation. `$lint` check #43 enforces coverage.

Consumers: every skill except pure-read skills (`$lint` read path, `$rollback` list mode).
-->

# Pre-flight Safety Contract

> **Why this exists**: Without shared pre-flight logic, every skill would duplicate concurrency checks, marker-awareness checks, and input sanitization. Each duplicate is a drift point. Centralizing the contract here — with every skill calling by reference — eliminates silent divergence across skills.

## Procedures defined in this contract

1. **Vault lock acquisition / release** — prevents concurrent skill invocations from racing on shared files (`_hot.md`, `.last_sync`, thesis Logs, `_graph.md`, `.graph_invalidations`). Implemented by `vault_lock.py`.
2. **Rename-marker pre-flight check** — blocks ticker-scoped skills from running on a thesis mid-rename repair.
3. **Name sanitization** — whitelist/NFC validator for any user-supplied name that becomes a filename (currently only `$rename`, but reusable).
4. **Section existence probe** — verify a `## Heading` exists in a target file before editing.

---

## Procedure 1 — Vault lock

**Implementation of record: `.agents/skills/_shared/vault_lock.py`.** Skills call the helper; they do not hand-write lock files or transcribe bash lock blocks. The helper is stateless across shell tool calls (shell state and `trap` handlers do not persist between them), so lock identity is the **token** it prints, which the skill carries in conversation context for the rest of the run.

### 1.1 Lock files

Vault root, git-ignored (`.vault-lock*`), markdown with YAML frontmatter (`token`, `skill`, `scope`, `started_at`, `timeout_at`, `session_id`, and `multi_scope` on multi-ticker runs):

| File | Scope | Conflicts with |
|---|---|---|
| `.vault-lock` | `vault-wide` | every other lock |
| `.vault-lock.TICKER` | `ticker:TICKER` | `.vault-lock` and itself (distinct tickers run concurrently) |
| `.vault-lock.readonly.<token>` | `read-only` | `.vault-lock` only; one file per reader, and any live reader blocks a vault-wide acquire |

### 1.2 Scope taxonomy

Timeout budgets live in each skill's Step 0 (single source); this table fixes scope only.

| Scope | Skills |
|---|---|
| `vault-wide` | `$sync` (default and `all`), `$graph`, `$prune`, `$lint` (full), `$clean`, `$catalyst`, `$ingest` (any mode), `$scenario`, `$surface` (unscoped or sector), `$rollback` (restore), `$numbers --all`, `$event-sweep`, `$watchlist-sync`, `$monitor`, `$sweep`, `$retro`, `$archive-callouts` (vault or sector scope) |
| `ticker:TICKER` | `$sync TICKER`, `$status`, `$deepen`, `$stress-test`, `$brief`, `$thesis`, `$rename`, `$surface TICKER`, `$transcript`, `$numbers TICKER`, `$filing`, `$archive-callouts TICKER` |
| N × `ticker:TICKER` | `$compare A vs B [vs C]`, `$brief` batch mode — one lock per ticker, all-or-nothing |
| `read-only` | `$lint TICKER`, `$rollback` (list), `$transcript --list` |
| none | `$exposure`, `$assumptions`, `$conviction-audit`, `$portfolio-snapshot` (report-only or isolated output; no shared file is written) |

### 1.3 Acquisition (Step 0.1 — one Bash call)

```bash
python3 .agents/skills/_shared/vault_lock.py acquire --scope vault-wide --skill "$sync all" --minutes 10
python3 .agents/skills/_shared/vault_lock.py acquire --scope ticker --tickers NVDA --skill $deepen --minutes 10
python3 .agents/skills/_shared/vault_lock.py acquire --scope ticker --tickers NVDA AAPL BRK-B --skill $compare --minutes 10
python3 .agents/skills/_shared/vault_lock.py acquire --scope read-only --skill "$lint NVDA" --minutes 2
```

- **1.3a vault-wide** — fails on any existing lock file.
- **1.3b ticker** — fails on `.vault-lock` or the same ticker's lock.
- **1.3c multi-ticker** — one lock file per ticker (hyphenated tickers such as `BRK-B` are safe), acquired all-or-nothing: on any collision the helper removes the locks it already took, so a run never holds a proper subset.

First stdout line and exit code:

| Line | Exit | Action |
|---|---|---|
| `ACQUIRED\|<lockfile>\|<token>` or `ACQUIRED_MULTI\|<token>\|<lockfiles>` | 0 | capture the token; proceed |
| `LOCK_HELD\|…` / `LOCK_RACE\|…` | 1 | hard block (§1.4) |
| `STALE_LOCK\|…` | 2 | hard block pending user decision (§1.6) |
| `USAGE\|…` | 64 | fix the call |

### 1.4 Collision (hard block)

On exit 1 or 2 the helper prints the holder's skill, token, scope, start and timeout after the machine line. Relay that message verbatim and stop: no writes, no retry loop, no removing the lock on the user's behalf.

### 1.5 Ownership verification

Before the first mutation, and again at the start of every later shell block that mutates vault state:

```bash
python3 .agents/skills/_shared/vault_lock.py verify --token <TOKEN>
```

`LOCK_OK` (exit 0) → continue. `LOCK_LOST` (3) or `LOCK_STOLEN` (4) → abort immediately; any in-progress transaction manifest stays `status: in-progress` for `$rollback`; report what landed before the loss. Read / Edit / Write calls between shell blocks need no verification (they cannot release or replace a lock). Multi-ticker runs are verified across every peer lock in one call.

### 1.6 Stale locks — no auto-steal

A lock is stale once `timeout_at` has passed. The helper never removes another run's lock: long web research, large PDF ingests or a slow model response can legitimately outlive the budget, and stealing would race a live writer. Recovery is the user's decision: wait and re-run, or confirm the prior run is abandoned and `rm` the named lock file. `$lint #43` lists stale and malformed locks; `vault_lock.py status` prints every lock with `LIVE` / `STALE`.

### 1.7 Release (final shell block, unconditional)

```bash
python3 .agents/skills/_shared/vault_lock.py release --token <TOKEN>
```

Removes only lock files carrying this run's token (a lock that was force-removed and re-taken by another run is left alone) and always exits 0. Run it on every exit path the skill controls: success, non-fatal error, and each abort branch reached after Step 0.1. A lock left behind by a crash shows up as stale on the next collision or `$lint` run.

### 1.8 `$lint` enforcement

`$lint #43` globs `.vault-lock*` and reports malformed locks (missing a required field) and stale locks as Important. Live locks pass.

---

## Procedure 2 — Rename-marker pre-flight

### 2.1 When this check runs

At Step 0 of every **ticker-scoped** skill. Applies to: `$status`, `$sync TICKER`, `$stress-test`, `$compare` (per-ticker iteration), `$deepen`, `$brief`, `$surface TICKER`, `$thesis` (defined at Step 0.2, executed as part of the Step 1.0 parallel probe batch — hard-block priority beats active-thesis and archive-collision results), `$transcript`, `$numbers TICKER`, `$filing`.

**Exceptions** (skill proceeds regardless of marker):
- `$lint` — read-only; marker already surfaced via `$lint #37`
- `$rollback` — may be the recovery path (user restores pre-rename snapshot, then manually `rm` marker)
- `$graph` (any mode) — read-only for theses; refreshes graph regardless of pending wikilink repairs
- `$rename` — this skill OWNS the marker; its own logic handles the presence

### 2.2 Procedure

For a ticker-scoped skill operating on TICKER:

```
marker_path = ".rename_incomplete.TICKER"
if exists(marker_path):
    read marker's YAML frontmatter: new_name, old_name, batch, date
    read marker body: list of "Failed files"
    abort with collision message (see 2.3)
```

For `$compare` (multi-ticker), the check runs for each ticker in `SKILL_ARGS`; the skill aborts on the FIRST marker found.

### 2.3 Collision message

```
❌ Rename repair incomplete for TICKER.
   Marker:      .rename_incomplete.TICKER
   In-flight:   TICKER - [old_name] → TICKER - [new_name]
   Batch:       [batch]
   Dated:       [date]
   Failed files ([N]):
     - [path 1]
     - [path 2]
     ...

This skill modifies content that references TICKER's thesis wikilink, but the
prior rename left [N] inbound wikilink(s) unrepaired. Proceeding would propagate
edits keyed to the new name into files that still reference the old name —
silently splitting propagation across two naming conventions.

Complete the rename first:
   $rename TICKER "[new_name]"    # retries only the failed Edit(s)

Or accept broken wikilinks and proceed:
   rm .rename_incomplete.TICKER    # then re-run this skill
                                   # $lint #3 will flag broken wikilinks
```

Wait for user to resolve externally; do NOT proceed silently.

### 2.4 Why hard-block (not warn)

A soft warning would leave the user to judge — but the blast radius of "proceed with a half-renamed thesis" is wide: every Log append, every sector note edit, every `_hot.md` mention written keyed to the new name bypasses the files still carrying the old name. Mass silent wikilink drift accumulates within a single session. Hard block forces explicit resolution.

---

## Procedure 3 — Name sanitization

### 3.1 When this applies

Any skill accepting a user-supplied string that becomes part of a filename (currently `$rename` new_name; future: a potential `/reticker` skill). Does NOT apply to body content or frontmatter values.

### 3.2 Rules

Apply in order:

1. **NFC normalize**: unicode-normalize to NFC (handles composed/decomposed diacritic mismatches that break filename matching on case-preserving-but-insensitive filesystems like macOS default APFS).
2. **Trim**: strip leading/trailing whitespace. If result is empty → reject.
3. **Length cap**: 100 bytes post-normalization → reject if exceeded.
4. **Character whitelist**: allowed set `[a-zA-Z0-9 \-_.,'&()]`. Any other character (including `/`, `\`, `:`, `*`, `?`, `"`, `<`, `>`, `|`, control chars, most unicode punctuation) → reject.
5. **Leading dot**: reject (hidden-file convention).
6. **Reserved filesystem names** (Windows/cross-platform portability): reject if the first whitespace-separated token case-insensitively equals `CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`.

### 3.3 Rejection message

```
❌ Invalid name: "[input]"
   Reason:   [specific rule that failed — e.g., "Disallowed character: /"]
   Allowed:  alphanumerics, spaces, and -_.,'&()
   Max:      100 characters, no leading dot, not a reserved filesystem name

Suggestion: [propose a cleaned variant where possible, e.g., replace / with ' ' or remove]
```

### 3.4 Implementation hint

```bash
validate_name() {
  local name="$1"
  # NFC normalize — printf is locale-aware on most systems; a no-op for ASCII input
  # For unicode normalization in full, the skill's LLM layer does the check pre-call
  
  # Trim
  name="$(echo -n "$name" | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')"
  
  # Empty check
  [ -z "$name" ] && { echo "REJECT|empty"; return 1; }
  
  # Length cap
  [ ${#name} -gt 100 ] && { echo "REJECT|too-long: ${#name} > 100"; return 1; }
  
  # Character whitelist
  if echo -n "$name" | grep -qE "[^a-zA-Z0-9 .,'&()_-]"; then
    bad=$(echo -n "$name" | grep -oE "[^a-zA-Z0-9 .,'&()_-]" | sort -u | tr -d '\n')
    echo "REJECT|bad-chars: $bad"
    return 1
  fi
  
  # Leading dot
  [[ "$name" == .* ]] && { echo "REJECT|leading-dot"; return 1; }
  
  # Reserved names
  first=$(echo "$name" | awk '{print toupper($1)}')
  case "$first" in
    CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])
      echo "REJECT|reserved-name: $first"
      return 1
      ;;
  esac
  
  echo "OK|$name"
  return 0
}
```

The LLM running a skill can also perform these checks in its reasoning layer — the Bash snippet above is an optional concrete implementation.

---

## Procedure 4 — Section existence probe

### 4.1 When this applies

Any skill that edits a specific `## Heading` section of a target file (currently `$deepen`, `$compare` sector-section edits, `$stress-test` Log append, `$sync` cross-section edits, `$archive-callouts` `## Log` append).

**Skill-specific exemptions** (section creation rather than edit):
- `$archive-callouts` is exempt from Procedure 4 for the `## Legacy Callouts` section specifically. The skill OWNS that section and creates it on demand (first sweep on a thesis without the section). Procedure 4 DOES still apply to `$archive-callouts` for the `## Log` section — sweep needs a Log to append the `Callout sweep:` audit entry. When `## Log` is absent on a target (e.g., free-form macro note), `$archive-callouts` uses graceful-skip handling per §4.3 and continues to other targets.

### 4.2 Procedure

```
function check_section_exists(file_path, section_heading):
  # section_heading is the exact heading text including "## " prefix
  Read the file's content.
  Scan for a line matching: ^## [exact section text]$
  Return true iff found.
```

### 4.3 On missing section

The calling skill decides its own handling, but the contract is:

- **Hard abort** (default — used by `$deepen`): report `❌ Section "## [heading]" not found in [path]. Aborted.` plus list of sections that DO exist. Do NOT silently create the section.
- **Graceful skip** (used by `$sync` when an expected section is missing — e.g., macro notes without `## Log`): log `ℹ️ [path] missing "## [heading]" — skipping idempotency check for this file.`

Never silently insert a `## Heading` — structural changes to thesis/sector templates must be explicit user action.

---

## Contract version & drift

This file's `last_reviewed:` frontmatter anchors the contract version. When any procedure here changes, update every skill's pre-flight call to match and bump `last_reviewed:`.

`$lint #43` (vault lock orphan detection), `$lint #37` (rename marker surfacing), `$lint #1.4` (archive consistency) all depend on this contract's stability.
