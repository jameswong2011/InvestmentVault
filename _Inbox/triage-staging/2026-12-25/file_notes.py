import json,subprocess,sys,os,shutil,glob,re
V="/Users/alexcohen/InvestmentVault";S="/Users/alexcohen/InvestmentVault/_Inbox/triage-staging/2026-12-25";os.chdir(V)
L=['python3','.claude/skills/_shared/vault_lock.py']
r=subprocess.run(L+['acquire','--scope','vault-wide','--skill','/ingest','--minutes','15'],capture_output=True,text=True)
print('ACQ',r.returncode,r.stdout,r.stderr)
if r.returncode: sys.exit(1)
tok=r.stdout.strip().split('|')[-1]
try:
  srcs={}
  for f in glob.glob('Research/*.md'):
    for i,l in enumerate(open(f,errors='ignore')):
      if l.startswith('source:'): srcs[l[7:].strip().strip('\'"')]=f; break
      if i>25: break
  for x in json.load(open(S+'/manifest.json')):
    v=subprocess.run(L+['verify','--token',tok],capture_output=True,text=True)
    if v.returncode: print('LOCK CHECK FAILED',v.stdout,v.stderr); break
    dst='Research/'+x['file']
    if x['url'] in srcs or os.path.exists(dst): print(x['n'],'DUP',srcs.get(x['url'])); continue
    shutil.copyfile(S+'/'+x['n']+'.md',dst)
    q=subprocess.run(['python3','.claude/skills/ingest/verify_note.py',dst,'--mode','url','--source-type',x['type'],'--source-words',str(x['sw']),'--url',x['url']],capture_output=True,text=True)
    if q.returncode: os.remove(dst); print(x['n'],'REMOVED',q.stdout); continue
    print(x['n'],'FILED PASS',re.search(r'body_words:\s*(\d+)',q.stdout).group(1),x['sw'],dst)
finally:
  z=subprocess.run(L+['release','--token',tok],capture_output=True,text=True); print('REL',z.returncode,z.stdout,z.stderr)
