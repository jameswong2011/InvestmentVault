
import os,re,subprocess,sys,datetime,json
V="/Users/alexcohen/InvestmentVault";os.chdir(V)
H='python3';L=[H,'.claude/skills/_shared/vault_lock.py'];DRY=len(sys.argv)>1 and sys.argv[1]=='dry'
D='2026-12-25'
R={'01':"000660 MRVL NVDA AMAT - Trump Says He Will Sign the Chip Export Controls Bill - news",
'02':"NBIS 000660 NVDA - SemiAnalysis Sees Southeast Asia GPUs Forced to Market under Export Bill - news",
'03':"000660 - SK Hynix Board Approves 10 Billion AI and Chip Fund for 2027 - news",
'04':"000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news",
'06':"NET - Cloudflare TEPD Disaggregation Cuts p95 First-Token Time - deep-dive",
'07':"ANT - Anthropic Founders Kept Voting Majority with One Class F Share - news",
'08':"ANT PANW - Anthropic OSS Scanner Early Results and Patch Rates - deep-dive",
'09':"000660 NBIS NVDA - Man Group Sees Hyperscaler Capex Expectations Peaking in 2027 - deep-dive",
'10':"000660 - US and China Extend Trade Truce to July 2027 - news"}
W={k:'[[Research/'+D+' - '+v+']]' for k,v in R.items()}
ANN={'01':"NBC News 24 Dec: Trump says he will sign the export-controls bill and will not veto it, 'soon, as it gets sent to me' (stated intention, no signature reported); China's Foreign Ministry threatens 'resolute countermeasures'",
'02':"Longbridge/Wallstreetcn 24 Dec relaying SemiAnalysis (second-hand): 25–50% of ~362K Nvidia GPUs at 13 Southeast Asian sites may reach the open market in Q1 2027, related quotes 15–30% below new builds; allied equipment vendors more exposed than US peers",
'03':"Seoul Economic Daily 24 Dec: board approved $10B (~₩13.4T, ~14% of ₩98.7T net cash) for outside AI/chip funds in quarterly 2027 instalments; managers unselected, size and timing may change",
'04':"BigGo 23 Dec, cross-checked to TrendForce: DDR5 2Gx8 spot −16% from early December to 22 Dec, 16Gb −4.44% w/w to $50.17; 512Gb TLC −1.48% w/w to $9.236; spot only, thin volume",
'06':"Cloudflare engineering blog 23 Dec: TEPD serving split cut p95 first-token time 51.9% (10.31s→4.96s) and raised prompt tokens/s 24.2% on DeepSeek-V4.1-Flash-1214; not a controlled comparison, no cost or margin data",
'07':"Observer 23 Dec: founders' firm paid $7 for the only Class F share (50.1% of the general vote); $26B placement shares carry no ordinary votes; Long-Term Benefit Trust elects the board majority",
'08':"Anthropic 22 Dec (self-published): 85,077 free scanner reports, 25% patched (36% of high/critical); ~$8.7M of API usage covered by Anthropic; no paid tier or revenue disclosed",
'09':"Man Group 2027 outlook (early Dec, undated): hyperscaler capex expectations 'appear to have peaked' and look biased to the downside in 2027; an expectations call, not a forecast that spending falls",
'10':"SiliconANGLE 23 Dec: US–China tariff and rare-earth truce extended six months to 10 July; does not settle S.6088; predates Trump's 24 Dec statement that he will sign"}
def Th(x): return 'Theses/'+x+'.md'
HY,NB,NE,AN,PA,NV,MR,AM,LR,KL,MU,SN=[Th(x) for x in ["000660 - SK Hynix","NBIS - Nebius Group","NET - Cloudflare","ANT - Anthropic","PANW - Palo Alto Networks","NVDA - Nvidia","MRVL - Marvell Technology","AMAT - Applied Materials","LRCX - Lam Research","KLA - KLA Corporation","MU - Micron Technology","SNDK - SanDisk"]]
SD,SN2,SF,SC,SA,SE=['Sectors/'+x+'.md' for x in ["DRAM & HBM Memory","Neoclouds & GPU-as-a-Service","Frontier AI Model Labs","Cybersecurity","NAND Memory & Storage","Semiconductor Capital Equipment"]]
MD,MS=['Macro & Technology/'+x+'.md' for x in ["DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects","Sustainability of AI Capex"]]
conv={HY:'low',NB:'medium',NE:'medium',AN:'medium',PA:'medium',NV:'high',MR:'medium',AM:'high',LR:'high',KL:'high',MU:'low',SN:'medium'}
LOG={
HY:[('01',"§Risks MATCH Act row updated — signing moves from open to stated intent; no signature, countermeasure or Wuxi/Dalian licence decision reported"),
('03',"§Risks row added — ~14% of Q3 net cash earmarked for outside funds alongside, not instead of, the return pledge"),
('04',"§Risks demand row updated — DDR5 chip spot now −16% in December; contract prints not shown to follow"),
('10',"§Risks MATCH Act row — truce covers tariffs and rare earths, not S.6088"),
('02',"HBM wafer mix could shift toward Korea if Chinese capacity is capped (SemiAnalysis, relayed), offset by retaliation risk"),
('09',"peak-expectations call is a demand-side caution; no SK hynix figure")],
NB:[('02',"§Risks export-liability bullet qualified — forced Southeast Asian resale could weaken 1H27 rental quotes, against the earlier 'supports pricing' read; indirect, no Nebius exposure stated"),
('09',"hyperscaler capex expectations seen peaking — demand-side caution, no Nebius datapoint; no trigger touched")],
NE:[('06',"§Business Model Workers AI updated — better GPU serving efficiency is a possible offset to inference margin drag, but no cost or margin figure is disclosed")],
AN:[('07',"§Key Metrics ownership row updated — control mechanics clarified, no change to the 50.1% already recorded"),
('08',"§Bull Case security bullet qualified — capability and uptake shown, monetisation not")],
PA:[('08',"free AI-led open-source scanning is a secondary read-across only; Palo Alto is not mentioned")],
NV:[('01',"signing now stated intent; Trump separates 'elite' chips from 'more standard' chips he wants sold"),
('02',"possible resale of 90–180K installed GPUs would compete with new shipments in 1H27 [inference]"),
('09',"hyperscaler capex expectations seen biased to the downside — demand-side caution")],
MR:[('01',"named among 24 Dec decliners in a shortened session, no percentage or exposure given")],
AM:[('01',"named among 24 Dec decliners; signing now stated intent"),('02',"SemiAnalysis (relayed) sees a smaller incremental hit for US tool makers than for ASML and Tokyo Electron")],
LR:[('02',"SemiAnalysis (relayed) sees a smaller incremental hit for US tool makers than for ASML and Tokyo Electron")],
KL:[('02',"SemiAnalysis (relayed) sees a smaller incremental hit for US tool makers than for ASML and Tokyo Electron")],
MU:[('04',"DDR5 2Gx8 spot −16% in December; spot only, contract pass-through not shown")],
SN:[('04',"512Gb TLC wafer decline slows to −1.48% w/w at $9.236; sellers firmer but bids still below and volume thin")],
}
SLOG={
SD:[('01',"signing of the export bill is now stated intent"),('03',"SK hynix recycles part of its cash into outside AI/chip funds"),('04',"§Investor Heuristics updated — DDR5 chip spot −16% in December while NAND wafers steady"),('10',"truce extended without settling S.6088"),('09',"hyperscaler capex expectations seen peaking")],
SN2:[('02',"§Macro shifts updated — Southeast Asian resale supply as a 1H27 rental-price risk"),('09',"capex-expectations caution for downstream compute sellers")],
SF:[('07',"founder voting control mechanics at ANT"),('08',"free security scanning subsidised by Anthropic; no monetisation disclosed")],
SC:[('06',"NET inference-serving efficiency, not a security product"),('08',"AI-found flaws at scale with a 25% patch rate; vendor read-across is inference")],
SA:[('04',"§Investor Heuristics updated — wafer spot decline slowing, no volume recovery")],
SE:[('01',"signing of the export bill is now stated intent; ASML closed −1.5% on 24 Dec"),('02',"allied vendors seen more exposed than US peers (SemiAnalysis, relayed)")],
MD:[('04',"DDR5 spot weakness widens; contract prices remain the test of the cycle call")],
MS:[('09',"§Funding crossover updated — Man Group sees capex expectations peaking")],
}
def sub(t,a,b,f):
    assert t.count(a)==1,(f,t.count(a),a[:70]); return t.replace(a,b)
