#!/usr/bin/env python3
"""Used by vault-git-sync.sh. Looks at what is staged for commit in the vault and prints one
"path<TAB>reason" line for each file that must not go to a public repository: a file whose new
lines look like a key or password (or hold one of this Mac's own keys), or one over GitHub's
size limit. It prints the file name and the kind of thing found, never the thing itself."""
import json, os, re, subprocess, sys

def git(*a):
    return subprocess.run(("git",) + a, capture_output=True).stdout

PATTERNS = [
    ("a private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("a GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})")),
    ("an API key", re.compile(r"\b(?:sk-(?:ant-|or-v1-|proj-|svcacct-)[A-Za-z0-9_-]{24,}|sk-[A-Za-z0-9]{32,}|xai-[A-Za-z0-9]{40,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|pa-[A-Za-z0-9_-]{40,}|xox[abprs]-[A-Za-z0-9-]{20,})")),
    ("a Telegram bot token", re.compile(r"\b\d{8,10}:AA[A-Za-z0-9_-]{33}\b")),
    ("a sign-in token", re.compile(r"\beyJ[A-Za-z0-9_-]{20,}\.eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}")),
]

def keylike(text):
    """A web address can look like a key ('sk-hynix-lays-out-...', '...-pa-att-...'). A real one
    carries digits and either capitals or a lot of digits; a run of lower-case words does not."""
    digits = sum(ch.isdigit() for ch in text)
    return text.startswith("-----BEGIN") or (digits >= 1 and (any(ch.isupper() for ch in text) or digits >= 6))


# this Mac's own keys, wherever they are kept outside the repository; never printed
own = set()
def walk(v):
    if isinstance(v, dict):
        for x in v.values(): walk(x)
    elif isinstance(v, list):
        for x in v: walk(x)
    elif isinstance(v, str) and len(v) >= 20 and " " not in v and not v.startswith(("http", "/")):
        own.add(v)
try:
    walk(json.load(open(".data/config.json", encoding="utf-8")))
except Exception:
    pass
try:
    for line in open(os.path.expanduser("~/.config/divergence-desk/env"), encoding="utf-8"):
        if "=" in line and not line.lstrip().startswith("#"):
            walk(line.split("=", 1)[1].strip().strip("'\""))
except Exception:
    pass

names = [n for n in git("diff", "--cached", "--name-only", "-z", "--diff-filter=AMR").decode("utf-8", "replace").split("\0") if n]
for name in names:
    try:
        size = int(git("cat-file", "-s", ":" + name).strip() or 0)
    except ValueError:
        size = 0
    if size > 95 * 1024 * 1024:
        print("%s\tover GitHub's file size limit (%d MB)" % (name, size // 1048576)); continue
    added = "\n".join(l[1:] for l in git("diff", "--cached", "-U0", "--no-color", "--", name).decode("utf-8", "replace").splitlines()
                      if l.startswith("+") and not l.startswith("+++"))
    if not added:
        continue
    why = next((label for label, pat in PATTERNS if any(keylike(m.group(0)) for m in pat.finditer(added))), None)
    if not why and any(k in added for k in own):
        why = "one of this Mac's own keys"
    if why:
        print("%s\tits new lines look like they hold %s" % (name, why))
