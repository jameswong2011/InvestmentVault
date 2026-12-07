# Skill Audit — 2026-12-06

> Register of the full audit of `.claude/skills/` and `.claude/workflows/`: what was changed, and every finding that was **not** fixed. Line numbers in the open-findings tables are from before the edits and may have shifted by a few lines; the quoted step names are the stable reference. Originals of retired skills: `.claude/skills-archive/2026-12-06/`. Everything is one `git diff` from the 2026-12-06 22:00 vault-sync commit.

## 1. What changed

### Skill set: 34 → 30 skills, 8 → 6 workflows

| Retired | Now | Why |
|---|---|---|
| `/slides` | `/filing TICKER slides` | Same Quartr calls (`list_documents` / `read_document`), same skeleton; the two files differed by a table's worth of detail |
| `/earnings-sweep` | `/event-sweep --earnings [N]` | Same universe, ledger and output folder; it also pointed at state files and an `--setup` flag that never existed |
| `/dependency-map`, `/value-chain`, `/macro-exposure` | `/exposure TICKER [chain\|macro]` | `dependency-map` was the union of the other two at lower depth |
| `portfolio-correlation`, `portfolio-supply-chain`, `portfolio-macro-exposure` | `portfolio-exposure` (`views:` correlation · supply-chain · macro) | One extraction agent per thesis instead of three; the macro view now persists as a Research synthesis note, not an unflagged dated note in `Macro & Technology/` |
| `/watchlist-sync --keywords` | `/monitor --seed` | Two skills created Quartr keyword alerts; only `/monitor` kept a provenance registry |

Kept separate after review: `/assumptions` (feeds the weekly `vault-contradictions` run), `/conviction-audit`, `/clean` vs `/archive-callouts` vs `/rollback` (different tool surfaces and lock scopes), `/retro` vs `/surface`.

### New shared helpers (script-first, same pattern as `lint.py` / `generate_graph.py`)

| File | Replaces | Evidence it was needed |
|---|---|---|
| `_shared/vault_lock.py` (`acquire` / `verify` / `release` / `status`) | ~230 lines of bash in `preflight.md` that each run re-transcribed, plus inline copies in 8 skills | `/graph`'s own history records a hand-rolled lock that other skills read as stale; release was `rm -f` with no ownership check; the read-only scope had no implementation. `preflight.md` 3,464 → 2,000 words |
| `_shared/snapshot.py` (snapshot + `restore`) | "`cp`, then Edit the copy to add frontmatter"; `/rollback` Step 5 "Read the snapshot, Write it back" | 471 of ~2,550 snapshots have no `snapshot_of:` key (`/lint #58`): invisible to `/clean`, uncascadable for `/rollback`. Bare `wait` hid `cp` failures. A restore retyped notes of up to 67k words and would have written the snapshot's `publish: false` onto the live note |

Both are wired into `/sync`, `/status`, `/prune`, `/rollback` and `/numbers`. Every lock-taking skill carries a one-paragraph lock protocol that overrides older wording.

### Defects fixed

