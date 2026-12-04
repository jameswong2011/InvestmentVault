import os, sys, re, time, datetime, subprocess, random, json
os.chdir(os.environ.get("VAULT","/Users/alexcohen/InvestmentVault"))
exec(open(sys.argv[1]).read())
TODAY="2026-11-30"
HMS=time.strftime("%H%M%S"); BATCH=f"sync-{TODAY}-{HMS}"
HM=time.strftime("%H:%M")
# --- lock
import glob
for ex in glob.glob(".vault-lock")+glob.glob(".vault-lock.*"):
    print("LOCK_PRESENT", ex, open(ex).read()[:300]); sys.exit(1)
now=datetime.datetime.utcnow(); tok="%08x-%d"%(random.getrandbits(32), int(now.timestamp()))
fd=os.open(".vault-lock", os.O_WRONLY|os.O_CREAT|os.O_EXCL)
os.write(fd, f"---\ntoken: {tok}\nskill: /sync\nscope: vault-wide\nstarted_at: {now:%Y-%m-%dT%H:%M:%SZ}\ntimeout_at: {(now+datetime.timedelta(minutes=10)):%Y-%m-%dT%H:%M:%SZ}\nsession_id: grok-bot-daily-intel-triage-2026-11-30\n---\n\n# Vault lock\n\nHeld by /sync (token {tok}) since {now:%Y-%m-%dT%H:%M:%SZ}. Scope: vault-wide.\n".encode()); os.close(fd)
print("ACQUIRED", tok, BATCH)
def own():
    if f"token: {tok}" not in open(".vault-lock").read(): print("LOCK_LOST"); sys.exit(3)