def app_line(t,start,add,f):
    ls=t.split('\n'); i=[n for n,l in enumerate(ls) if start in l and not l.startswith('- [[')]
    assert len(i)==1,(f,len(i),start[:60]); return ls,i[0],add
files=list(LOG)+list(SLOG)
orig={f:open(f,encoding='utf-8').read() for f in files}; T=dict(orig); tierA=set()
# --- body edits
t=T[HY]
t=sub(t,"China-fab licences and Beijing retaliation (updated 2026-12-24)","China-fab licences and Beijing retaliation (updated 2026-12-25)",HY)
t=sub(t,"presidential signing unconfirmed as of 23 Dec KST [web: vlsi.kr; 1×: tikr.com].","Trump told NBC News on 24 Dec he will sign the export-controls bill and will not veto it, \"soon, as it gets sent to me\"; no signature is reported yet [web: vlsi.kr; 1×: tikr.com; 1×: nbcnews.com] ("+W['01']+"). The US–China truce was extended six months to 10 July on 23 Dec, but it covers tariffs and rare-earth supply rather than the bill [1×: siliconangle.com] ("+W['10']+").",HY)
t=sub(t,"| Presidential signing; 31 Dec Wuxi/Dalian tool-licence decision;","| Actual signature (stated intent only so far); 31 Dec Wuxi/Dalian tool-licence decision;",HY)
t=sub(t,"DDR5 −4% early Dec, and 512Gb TLC wafers >−20% [1×: TrendForce via Tom's Hardware].","DDR5 −4% early Dec, and 512Gb TLC wafers >−20% [1×: TrendForce via Tom's Hardware]. TrendForce's 23 Dec survey widens the DDR5 2Gx8 spot fall to 16% since early December, while 512Gb TLC slipped only 1.48% on the week; both are thin-volume spot prints, not contract prices [web: trendforce.com, finance.biggo.com] ("+W['04']+").",HY)
ls=t.split('\n'); i=[n for n,l in enumerate(ls) if l.startswith("| Demand-side 2027 softening via export-control CSP squeeze")]; assert len(i)==1
ls.insert(i[0]+1,"| Surplus cash recycled into outside funds (added 2026-12-25) | The board approved $10B (~₩13.4T, about 14% of ₩98.7T Q3 net cash) for externally managed AI and semiconductor funds, paid in quarterly instalments through 2027 and aimed mainly at listed companies. With January's commitment of up to $10B to a US AI solutions company, pledges reach as much as $20B. The company says capex and the return policy proceed as planned, but the marks would fall in the same AI drawdown that hurts memory [inference] [1×: en.sedaily.com] ("+W['03']+"). | Manager selection and mandate; any slippage in the ~₩100T return framework; fund marks relative to net cash. |")
T[HY]='\n'.join(ls); tierA.add(HY)
t=T[NB]; ls=t.split('\n'); i=[n for n,l in enumerate(ls) if l.startswith("- **Operator-level export liability (added 2026-11-17):**")]; assert len(i)==1
ls[i[0]]+=" **Qualified 2026-12-25:** SemiAnalysis, relayed by Wallstreetcn via Longbridge, estimates 25–50% of ~362,000 Nvidia GPUs at 13 Southeast Asian sites may come to the open market in Q1 2027, with related 1H27 quotes 15–30% below new builds; that supply would weaken rental pricing rather than support it. The figures are second-hand, no GPU generation or Nebius exposure is given, and the effect on Europe/US pricing is indirect [1×: longbridge.com] ("+W['02']+")."
T[NB]='\n'.join(ls); tierA.add(NB)
t=T[NE]; ls=t.split('\n'); i=[n for n,l in enumerate(ls) if l.startswith("- **Workers AI**: Serverless GPU inference")]; assert len(i)==1
ls[i[0]]+=" Splitting tokenisation and vision encoding out of prefill (TEPD, added 2026-12-25) cut p95 time to first token 51.9% (10.31s to 4.96s) and raised prompt tokens per second 24.2% on DeepSeek-V4.1-Flash-1214 in production on 9–10 Dec; traffic mix and fleet size varied between the two windows, and Cloudflare gives no cost or margin figure, so a gross-margin benefit is inference only [1×: blog.cloudflare.com] ("+W['06']+")."
T[NE]='\n'.join(ls); tierA.add(NE)
t=T[AN]; ls=t.split('\n'); i=[n for n,l in enumerate(ls) if l.startswith("| Ownership and float |")]; assert len(i)==1 and ls[i[0]].rstrip().endswith('|')
ls[i[0]]=ls[i[0]].rstrip()[:-1].rstrip()+". Each co-founder has one vote inside the firm holding the Class F share, so four of the seven can direct it on an ordinary proposal (Observer, 23 Dec: "+W['07']+") |"
i=[n for n,l in enumerate(ls) if l.startswith("- **Security becomes a vertical and regulation becomes a licence.**")]; assert len(i)==1
ls[i[0]]+=" Counter-evidence (added 2026-12-25): OSS Scanner, Anthropic's largest disclosed defensive programme by report count in this vault, is free, with ~$8.7M of estimated API usage covered by Anthropic and no paid tier disclosed; 85,077 reports and a 25% patch rate show capability and uptake, not revenue [1×: anthropic.com, self-published] ("+W['08']+")."
ls[i[0]]=ls[i[0]].replace("OSS Scanner, Anthropic's largest disclosed defensive programme by report count in this vault, is free","Anthropic's OSS Scanner is free")
T[AN]='\n'.join(ls); tierA.add(AN)
def after(f,start,new):
    ls=T[f].split('\n'); i=[n for n,l in enumerate(ls) if l.startswith(start)]; assert len(i)==1,(f,start,len(i)); ls[i[0]+1:i[0]+1]=new; T[f]='\n'.join(ls); tierA.add(f)