| Where | Defect | Fix |
|---|---|---|
| all 34 skills | `allowed-tools: Bash(date * cp * mkdir *)` is one pattern that matches no real command, so nothing was pre-approved | One `Bash(cmd *)` rule per command. `rm`, `mv`, `curl` are listed in a comment and left on prompt: they were never pre-approved in practice, and enabling them is a permission decision. `python3` is limited to `.claude/skills/*` |
| `.agents/skills/` (Codex / headless mirror) | Generated 2026-09-09; the generator had been failing since `/earnings-sweep` was added; headless output uses the mirror's `$skill` syntax, so the weekly jobs were very likely running September's skills | Port script's skill table updated; mirror regenerated and `--check` passes. **Re-run `python3 .agents/port_claude_skills.py` after any skill edit** |
| `numbers_compute.py` | Revenue growth ≥150% written unconverted (NBIS shows `+4.8% YoY` for +479%); multi-figure cells overwritten by one number (PLTR, IREN) | Growth converts unconditionally; composite cells return `skipped` (26 of 491 mapped rows in the vault today) |
| `extract_transcript_signals.py` | Exited 3 on the cache shape the skill told the runner to write; with no prior call it reported speaker titles as "new language" | Accepts `{paragraphs}`; no priors → no new-language list. Skill now specifies the combined `{full, qna}` cache, pagination, and an already-ingested check |
| `/monitor`, `/sweep`, `/catalyst` 2a-bis/2a-ter | Read `.data/quartr_watchlist.json` / `quartr_ids.json`; only `quartr_watchlists.json` exists. `/monitor` aborted on every run | Repointed; `_shared/quartr.md` routing table corrected |
| `/sync` | Section-extract awk printed headings only; Log-confirmation awk had reversed operands (false "already propagated"); body-change override diffed against `HEAD` and could not fire after the nightly commit; skill-origin classification read a cache stale for exactly the theses being classified; no-op runs left an `in-progress` manifest; research links filed under `## Legacy Callouts` (18 instances on disk) | `extract_sections.py`; grep line-range; diff against the last commit before `.last_sync`; live Log tail; always flip; placement rule |
| `/status` | Text authorised dispatching the sector snapshot in the same block as the edit; batch timestamp never printed; registry-append failure indistinguishable from a failed move; 3-minute lock held across a confirmation prompt | Removed; printed; separated; 10 minutes |
| `/prune` | Stale flag keyed on the last Log entry, which weekly `Numbers refresh:` stamps keep fresh; closure `mv` could overwrite an archived file; no step said when to take the write lock; a subagent held the read lock | Last substantive entry; collision guard; Stage 0 after approval; main thread owns both locks |
| `/rollback` | The normal ticker → pick path restored under a read-only lock; closure reversal both un-archived and snapshotted the archived copy; a thesis-manifest rollback `rm`'d the thesis | Lock upgrade at selection; single treatment (Step 6.2); snapshot before removal |
| `/ingest` | Held `.vault-lock` while handing off to `/transcript` / `/filing`, which then could not take their ticker lock | Hand-offs take no lock; also parses Earnings Sweep digests |
| `/catalyst` | 5-minute lock on an 11–15-minute run; `_hot.md` cap stated as 4,000/5,000 (contract: 8,000/10,000); full read of every thesis no longer fits; `list_events` without `limit`; hard-coded "2026" | 25 minutes; contract caps; section extract + dated-line sweep; `limit: 200` with paging; parameterised year |
| `/clean` | Every expired snapshot whose source was later modified was "protected", which is all of them: nothing deletable at 30, 90 or 180 days. Daily-intel patterns matched 0 of 387 files; inbox and daily-intel modes pointed at Steps 3.5 / 4.5 that do not exist | Only the newest snapshot per source is the safety net; current filenames plus a referenced-elsewhere guard; real step references |
| `/archive-callouts` + `lint.py` #52 | Would have read all 183 notes in full, written `→ **Prompt:** *text*` into every entry, and each entry's Response sub-bullet would raise an Important lint finding | Grep-gate; Prompt label stripped; lint tests top-level bullets only |
| workflows | `portfolio-stress-test` wrote Log bullets the prefix registry cannot see (13 on disk) and persisted a "finding" for the top survivor; `portfolio-retro` ranked every unreactive name above every inverted one; `portfolio-scenario` cited the wrong phases | Exact Log format; persist only confirmed weaknesses; ranking computed in the script from the skill's formula; phase references |
| smaller | `/thesis` section list omitted `## Management and culture`; `/compare` regenerated its batch timestamp mid-run; `/scenario` and `/rollback` looked for archived theses only at `_Archive/` root; `/deepen --section` advised by three skills though the flag does not exist; `/conviction-audit` cited the wrong lint check | Fixed |

## 2. Open findings (not fixed)

Ordered by what I would do next. H/M/L = severity.

### Structural

