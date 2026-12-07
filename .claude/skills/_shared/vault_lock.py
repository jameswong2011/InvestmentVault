#!/usr/bin/env python3
"""Vault lock helper — the single implementation of preflight.md Procedure 1.

Skills call this instead of hand-transcribing a bash lock block. Semantics are
specified in `.claude/skills/_shared/preflight.md` Procedure 1; this file is the
implementation of record (same script-first pattern as lint.py / generate_graph.py).

Usage (run from anywhere; the vault root is derived from this file's location):

  vault_lock.py acquire --scope vault-wide --skill "/sync all" --minutes 10
  vault_lock.py acquire --scope ticker --tickers NVDA --skill /deepen --minutes 5
  vault_lock.py acquire --scope ticker --tickers NVDA AMD BRK-B --skill /compare --minutes 10
  vault_lock.py acquire --scope read-only --skill "/lint NVDA" --minutes 2
  vault_lock.py verify  --token <TOKEN>
  vault_lock.py release --token <TOKEN>
  vault_lock.py status

First stdout line is machine-readable (pipe-delimited); a human message follows
on collision. Exit codes:

  acquire  0 ACQUIRED | 1 LOCK_HELD / LOCK_RACE | 2 STALE_LOCK | 64 usage error
  verify   0 LOCK_OK  | 3 LOCK_LOST             | 4 LOCK_STOLEN
  release  0 RELEASED or RELEASE_NOOP (never fails the final block)
  status   0 always

Lock files (vault root, git-ignored via `.vault-lock*`):
  .vault-lock                    vault-wide — conflicts with every other lock
  .vault-lock.<TICKER>           ticker — conflicts with vault-wide and itself
  .vault-lock.readonly.<token>   read-only — one file per reader; conflicts
                                 with vault-wide only, and blocks vault-wide

A lock whose timeout_at has passed is STALE. It is never stolen automatically:
acquire exits 2 and the user decides (Procedure 1.6).
"""
import argparse
import os
import re
import secrets
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(os.environ.get("VAULT_LOCK_ROOT") or Path(__file__).resolve().parents[3])
VAULT_WIDE = ".vault-lock"
READONLY_PREFIX = ".vault-lock.readonly"
TICKER_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,31}$")
ISO = "%Y-%m-%dT%H:%M:%SZ"


def now():
    return datetime.now(timezone.utc).replace(microsecond=0)


def parse_lock(path):
    """Return the lock's frontmatter as a dict (empty dict if unreadable)."""
    fm = {}
    try:
        for line in path.read_text(encoding="utf-8").splitlines()[1:]:
            if line.strip() == "---":
                break
            key, sep, value = line.partition(":")
            if sep:
                fm[key.strip()] = value.strip()
    except OSError:
        pass
    return fm


def is_live(fm):
    """A lock is live while timeout_at is in the future. Unparseable → stale."""
    try:
        return datetime.strptime(fm.get("timeout_at", ""), ISO).replace(tzinfo=timezone.utc) > now()
    except ValueError:
        return False


def all_locks():
    return sorted(p for p in ROOT.glob(".vault-lock*") if p.is_file())


def collision(path):
    """Classify an existing lock file → (exit_code, machine_line, human_message)."""
    fm = parse_lock(path)
    skill, token = fm.get("skill", "?"), fm.get("token", "?")
    scope, started, timeout = fm.get("scope", "?"), fm.get("started_at", "?"), fm.get("timeout_at", "?")
    detail = (f"   Skill:      {skill}\n   Token:      {token}\n   Scope:      {scope}\n"
              f"   Started:    {started}\n   Times out:  {timeout}\n   Lock file:  {path.name}\n")
    if is_live(fm):
        return (1, f"LOCK_HELD|{path.name}|{skill}|{token}|{timeout}",
                "❌ Another skill is running — vault lock held.\n" + detail +
                "Wait for it to finish. Only if the holder has certainly crashed, remove the lock\n"
                f"by hand (rm {path.name}) and re-run.")
    return (2, f"STALE_LOCK|{path.name}|{skill}|{token}|timeout_exceeded_at|{timeout}",
            "⚠️ Stale lock — timeout exceeded. The prior run may have crashed or may still be working.\n"
            + detail +
            "Locks are never stolen automatically. Either wait and re-run, or confirm the prior run\n"
            f"is abandoned, remove the lock by hand (rm {path.name}) and re-run.")


def write_lock(path, token, skill, scope, minutes, multi=None):
    """Atomic create (O_EXCL). Returns False if another run created it first."""
    started = now()
    lines = ["---", f"token: {token}", f"skill: {skill}", f"scope: {scope}",
             f"started_at: {started.strftime(ISO)}",
             f"timeout_at: {(started + timedelta(minutes=minutes)).strftime(ISO)}",
             f"session_id: {os.environ.get('CLAUDE_SESSION_ID') or os.environ.get('CODEX_THREAD_ID') or 'unknown'}"]
    if multi:
        lines.append(f"multi_scope: {' '.join(multi)}")
    lines += ["---", "", "# Vault lock", "",
              f"Held by {skill} (token {token}) since {started.strftime(ISO)}. Scope: {scope}.", ""]
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    return True