after(SD,"**Seven-year LTAs versus 2027 supply softening and two-way China policy risk (2026-12-24):**",["","**DDR5 chip spot joins the correction (2026-12-25):** TrendForce's 23 Dec survey puts DDR5 2Gx8 spot down 16% since early December, against the 4% early-December slip logged a day earlier, as sellers clear year-end inventory and buyers wait. Longer contracts and falling spot can coexist until renewals, so contract prints remain the test [web: trendforce.com, finance.biggo.com] ("+W['04']+")."])
after(SA,"**2027 mild oversupply pulled forward (2026-12-24):**",["","**Wafer spot decline slows (2026-12-25):** 512Gb TLC averaged $9.236 in TrendForce's 23 Dec survey, down 1.48% on the week. Sellers are holding firmer, but bids remain below what they accept and volume is weak, so this is an early sign of a floor, not a recovery [web: trendforce.com, finance.biggo.com] ("+W['04']+")."])
T[SN2]=sub(T[SN2],"\n## Investor heuristics\n","\n**Forced resale as a 1H27 supply risk (2026-12-25):** SemiAnalysis, relayed by Wallstreetcn via Longbridge, estimates that 25–50% of ~362,000 Nvidia GPUs at 13 Southeast Asian sites may reach the open market in Q1 2027 if remote-access controls take effect, with related quotes 15–30% below new builds. Export controls can therefore add rental supply as well as remove demand. The estimate is second-hand and regional [1×: longbridge.com] ("+W['02']+").\n\n## Investor heuristics\n",SN2); tierA.add(SN2)
after(MS,"- Amazon’s trailing free cash flow reached **negative $42.4B** at Q3",["- Man Group's 2027 outlook (added 2026-12-25) says expectations for hyperscaler capex 'appear to have peaked' and look biased to the downside, with guidance pointing to slightly negative collective free cash flow in 2026 and 2028 and a significant cash outlay in 2027. This is a view on expectations, and Man concedes an earlier peak call was wrong [1×: man.com] ("+W['09']+");"])
# --- related research + logs
def related(t,f,keys):
    a=re.search(r'^## Related Research.*$',t,re.M); assert a,f
    e=re.search(r'^## ',t[a.end():],re.M); end=a.end()+(e.start() if e else len(t)-a.end())
    seg=t[a.end():end]; new='\n'.join('- '+W[k]+' — '+ANN[k] for k in keys if W[k] not in seg)
    ls=seg.split('\n'); idx=[n for n,l in enumerate(ls) if l.startswith('- [[Research/2026-12-2')]
    if idx: ls.insert(idx[-1]+1,new)
    else:
        n=1 if len(ls)>1 and ls[0]=='' else 0
        while n<len(ls) and ls[n]=='': n+=1
        ls.insert(n,new)
    return t[:a.end()]+'\n'.join(ls)+t[end:]