| # | Skill | Finding | Suggested change |
|---|---|---|---|
| 1 | all large skills | `sync` 10.1k words, `retro` 8.5k, `deepen` 8.2k, `numbers` 7.0k, `rollback` 6.5k: far past the size at which the skill body is truncated in context (CLAUDE.md Rule 11). Roughly 9k words across the 18 large skills are dated incident history and rationale | Move history to each `RATIONALE.md`; split the longest into a short spine plus per-phase files read on demand. Three skills have text anchors the Codex port depends on (`deepen` BM section, `retro` / `surface` / `prune` Execution-context headings, `ingest` PDF line) |
| 2 | `/rename` (H) | Uses shell `mv` plus ~300 lines of hand-rolled link rewriting. Obsidian updates links natively (`alwaysUpdateLinks: true`); the stem `replace_all` double-rewrites when the new name extends the old (`Meta` → `Meta Platforms Platforms`); repair mode reads the old name from the already-renamed file; it edits `_graph.md`, which `/graph` owns | Move through the Obsidian CLI, verify with one residual-stem grep, keep the Edit loop as fallback, delete the graph and snapshot-rewrite steps |
| 3 | `/deepen` (H) | `--sync-metrics` is a second skill (49% of the file) with its own prefix, manifest and lock scope. Batch mode snapshots and locks vault-wide **before** detection and the confirmation gate, so a `none` answer leaves orphan snapshots and an `in-progress` manifest | Extract to its own skill; order = detect → confirm → lock → snapshot → apply |
| 4 | `/scenario` (H) | Forward mode reads every thesis, macro note and the graph in one message (~1.4M words) and holds the vault-wide lock through analysis and the approval gate | Make `portfolio-scenario` the unscoped path; acquire at 6.1 |
| 5 | `/retro` (H) | Two skills fused: a cheap activity digest and a web overlay its own workflow says rate-limits. The price cache has no window key (a 7-day move is reused as the 30-day one); invariants 3 and 4 contradict on whether `/sync` propagates; `mixed` is scored at 0.5× in one place and dropped in another | Keep the digest in the skill, give the overlay to `portfolio-retro` |
| 6 | `/surface` (M) | Read budget stated as 150–200k words, measured ~680k; no output skeleton (12 of 66 scans have the four required sections); `_followups.md` holds 67 open surface entries against a cap of 50; unaddressed callouts never surfaced despite CLAUDE.md | Re-budget; diff against the previous scan; cap new entries per run |
| 7 | `/compare` (H) | "Read every research note linked from every thesis" has no cap (NVDA vs 000660 ≈ 816 notes); the sector-edit rollback restores a snapshot still carrying `snapshot_*` keys and skips the failing sector; `/rollback compare-…` is advertised but rollback has no such entry | Port `/deepen`'s read cap; use `snapshot.py restore`; one batch id per run |
| 8 | `/thesis` (H) | The sector prompt offers "(c) Cancel — no files written" after the thesis file is saved; the Step 1.0 probe table still uses the archive glob the text says matched nothing | Resolve the sector before Step 3.5; rebuild the table from Signals A–E |
| 9 | `/stress-test` (M) | Phase 2.4 scans peers' `log_tail` for eight prefixes, six of which no Log entry in the vault uses (0 matches in 307 entries); 4.6a describes an unreachable state; the Assumption table duplicates `/assumptions` with different columns | Delete 2.4 and 4.6a; run the `/assumptions` Method inside Phase 3 |
| 10 | `/prune` (H) | Unscoped Phase 1 full-reads every thesis (1.2M words); no DOWNGRADE action although over-convicted highs are flagged; `Prune upgrade` does not reset `/sync`'s drift window; closure is a weaker copy of `/status`'s | Mechanical Pass 1 from frontmatter + graph; one shared closure contract |
| 11 | `/transcript` (M) | `--diff` mode needs per-quarter metrics nothing computes and writes `source_type: analyst-report`; Step 7.5 hand-lists verifier checks that `verify_note.py` exempts for `earnings`; fireside / CMD events are forced into the quarter-shaped filename | Call `verify_note.py`; give diff its own type |
| 12 | `/ingest` + `verify_note.py` (M) | The 1,556-word numbered spec contradicts the script (#13 advisory in the script, blocking in the text); a `deep-dive` on a 40k-word filing needs ~8,800 body words to pass, so `/filing` notes on a 10-K will be blocked and deleted; a note that discusses a paywall is deleted as paywalled | Replace the spec with a gating table; add a `--kind delta` exemption |
| 13 | `/numbers` (M) | Cells already corrupted need a hand repair: NBIS Revenue Growth, PLTR and IREN Revenue Growth; Step 0.4 probes targets Step 1 has not resolved; `/loop 1m` in the cadence note means every minute | Repair the three cells; reorder |
| 14 | `/catalyst` (M) | Phase 2 is four patch layers (2a0, 2a, 2a-bis, 2a-ter) with three queue definitions; the FMP universe calendar is capped at 4,000 rows; structure lists 7 tables, text says 6 plus a Notes block | One Phase 2: ledger, then one `list_events` per watchlist |
| 15 | `/rollback` (M) | Strikes through Log entries (Tier 2 says append-only; `/scenario reverse` does the same job append-only); batch-id entry is undocumented, so the stress-test / thesis / deepen manifest cascades are unreachable from the documented arguments | Append a `Reverted:` entry; accept a batch id |
| 16 | `/clean` (M) | 271 manifests (185 sync), 200 frontmatter-less snapshots and 11 non-`.md` files are never cleaned by any mode; classification is model-executed over 2,500 rows | Script the inventory (shared with `lint.py` and `/rollback`); add a manifest mode |
| 17 | `/archive-callouts` (M) | Never run: 171 candidates in 50 notes. Per-candidate Edit loops for a deterministic transform; no confirmation before rewriting ~50 notes | Script parse → transform → verify |

### Contract and CLAUDE.md drift (your call — Tier 1)

| Item | Detail |
|---|---|
| `_hot.md` | 9,756 words against a hard cap of 10,000; Recent Conviction Changes is 4,401 words against a 1,200 budget. Six skills restate the contract with "never compressed" or a two-step prune that cannot reach the cap. CLAUDE.md says Sync Archive entries are never removed; the contract drops the oldest |
| Research-note spec | `/stress-test`, `/compare`, `/deepen`, `/scenario`, `/retro`, `/brief` notes use their own sections and title-case filename suffixes; CLAUDE.md requires four body sections and `[Topic] - [source type]`. Of 40 stress-test notes, 8 have `## Thesis Delta` |
| Graph primer | "Read `_graph.md` once" now costs ~500 KB per run in six skills; a ticker-scoped extract would do |
| `/status` 2F | `draft → active` skips the Tier 3 prompt on the skill's own authority; CLAUDE.md lists all `status:` transitions as confirmation-required |
| Voice exemplar | `Mental Models/Writing Standards.md` is mandatory for new body prose; no skill reads it |
| CLAUDE.md Rule 10 | Lock-scope list omits `/event-sweep`, `/watchlist-sync`, `/monitor`, `/sweep`, `/filing`, `/retro`, `/archive-callouts`; `preflight.md` §1.2 now has the full table |
| Thesis section list | CLAUDE.md's 15-item list omits `## Management and culture`, which the Template has |
| Snapshot `publish:` | Snapshots on disk carry `publish: false` though no skill sets it; `snapshot.py` now sets it and records the original for restore |

### Usage evidence (for the next pruning decision)

| Skill | Trace on disk |
|---|---|
| `/numbers` | 1,418 Log entries, 1,503 snapshots |
| `/stress-test`, `/compare`, `/scenario`, `/brief`, `/retro` | 43 · 13 · 5 · 2 · 1 notes |
| `/transcript` | 2 notes; earnings are in practice ingested as news (15 notes in six weeks) |
| `/filing`, `/monitor`, `/archive-callouts`, `/prune` | no trace |
| `vault-contradictions`, `portfolio-stress-test` | 13 weekly and 3 monthly notes; the other four workflows have left none |
