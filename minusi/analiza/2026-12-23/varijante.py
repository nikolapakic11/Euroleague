"""23.12: sve varijante plana i nasumični rasporedi na stvarnim ishodima."""
import json,math,subprocess,statistics,importlib.util,io,contextlib,sys
spec=importlib.util.spec_from_file_location('v','minusi/analiza/2026-12-23/vece.py'); v=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(v)
B={7:.11,8:.16,9:.21,10:.26}
def oceni(f):
    T=json.load(open(f))['tickets']; c=0; vr=0; ul=0; mis=[]; pov=0
    for t in T:
        ul+=t['stake']; r=[(l,v.ish(l['p'],l['s'],l['l'])[0]) for l in t['legs']]; val=[(l,o) for l,o in r if o is not None]; m=[l for l,o in val if not o]; mis.append(len(m))
        if not m: vr+=t['stake']*math.prod(l['u'] for l,_ in val)*(1+B.get(len(val),0)); c+=1
        elif len(m)==1 and len(val)>=7:
            po=math.prod(l['u'] for l,o in val if o); mu=5 if len(t['legs'])>=9 else (1 if po<50 else 2 if po<70 else 3 if po<99 else 5); vr+=min(500,mu*t['stake']); pov+=1
    return dict(tik=len(T),ul=ul,cistih=c,pov=pov,neto=round(vr-ul),min_mis=min(mis))
F=[('odigrano 60 (5.000)','minusi/planovi/plan_admiral_60_23dec.txt'),('40 staro (3.500)','minusi/planovi/plan_admiral_40_23dec.txt'),
   ('40 po vrednosti (3.500)','minusi/planovi/plan_admiral_40_23dec_novo.txt'),('40 sa (b) (3.500)','minusi/planovi/plan_admiral_40_23dec_b.txt'),
   ('50 sa (b) (4.400)','minusi/planovi/plan_admiral_50_23dec_b.txt'),('70 staro (6.000)','minusi/planovi/plan_admiral_70_23dec.txt')]
for n,f in F:
    r=oceni(f); print(f"{n:26s} čistih {r['cistih']} povraćaja {r['pov']:2d} neto {r['neto']:+7,d}")
for naziv,args in (('60, isti sastav, druga semena','--osmice 40 --desetke 20 --b 0.53 --kapa-igrac 0.16 --slab-kapa --slabih 3'),('40, isti sastav, druga semena','--osmice 30 --desetke 10 --b 0.53 --kapa-igrac 0.17')):
    R=[]
    for s in range(1,21):
        p=subprocess.run(f'python3 -I minusi/optimizer/sastav_v.py --sel /tmp/r19d2/sel_sve.json {args} --van "frank ntilikina" --seme {s} --izlaz /tmp/r19d2/alt.txt',shell=True,capture_output=True,text=True)
        if p.returncode==0: R.append(oceni('/tmp/r19d2/alt.txt'))
    ok=[r for r in R]; dob=[r for r in ok if r['cistih']>0]
    print(f"{naziv:30s} rasporeda {len(ok)} | sa bar jednim čistim {len(dob)} | čistih ukupno {sum(r['cistih'] for r in ok)} | neto prosek {statistics.mean(r['neto'] for r in ok):+,.0f} | medijana {statistics.median(r['neto'] for r in ok):+,.0f}")
