import json,collections,math
exec(open('/tmp/analiza03base.py').read().split('# 1)')[0])
raw=open(E+'/baza/ponude/admiral/2026-12-03_opseg_poena.txt').read().strip().split(';')
rows=[]
for r in raw:
    ime,vr,op=r.split('|'); b=box(ime)
    for o in op.split(','):
        rr,k=o.split(':'); lo,hi=map(int,rr.split('-'))
        if not b or b['min']==0: continue
        rows.append((ime,rr,float(k),lo<=b['P']<=hi,b['P']))
hit=sum(r[3] for r in rows); ev=sum((r[2] if r[3] else 0)-1 for r in rows)
print('CELA PONUDA OPSEGA: %d opsega, prošlo %d (%.0f%%), ravnomerno %+.1f jed'%(len(rows),hit,100*hit/len(rows),ev))
P=json.load(open(E+'/minusi/arhiva/kola/r15d1/opseg_pool.json')); ours={(x['p'],x['r']) for x in P}
O=[r for r in rows if (r[0],r[1]) in ours]; h=sum(r[3] for r in O); e=sum((r[2] if r[3] else 0)-1 for r in O)
print('NAŠ BAZEN OPSEGA: %d, prošlo %d (%.0f%%), ravnomerno %+.1f jed'%(len(O),h,100*h/len(O),e))
print('  prošli:',[(r[0].split()[-1],r[1],r[2],r[4]) for r in O if r[3]])
T=json.load(open(E+'/minusi/planovi/plan_admiral_opseg_15_03dec.txt'))['tickets']
res={(r[0],r[1]):r[3] for r in rows}
iu=collections.Counter((l['p'],l['r']) for t in T for l in t['legs'])
print('PO MESTIMA: prošlo %d/%d'%(sum(c for k,c in iu.items() if res.get(k)),sum(iu.values())))
mc=collections.Counter(sum(1 for l in t['legs'] if not res.get((l['p'],l['r']),False)) for t in T)
print('TIKETI OPSEGA promašaji:',dict(sorted(mc.items())))
# ispod/iznad granice
pool={(x['p'],x['r']):x for x in P}
by=collections.defaultdict(lambda:[0,0])
for r in O:
    x=pool[(r[0],r[1])]; hi=int(r[1].split('-')[1]); k='ispod granice' if hi<float(x['l'].split('-')[0])+99 and hi<=13 else 'ostalo'