def log(t,f,entries):
    a=re.search(r'^## Log[^\n]*\n',t,re.M); assert a,f
    rest=t[a.end():]; e=re.search(r'^## ',rest,re.M); body=rest[:e.start()] if e else rest; tail=rest[e.start():] if e else ''
    assert '### '+D not in body,(f,'has today')
    ds=re.findall(r'^### (\d{4}-\d\d-\d\d)',body,re.M); blk='### '+D+'\n'+'\n'.join(entries)+'\n'
    if not ds or ds[0]>=ds[-1]: body=blk+'\n'+body.lstrip('\n')
    else: body=body.rstrip('\n')+'\n\n'+blk+('\n' if tail else '')
    return t[:a.end()]+body+tail
for f,es in LOG.items():
    T[f]=related(T[f],f,[k for k,_ in es])
    T[f]=log(T[f],f,['- '+W[k]+': '+x+' — conviction unchanged ('+conv[f]+').' for k,x in es])
    m=re.search(r'^conviction:\s*(\S+)',orig[f],re.M); assert m and m.group(1).strip('"')==conv[f],(f,m)
    assert re.findall(r'^(?:conviction|status):.*$',T[f],re.M)==re.findall(r'^(?:conviction|status):.*$',orig[f],re.M)
for f,es in SLOG.items():
    T[f]=related(T[f],f,[k for k,_ in es]); T[f]=log(T[f],f,['- '+W[k]+': '+x+'.' for k,x in es])
