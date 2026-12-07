#!/usr/bin/env python3
"""Snapshot helper — copy vault notes into _Archive/Snapshots/ with provenance frontmatter.

Replaces the two-step "cp, then Edit the copy to add frontmatter" pattern. That
pattern loses its second step often enough that a large share of historical
snapshots carry no `snapshot_of:` key, which makes them invisible to /clean and
uncascadable for /rollback (the class /lint #58 reports). One call here does
both steps, verifies the result, and is all-or-nothing across the files given.

Usage (run from anywhere; the vault root is derived from this file's location):

  snapshot.py --trigger sync --label "pre-sync 2026-12-06-101500" \
      --batch sync-2026-12-06-101500 "Theses/NVDA - Nvidia.md" "Sectors/Semiconductors.md"

  --trigger  value for `snapshot_trigger:` (sync, status, deepen, numbers, prune, …)
  --label    text inside the parentheses of the snapshot filename; each skill keeps
             its own convention, e.g. "pre-status 2026-12-06-101500"
  --batch    optional value for `snapshot_batch:` (cascade key for /rollback)
  --extra    optional extra frontmatter, repeatable: --extra rename_target="[[Theses/X - New]]"

Each snapshot is written to `_Archive/Snapshots/<source stem> (<label>).md` with
`snapshot_of`, `snapshot_date`, `snapshot_trigger` (and `snapshot_batch`, extras)
placed first in the frontmatter, and `publish: true` flipped to `publish: false`
so an archived copy can never be picked up by the website sync. The body is
byte-identical to the source.

Output: one `SNAPSHOT|<source>|<destination>` line per file, then `SNAPSHOT_OK|<n>`.
Exit 0 on success. On any failure nothing is left behind: `SNAPSHOT_FAIL|<reason>`,
exit 1 — the calling skill must stop before editing anything.

Restore (used by /rollback Step 5 — a file copy, never a model retype of the note):

  snapshot.py restore "_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-12-06-101500).md"
  snapshot.py restore "<snapshot>" --to "Theses/NVDA - Nvidia.md"

Writes the snapshot's content to its `snapshot_of:` target (or --to), with the
snapshot-only keys (`snapshot_*`, `rename_target`) removed. `publish:` is a pipeline
flag, not thesis content: the restored file keeps the live target's current value
when the target exists, else the value recorded at snapshot time. Prints
`RESTORED|<snapshot>|<target>`; exit 1 with `RESTORE_FAIL|<reason>` and no change
on failure. Take the pre-rollback safety snapshot BEFORE calling this.
"""
import argparse
import os
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(os.environ.get("VAULT_LOCK_ROOT") or Path(__file__).resolve().parents[3])
SNAPSHOTS = ROOT / "_Archive" / "Snapshots"
SNAPSHOT_KEY = re.compile(r"^snapshot_[a-z_]+:")
LABEL_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._-]{2,79}$")


