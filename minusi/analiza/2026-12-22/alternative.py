import sys,json,math,subprocess,statistics
sys.path.insert(0,'minusi/analiza/2026-12-22'); 
import importlib.util
spec=importlib.util.spec_from_file_location('v','minusi/analiza/2026-12-22/vece.py')
import io,contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
B={7:.11,8:.16,9:.21,10:.26}
def oceni(f):
    T=json.load(open(f))['tickets']; c=0; vr=0; ul=0; mis=[]
    for t in T:
        ul+=t['stake']; r=[(l,v.ish(l['p'],l['s'],l['l'])[0]) for l in t['legs']]; val=[(l,o) for l,o in r if o is not None]; m=[l for l,o in val if not o]; mis.append(len(m))
        if not m: vr+=t['stake']*math.prod(l['u'] for l,_ in val)*(1+B.get(len(val),0)); c+=1
        elif len(m)==1 and len(val)>=7:
            po=math.prod(l['u'] for l,o in val if o); mu=5 if len(t['legs'])>=9 else (1 if po<50 else 2 if po<70 else 3 if po<96 else 5); vr+=min(500,mu*t['stake'])
    return c,vr-ul,min(mis)
for naziv,arg in (('naš (b=0.52)','--b 0.52'),('jači bazen b=0.55','--b 0.55 --kapa-igrac 0.25'),('samo A sloj (a=0.56,b=0.56)','--a 0.56 --b 0.56 --kapa-igrac 0.35')):
    R=[]
    for s in range(1,11):
        p=subprocess.run(f"python3 -I minusi/arhiva/kola/r19d1/sastav.py --sel /tmp/r19d1/sel_b_mz.json --osmice 30 --desetke 10 --kapa-igrac 0.17 --po-utakmici-10 3 {arg} --seme {s} --izlaz /tmp/r19d1/alt.txt",shell=True,capture_output=True,text=True)
        if p.returncode: R.append(None); continue
        R.append(oceni('/tmp/r19d1/alt.txt'))
    ok=[r for r in R if r]
    print(naziv, 'uspelo',len(ok),'/10', 'čistih',sum(r[0] for r in ok),'neto prosek',round(statistics.mean(r[1] for r in ok)) if ok else None,'najmanje promašaja na tiketu',min(r[2] for r in ok) if ok else None)