def fail(result):
    code, machine, human = result
    print(machine)
    print(human)
    return code


def acquire(args):
    token = f"{secrets.token_hex(4)}-{int(time.time())}"
    skill, minutes = args.skill, args.minutes

    if args.scope == "vault-wide":
        for existing in all_locks():
            return fail(collision(existing))
        path = ROOT / VAULT_WIDE
        if not write_lock(path, token, skill, "vault-wide", minutes):
            print(f"LOCK_RACE|{path.name}|created by a concurrent run between check and write — re-run")
            return 1
        print(f"ACQUIRED|{path.name}|{token}")
        return 0

    if args.scope == "read-only":
        vault_wide = ROOT / VAULT_WIDE
        if vault_wide.is_file():
            return fail(collision(vault_wide))
        path = ROOT / f"{READONLY_PREFIX}.{token}"
        write_lock(path, token, skill, "read-only", minutes)
        print(f"ACQUIRED|{path.name}|{token}")
        return 0

    # ticker scope — one lock per ticker, all-or-nothing
    tickers = list(dict.fromkeys(args.tickers or []))
    if not tickers:
        print("USAGE|--scope ticker requires --tickers T1 [T2 ...]")
        return 64
    for t in tickers:
        if not TICKER_RE.match(t) or t.lower().startswith("readonly"):
            print(f"USAGE|invalid ticker for a lock name: {t!r}")
            return 64
    vault_wide = ROOT / VAULT_WIDE
    if vault_wide.is_file():
        return fail(collision(vault_wide))
    acquired = []
    multi = tickers if len(tickers) > 1 else None
    for t in tickers:
        path = ROOT / f"{VAULT_WIDE}.{t}"
        result = collision(path) if path.is_file() else None
        if result is None and not write_lock(path, token, skill, f"ticker:{t}", minutes, multi):
            result = (1, f"LOCK_RACE|{path.name}|created by a concurrent run between check and write — re-run", "")
        if result:
            for held in acquired:  # never leave a proper subset held
                held.unlink(missing_ok=True)
            return fail(result)
        acquired.append(path)
    names = " ".join(p.name for p in acquired)
    print(f"ACQUIRED_MULTI|{token}|{names}" if multi else f"ACQUIRED|{names}|{token}")
    return 0


def held_by(token):
    return [p for p in all_locks() if parse_lock(p).get("token") == token]


def verify(args):
    mine = held_by(args.token)
    if not mine:
        print(f"LOCK_LOST|no lock file carries token {args.token} — it was removed or replaced. "
              "Abort the skill; do not write further.")
        return 3
    # Multi-ticker runs: every peer lock must still be ours.
    peers = parse_lock(mine[0]).get("multi_scope", "").split()
    for t in peers:
        path = ROOT / f"{VAULT_WIDE}.{t}"
        if not path.is_file():
            print(f"LOCK_LOST|{path.name}|peer lock of a multi-ticker run is gone. Abort the skill.")
            return 3
        actual = parse_lock(path).get("token")
        if actual != args.token:
            print(f"LOCK_STOLEN|{path.name}|now held by token {actual}. Abort the skill.")
            return 4
    print("LOCK_OK|" + " ".join(p.name for p in mine))
    return 0


def release(args):
    mine = held_by(args.token)
    for p in mine:
        p.unlink(missing_ok=True)
    if mine:
        print("RELEASED|" + " ".join(p.name for p in mine))
    else:
        print(f"RELEASE_NOOP|no lock file carries token {args.token} (already released, or removed by hand)")
    return 0


def status(_args):
    locks = all_locks()
    if not locks:
        print("NO_LOCKS")
        return 0
    for p in locks:
        fm = parse_lock(p)
        state = "LIVE" if is_live(fm) else "STALE"
        print(f"{state}|{p.name}|{fm.get('skill', '?')}|{fm.get('token', '?')}|"
              f"{fm.get('started_at', '?')}|{fm.get('timeout_at', '?')}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Vault lock helper (preflight.md Procedure 1)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("acquire")
    a.add_argument("--scope", required=True, choices=["vault-wide", "ticker", "read-only"])
    a.add_argument("--skill", required=True, help='skill name as invoked, e.g. "/sync all"')
    a.add_argument("--minutes", type=int, required=True, help="timeout budget")
    a.add_argument("--tickers", nargs="*", help="one or more tickers (scope ticker)")
    a.set_defaults(fn=acquire)
    for name, fn in (("verify", verify), ("release", release)):
        s = sub.add_parser(name)
        s.add_argument("--token", required=True)
        s.set_defaults(fn=fn)
    sub.add_parser("status").set_defaults(fn=status)
    args = ap.parse_args()
    if args.cmd == "acquire" and not 1 <= args.minutes <= 240:
        print("USAGE|--minutes must be between 1 and 240")
        return 64
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