def split_frontmatter(text):
    """Return (frontmatter_lines, body) — frontmatter_lines is None when absent."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 3)
    while end != -1 and text[end + 4:end + 5] not in ("\n", ""):
        end = text.find("\n---", end + 4)
    if end == -1:
        return None, text
    return text[4:end].split("\n"), text[end + 4:]


def build(text, keys):
    fm, body = split_frontmatter(text)
    if fm is None:
        return "---\n" + "\n".join(keys) + "\n---\n\n" + text, text
    kept = []
    for line in fm:
        if SNAPSHOT_KEY.match(line):
            continue  # a restored file may still carry an older snapshot's keys
        if re.match(r"^publish:\s*true\s*$", line):
            line = "publish: false"
            keys = keys + ["snapshot_publish: true"]  # original value, read back by restore
        kept.append(line)
    return "---\n" + "\n".join(keys + kept) + "\n---" + body, body


STRIP_ON_RESTORE = re.compile(r"^(snapshot_[a-z_]+|rename_target):")


def restore(argv):
    ap = argparse.ArgumentParser(prog="snapshot.py restore")
    ap.add_argument("snapshot")
    ap.add_argument("--to")
    a = ap.parse_args(argv)

    def fail(reason):
        print(f"RESTORE_FAIL|{reason}")
        return 1

    root = ROOT.resolve()
    snap = (ROOT / a.snapshot).resolve() if not os.path.isabs(a.snapshot) else Path(a.snapshot).resolve()
    try:
        snap_rel = snap.relative_to(root)
    except ValueError:
        return fail(f"outside the vault: {a.snapshot}")
    if not snap.is_file() or snap_rel.parts[:1] != ("_Archive",):
        return fail(f"not an existing file under _Archive/: {a.snapshot}")
    fm, body = split_frontmatter(snap.read_text(encoding="utf-8"))
    if fm is None:
        return fail("snapshot has no frontmatter — cannot identify its target; pass --to and restore by hand")
    meta = {}
    for line in fm:
        key, sep, value = line.partition(":")
        if sep and STRIP_ON_RESTORE.match(line):
            meta[key.strip()] = value.strip()
    target_raw = a.to
    if not target_raw:
        m = re.match(r'^"?\[\[(.+?)\]\]"?$', meta.get("snapshot_of", ""))
        if not m:
            return fail("no usable snapshot_of: key — pass --to")
        target_raw = m.group(1) + ("" if m.group(1).endswith(".md") else ".md")
    target = (ROOT / target_raw).resolve()
    try:
        target_rel = target.relative_to(root)
    except ValueError:
        return fail(f"target outside the vault: {target_raw}")
    if target.suffix != ".md" or target_rel.parts[:2] == ("_Archive", "Snapshots"):
        return fail(f"invalid restore target: {target_raw}")
    if not target.parent.is_dir():
        return fail(f"target folder does not exist: {target_rel.parent}")

    publish = None
    if target.is_file():
        live_fm, _ = split_frontmatter(target.read_text(encoding="utf-8"))
        for line in live_fm or []:
            if re.match(r"^publish:", line):
                publish = line
                break
    if publish is None and meta.get("snapshot_publish"):
        publish = f"publish: {meta['snapshot_publish']}"
    kept = []
    for line in fm:
        if STRIP_ON_RESTORE.match(line):
            continue
        if publish and re.match(r"^publish:", line):
            line = publish
        kept.append(line)
    out = "---\n" + "\n".join(kept) + "\n---" + body
    try:
        tmp = target.with_name(target.name + ".restore-tmp")
        tmp.write_text(out, encoding="utf-8")
        os.replace(tmp, target)
    except OSError as exc:
        return fail(str(exc))
    if not target.read_text(encoding="utf-8").endswith(body):
        return fail(f"verification failed for {target_rel.as_posix()}")
    print(f"RESTORED|{snap_rel.as_posix()}|{target_rel.as_posix()}")
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "restore":
        return restore(sys.argv[2:])
    ap = argparse.ArgumentParser(description="Snapshot vault notes with provenance frontmatter")
    ap.add_argument("--trigger", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--batch")
    ap.add_argument("--extra", action="append", default=[])
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()

    def fail(reason, created=()):
        for p in created:
            p.unlink(missing_ok=True)
        print(f"SNAPSHOT_FAIL|{reason}")
        return 1

    if not LABEL_RE.match(a.label):
        return fail(f"invalid --label {a.label!r} (letters, digits, space, . _ - only; 3-80 chars)")
    if not re.match(r"^[a-z][a-z0-9-]{1,40}$", a.trigger):
        return fail(f"invalid --trigger {a.trigger!r}")
    extras = []
    for item in a.extra:
        key, sep, value = item.partition("=")
        if not sep or not re.match(r"^[a-z][a-z0-9_]*$", key):
            return fail(f"invalid --extra {item!r} (expected key=value)")
        extras.append(f"{key}: {value}")

    plan = []
    for raw in a.files:
        src = (ROOT / raw).resolve() if not os.path.isabs(raw) else Path(raw).resolve()
        try:
            rel = src.relative_to(ROOT.resolve())
        except ValueError:
            return fail(f"outside the vault: {raw}")
        if not src.is_file() or src.suffix != ".md":
            return fail(f"not an existing .md file: {raw}")
        if rel.parts[:2] == ("_Archive", "Snapshots"):
            return fail(f"refusing to snapshot a snapshot: {raw}")
        dest = SNAPSHOTS / f"{src.stem} ({a.label}).md"
        if dest.exists():
            return fail(f"snapshot already exists (never overwritten): {dest.relative_to(ROOT)}")
        if any(d == dest for _, _, d in plan):
            return fail(f"two sources map to the same snapshot name: {dest.name}")
        plan.append((src, rel, dest))

    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    created = []
    for src, rel, dest in plan:
        keys = [f'snapshot_of: "[[{rel.with_suffix("").as_posix()}]]"',
                f"snapshot_date: {date.today().isoformat()}",
                f"snapshot_trigger: {a.trigger}"]
        if a.batch:
            keys.append(f"snapshot_batch: {a.batch}")
        keys += extras
        try:
            text = src.read_text(encoding="utf-8")
            out, body = build(text, keys)
            tmp = dest.with_name(dest.name + ".tmp")
            tmp.write_text(out, encoding="utf-8")
            os.replace(tmp, dest)
            created.append(dest)
            written = dest.read_text(encoding="utf-8")
            if not written.endswith(body) or f"\n{keys[0]}\n" not in "\n" + written:
                return fail(f"verification failed for {dest.name}", created)
        except OSError as exc:
            return fail(f"{raw}: {exc}", created)

    for src, rel, dest in plan:
        print(f"SNAPSHOT|{rel.as_posix()}|{dest.relative_to(ROOT).as_posix()}")
    print(f"SNAPSHOT_OK|{len(plan)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