try:
    for f in glob.glob(".rename_incomplete.*"): print("RENAME MARKER", f); raise SystemExit(4)
    # verify research notes exist
    for i,n in R.items(): assert os.path.exists(f"Research/{n}.md"), n
    MAN=f"_Archive/Snapshots/_sync-manifest ({BATCH}).md"
    open(MAN,"x").write(f"""---
type: sync-manifest
batch: {BATCH}
mode: default
status: in-progress
date: {TODAY}
---

# Sync Batch Manifest (in-progress)

Manifest written at Step 2.9 before any file modifications. Populated at
phase boundaries (end of Step 3, 4, 5) then flipped to status: completed
at Step 7.5.

If this file persists with status: in-progress, the sync crashed or was
interrupted. Recovery: inspect the sections below, then /rollback to
restore any Tier A snapshots listed.

## Theses with snapshots taken (Tier A)
_populated at end of Step 3_

## Theses with Log-only appends (Tier B)
_populated at end of Step 3_

## Sector notes touched
_populated at end of Step 4_

## Macro notes touched
_populated at end of Step 5_

## Source research notes processed
_populated at end of Step 3_
""")
    def sec_bounds(lines, name, last=False):
        idx=[k for k,l in enumerate(lines) if l.rstrip("\n")==f"## {name}"]
        if not idx: return None
        s=idx[-1] if last else idx[0]
        e=next((k for k in range(s+1,len(lines)) if lines[k].startswith("## ")), len(lines))
        return s,e
    def insert_end(lines, s, e, new):
        k=e
        while k>s+1 and lines[k-1].strip()=="": k-=1
        lines[k:k]=new
    def add_rr(lines, items, last=False):
        b=sec_bounds(lines,"Related Research",last)
        if b is None: return "noRR"
        s,e=b; body="".join(lines[s:e])
        new=[f"- {L(i)} — {d}\n" for i,d in items if f"[[Research/{R[i]}" not in body]
        if new: insert_end(lines,s,e,new)
        return len(new)
    def add_log(lines, entries):
        b=sec_bounds(lines,"Log")
        s,e=b; body="".join(lines[s:e])
        new=[f"- {L(i)}: {t}\n" for i,t in entries if f"[[Research/{R[i]}" not in body]
        if not new: return 0
        has_today=any(l.rstrip()==f"### {TODAY}" for l in lines[s:e])
        if has_today: insert_end(lines,s,e,new)
        else:
            k=e
            while k>s+1 and lines[k-1].strip()=="": k-=1
            block=(["\n"] if lines[k-1].strip()!="" else [])+[f"### {TODAY}\n"]+new
            if k<len(lines): block=block+["\n"]
            lines[k:k]=block
        return len(new)
    def add_risk(lines, text):
        b=sec_bounds(lines,"Risks"); s,e=b
        if "(added 2026-11-30)" in "".join(lines[s:e]) and text[:40] in "".join(lines[s:e]): return 0
        insert_end(lines,s,e,[text+"\n"]); return 1
    tierB=[]; prop={i:[] for i in R}; report={}
    own()
    for name,cfg in THESES.items():
        p=f"Theses/{name}.md"; lines=open(p).readlines()
        before=re.search(r"^conviction:.*$|^status:.*$", "".join(lines), re.M)
        fm_before=[l for l in lines[:20] if l.startswith(("conviction:","status:"))]
        rr=add_rr(lines,[(i,RR[i]) for i in cfg["rr"]])
        lg=add_log(lines,cfg["log"])
        rk=add_risk(lines,cfg["risk"]) if cfg.get("risk") else 0
        fm_after=[l for l in lines[:20] if l.startswith(("conviction:","status:"))]
        assert fm_before==fm_after
        open(p,"w").writelines(lines)
        what="Log + Related Research"+(" + Risks (new bullet, Tier B append)" if rk else "")
        tierB.append(f"- {p} — {what} — research-driven")
        report[cfg["tk"]]=dict(rr=rr,log=lg,risk=rk)
        for i,_ in cfg["log"]: prop[i].append(cfg["tk"])
    srcs="\n".join(f"- {L(i)}" for i in R)
    m=open(MAN).read()
    m=m.replace("## Theses with snapshots taken (Tier A)\n_populated at end of Step 3_","## Theses with snapshots taken (Tier A)\n- none (no Tier A edits; all appends)")
    m=m.replace("## Theses with Log-only appends (Tier B)\n_populated at end of Step 3_","## Theses with Log-only appends (Tier B)\n"+"\n".join(tierB))
    m=m.replace("## Source research notes processed\n_populated at end of Step 3_","## Source research notes processed\n"+srcs)
    open(MAN,"w").write(m)
    own(); sec_lines=[]
    for p,items in SECTORS.items():
        lines=open(p).readlines()
        rr=add_rr(lines,items); lg=add_log(lines,[(i,"Related Research + Log. "+d+".") for i,d in items])
        open(p,"w").writelines(lines); sec_lines.append(f"- {p} — Tier B (Related Research + Log)"); report[p]=dict(rr=rr,log=lg)
    m=open(MAN).read().replace("## Sector notes touched\n_populated at end of Step 4_","## Sector notes touched\n"+"\n".join(sec_lines)); open(MAN,"w").write(m)
    own(); mac_lines=[]
    for p,items in MACROS.items():
        lines=open(p).readlines()
        rr=add_rr(lines,items,last=True); lg=add_log(lines,[(i,d+".") for i,d in items])
        open(p,"w").writelines(lines); mac_lines.append(f"- {p} — Tier B (Related Research + Log)"); report[p]=dict(rr=rr,log=lg)
    m=open(MAN).read().replace("## Macro notes touched\n_populated at end of Step 5_","## Macro notes touched\n"+"\n".join(mac_lines)); open(MAN,"w").write(m)
    # propagated_to
    own()
    for i,n in R.items():
        p=f"Research/{n}.md"; t=open(p).read()
        assert t.startswith("---\n"); end=t.index("\n---",4)
        fm=t[:end]
        if "\npropagated_to:" in fm: continue
        val="["+", ".join(f"'{x}'" for x in prop[i])+"]"
        t=fm+f"\npropagated_to: {val}"+t[end:]
        open(p,"w").write(t)
    # _hot.md
    own()
    h=open("_hot.md").read()
    pre_words=len(h.split())
    hl=h.split("\n")
    def sec(name):
        s=hl.index(f"## {name}"); e=next(k for k in range(s+1,len(hl)) if hl[k].startswith("## ")); return s,e
    # ART
    s,e=sec("Active Research Thread")
    body=[l for l in hl[s+1:e] if l.strip()]
    cur=body[0]; prev=[l for l in body[1:] if l.startswith("*Previous")]
    m0=re.match(r"(\d{4}-\d{2}-\d{2}): (.*)",cur)
    newprev=[f"*Previous {m0.group(1)}:* {m0.group(2)}"]+prev
    newprev=newprev[:5]
    art=[f"{TODAY}: $sync {HM} ({BATCH}) — USTR Korea levers, Goldman 2028 memory deck, Nvidia neocloud allocation terms, GPU used-market/rent data, Colossus 2 TVA link, Samsung–Tesla refusal, ECRA diversion cases, 456X WFE logic split, China Telecom on Ascend; no conviction change"]+newprev
    hl[s+1:e]=[""]+art+["",""]
    # Latest Sync
    s,e=sec("Latest Sync")
    ls=["","- **NVDA**: ECRA diversion cases show channel-wide KYC exposure (Risks new bullet); neocloud demand-disclosure allocation; China Telecom 8k-Ascend MoE; Hopper residual value — Risks + Log/RR — unchanged (high)",
        "- **000660**: USTR Section 301 levers (35% credit, Intel Ohio DRAM, Dalian tools) — Risks (new bullet); Goldman 2028 DRAM −19% (commodity sleeve, mild weaken); Samsung–Tesla refusal; floor/no-cap LTSA claim [1×] — Log/RR — unchanged (medium)",
        "- **NBIS**: Nvidia reclaim clause ties power-ramp slips to allocation — Risks (new bullet); Hopper rents/used prices support older-vintage cash rate; IREN prepay benchmark — Log/RR — unchanged (medium)",
        "- **SNDK / 285A**: Goldman 2028 NAND −21% undercuts 'no downside' line (285A inferred) — Log/RR — unchanged (medium)",
        "- **SPCX**: Colossus 2 500 kV TVA tie-in (~1 GW claimed, >100 MW firm) enables but does not fire the ≥2 GW trigger; re-rent economics soften → CLOSE leg — Log/RR — unchanged (medium)",
        "- **LRCX / AMAT / KLA**: MS 2027 WFE logic-weighted (advanced logic +57% vs memory 40%) — Log/RR — unchanged (high)",
        "- **Log/RR only**: MU (USTR relative winner; Goldman deck vs CLOSE leg), CRWV (backstop exposure; DDTL-collateral bear challenged), TSM (Samsung 2nm second-source pitch), 6857 (test times), META (memory share of capex)",
        "- **Sectors**: DRAM & HBM, NAND, Semicap, Neoclouds, Compute (RR/Log). **Macro**: DRAM Memory Cycle, Sustainability of AI Capex, Datacenter Power (RR/Log)",""]
    hl[s+1:e]=ls
    # Sync Archive provenance comment
    s,e=sec("Sync Archive")
    comments=[l for l in hl[s+1:e] if l.startswith("<!--")]
    newc=f"<!-- {TODAY} ({BATCH}): hot-md-contract step 1 (outgoing Latest Sync sync-2026-11-29-170104 already summarised in ART *Previous*; no Sync Archive entry kept, mirroring prior runs), step 2 (outgoing event-sweep ART compressed to *Previous*, oldest *Previous* dropped at cap 5) and step 4 (pointer-compressed the 2026-11-15 sync OQ cohort, 15d); dropped the oldest provenance comment. -->"
    comments=[newc]+comments[:-1]
    hl[s+1:e]=[""]+comments+[""]
    # OQ: compress 2026-11-15 cohort, add new cohort at top
    s,e=sec("Open Questions")
    for k in range(s+1,e):
        if hl[k].startswith("- **[sync 2026-11-15 17:05]"):
            hl[k]="- **[sync 2026-11-15 17:05] Enforcement, funding door, buyer mix** → compressed 2026-11-30 (15d); see [[Theses/NVDA - Nvidia]] + [[Theses/NBIS - Nebius Group]] + [[Theses/000660 - SK Hynix]] §Outstanding Questions."
    first=next(k for k in range(s+1,e) if hl[k].startswith("- "))
    hl[first:first]=[f"- **[sync {TODAY} {HM}] Allocation terms, Korea levers, 2028 deck**: (1) Does Nvidia's reported neocloud reclaim clause appear in any NBIS/CRWV filing or call language? (2) Does Huang's 3 Dec Senate testimony bring a vendor KYC commitment? (3) Does Micron's 17 Dec FQ1 bit outlook side with Goldman's 2028 −19% or with the 2H28-tight supply read? (4) Does TVA file the Colossus 2 500 kV capacity as firm or curtailable?"]
    h2="\n".join(hl)
    post=len(h2.split())
    print("HOT words", pre_words, "->", post)
    if post>10000: print("HOT ABORT over hard cap; not written")
    else: open("_hot.md","w").write(h2)
    # watermark + flip
    own()
    subprocess.run(["touch",".last_sync"],check=True)
    m=open(MAN).read().replace("status: in-progress\ndate: 2026-11-30\n","status: completed\ndate: 2026-11-30\ncompleted_date: 2026-11-30\n",1)
    open(MAN,"w").write(m)
    print(json.dumps(report,indent=0))
    print("MANIFEST", MAN, "completed" if "status: completed" in m else "FLIP FAILED")
finally:
    if os.path.exists(".vault-lock") and f"token: {tok}" in open(".vault-lock").read():
        os.remove(".vault-lock"); print("LOCK RELEASED")