prop={k:[] for k in R}
for f,es in LOG.items():
    tk=os.path.basename(f).split(' - ')[0]
    for k,_ in es: prop[k].append("'"+tk+"'" if tk[0].isdigit() else tk)
N={}
for k in R:
    p='Research/'+D+' - '+R[k]+'.md'; x=open(p,encoding='utf-8').read(); assert 'propagated_to:' not in x
    N[p]=re.sub(r'^(source_type: .*)$',lambda m:m.group(1)+'\npropagated_to: ['+', '.join(prop[k])+']',x,count=1,flags=re.M); assert N[p]!=x
# --- hot
now=datetime.datetime.now(); batch='sync-'+D+'-'+now.strftime('%H%M%S')
h=open('_hot.md',encoding='utf-8').read(); h0=h
h=sub(h,'date: 2026-12-24\n','date: '+D+'\n','hot'); h=sub(h,'# Hot Cache — 2026-12-24','# Hot Cache — '+D,'hot')
def section(h,name):
    a=re.search(r'^## '+name+r'\n',h,re.M); e=re.search(r'^## ',h[a.end():],re.M); return a.end(),a.end()+e.start()
a,b=section(h,'Active Research Thread'); ls=[l for l in h[a:b].split('\n') if l]
assert ls[0].startswith('2026-12-24:')
prev='*Previous 2026-12-24:*'+ls[0][len('2026-12-24:'):]
olds=ls[1:]; olds=olds[:-1] if len(olds)>=5 else olds
top=D+": Daily Intel sync of 9 notes across 12 theses — Trump says he will sign the chip export bill; US–China truce to 10 July; DDR5 spot −16% in December; SK hynix's $10B outside fund; Southeast Asian GPU resale risk for NBIS; NET serving efficiency; ANT voting control and free OSS Scanner. No conviction or status change."
h=h[:a]+'\n'+'\n'.join([top,prev]+olds)+'\n\n'+h[b:]
a,b=section(h,'Latest Sync')
lat=["- **000660**: signing now stated intent, truce extended, DDR5 spot −16%, $10B outside fund — Risks — unchanged (low)",
"- **NBIS**: forced Southeast Asian GPU resale could weaken 1H27 rental quotes (second-hand) — Risks — unchanged (medium)",
"- **NET**: TEPD cut p95 first-token time 51.9%; no margin data — Business Model — unchanged (medium)",
"- **ANT**: Class F control mechanics; OSS Scanner is free, not revenue — Key Metrics, Bull Case — unchanged (medium)",
"- **PANW / MRVL**: Log-only read-across — unchanged (medium)",
"- **Non-held (NVDA, AMAT, LRCX, KLA, MU, SNDK)**: Log-only — unchanged",
"- **Sectors** (6: 3 Tier A, 3 Tier B) & **Macro** (2: 1 Tier A, 1 Tier B) updated; batch "+'\x60'+batch+'\x60'+"."]
h=h[:a]+'\n'+'\n'.join(lat)+'\n\n'+h[b:]
a,b=section(h,'Sync Archive'); ls=[l for l in h[a:b].split('\n') if l.startswith('- ')]
arc=["- 2026-12-24 17:01 (sync-2026-12-24-170154): Daily Intel sync of 10 notes across 13 theses — 7-yr memory LTAs vs TrendForce 2027, S.6088/MOFCOM, CRWV backstop halt, Nebius Israel deal, MRVL–LITE votes, Terra, Opus 5.6 — all unchanged; 9 sectors, 2 macros."]+ls[:1]
h=h[:a]+'\n<!-- '+D+' ('+batch+'): hot-md-contract steps 1-2 applied (dropped oldest Sync Archive entry and oldest *Previous*); soft cap still exceeded, under 10k hard cap. -->\n\n'+'\n'.join(arc)+'\n\n'+h[b:]
wc=len(h.split()); print('hot words',len(h0.split()),'->',wc); assert wc<10000
print('tierA',len(tierA),'props',prop)
if DRY:
    import difflib
    for f in files:
        d=[l for l in difflib.unified_diff(orig[f].split('\n'),T[f].split('\n'),n=0,lineterm='') if l[:1] in '+-@']
        print('##',f,'+%d -%d'%(sum(l[0]=='+' for l in d)-1,sum(l[0]=='-' for l in d)-1),[l for l in d if l[0]=='@'])
    sys.exit()
