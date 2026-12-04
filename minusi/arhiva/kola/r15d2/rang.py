"""Rang stavki 4.12. po novim pravilima (4.12.2026): bez skokova, kvota ≥1,61, mix = (pr + 1 - pm)/2;
kalibrisana verovatnoća iz provere modela: logit p = 0,071 + 0,83·logit(tržište) + 0,41·(logit(mix) - logit(tržište))."""
import json,math,sys
D='minusi/arhiva/kola/r15d2'
lg=lambda p: math.log(p/(1-p)); sg=lambda z: 1/(1+math.exp(-z))
S=json.load(open(f'{D}/'+(sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('-') else 'sel_sve.json')))
pool={(x['p'],x['s']):x for x in json.load(open(f'{D}/pool.json'))['pool']} if isinstance(json.load(open(f'{D}/pool.json')),dict) else {}
out=[]
for x in S:
    if x['u']<1.61: continue
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    pc=sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
    z=dict(x); z['mix']=round(m,4); z['pcal']=round(pc,4); out.append(z)
out.sort(key=lambda z:-z['mix'])
json.dump(out,open(f'{D}/'+('rang_b.json' if len(sys.argv)>1 and sys.argv[1]=='sel_sve_b.json' else 'rang.json'),'w'),ensure_ascii=False)
if '-v' in sys.argv:
    for i,z in enumerate(out,1):
        if z['s']=='S' and '-s' not in sys.argv: continue
        cur=(pool.get((z['p'],z['s'])) or {}).get('cur','')
        print(f"{i:3d} {z['g']:8} {z['p']:24} {z['s']} u{z['l']:<5} @{z['u']:<5} trž {z['fair']:.3f} mix {z['mix']:.3f} kal {z['pcal']:.3f} | {cur[:40]} | {str(z.get('role',''))[:60]}")