r=subprocess.run(L+['acquire','--scope','vault-wide','--skill','/sync','--minutes','10'],capture_output=True,text=True); print(r.stdout,r.stderr)
if r.returncode: sys.exit(1)
tok=r.stdout.strip().split('|')[-1]
import glob
try:
    if glob.glob('.rename_incomplete.*'): raise SystemExit('rename marker')
    def ver(): subprocess.run(L+['verify','--token',tok],check=True,capture_output=True)
    ver()
    for f in files: assert open(f,encoding='utf-8').read()==orig[f],('changed',f)
    assert open('_hot.md',encoding='utf-8').read()==h0
    man='_Archive/Snapshots/_sync-manifest ('+batch+').md'
    fm=lambda s,c:'---\ntype: sync-manifest\nbatch: '+batch+'\nmode: default\nstatus: '+s+'\ndate: '+D+'\n'+c+'---\n\n# Sync Batch Manifest ('+s+')\n\n'
    open(man,'w').write(fm('in-progress','')+'_populated on completion_\n')
    ta=[f for f in files if f in tierA]
    q=subprocess.run([H,'.claude/skills/_shared/snapshot.py','--trigger','sync','--label','pre-'+batch.replace('sync-','sync ',1),'--batch',batch]+ta,capture_output=True,text=True); print(q.stdout[-1500:],q.stderr); q.check_returncode()
    ver()
    for f in files: open(f,'w',encoding='utf-8').write(T[f])
    for p in N: open(p,'w',encoding='utf-8').write(N[p])
    open('_hot.md','w',encoding='utf-8').write(h)
    n=lambda f:f[:-3]; sl=lambda f:'- [['+n(f)+']]'+(' → [[_Archive/Snapshots/'+os.path.basename(n(f))+' (pre-'+batch.replace('sync-','sync ',1)+')]]' if f in tierA else ' (Related Research + Log)')
    th=list(LOG); se=[f for f in SLOG if f.startswith('Sectors')]; ma=[f for f in SLOG if f.startswith('Macro')]
    bd='## Theses with snapshots taken (Tier A)\n'+'\n'.join(sl(f) for f in th if f in tierA)+'\n\n## Theses with Log-only appends (Tier B)\n'+'\n'.join(sl(f) for f in th if f not in tierA)+'\n\n## Sector notes touched\n'+'\n'.join(map(sl,se))+'\n\n## Macro notes touched\n'+'\n'.join(map(sl,ma))+'\n\n## Source research notes processed\n'+'\n'.join('- '+W[k] for k in R)+'\n'
    open(man,'w').write(fm('completed','completed_date: '+D+'\n')+bd)
    subprocess.run(['touch','.last_sync'],check=True)
    print('SYNC OK',batch)
finally:
    z=subprocess.run(L+['release','--token',tok],capture_output=True,text=True); print('REL',z.stdout)
