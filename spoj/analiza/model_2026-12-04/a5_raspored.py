"""A5: pošten test rasporeda - nasumično raspoređene iste noge, ali bez istog igrača dvaput na tiketu."""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
T,st=D2(); rnd=random.Random(11)
def rasporedi(plac,sizes):
    # plac: lista (igrač, ishod); popunjava tikete redom nasumično, bez istog igrača na tiketu (ponavlja do uspeha)
    for _ in range(200):
        P=plac[:]; rnd.shuffle(P); tk=[[] for _ in sizes]; ok=True
        # dodela: svaki komad ide na nasumičan tiket koji ima mesta i nema tog igrača
        order=sorted(range(len(sizes)),key=lambda i:rnd.random())
        for pl,r in P:
            cand=[i for i in order if len(tk[i])<sizes[i] and all(x[0]!=pl for x in tk[i])]
            if not cand: ok=False; break
            i=rnd.choice(cand); tk[i].append((pl,r))
        if ok: return tk
    return None
tot=collections.Counter()
print('dan: tiketa | čistih stvarno / nasumično bez duplikata / nasumično sa duplikatima | sa 1 promašajem isto')
for d in sorted({t['date'] for t in T if t['date']>='2026-10-27'}):
    X=[t for t in T if t['date']==d]
    if len(X)<20: continue
    plac=[(l['p'],l['res']) for t in X for l in t['legs']]; sizes=[len(t['legs']) for t in X]
    ms=[sum(1 for l in t['legs'] if l['res']==0) for t in X]
    a0=a1=b0=b1=0; N=60; n=0
    for _ in range(N):
        tk=rasporedi(plac,sizes)
        if tk is None: continue
        n+=1; m=[sum(1 for x in t if x[1]==0) for t in tk]; a0+=m.count(0); a1+=m.count(1)
        P=[r for _,r in plac]; rnd.shuffle(P); pos=0
        for s in sizes:
            mm=sum(1 for r in P[pos:pos+s] if r==0); pos+=s; b0+=mm==0; b1+=mm==1
    print(f"  {d}: {len(X):3d} | {ms.count(0)} / {a0/max(n,1):.2f} / {b0/N:.2f} | {ms.count(1)} / {a1/max(n,1):.1f} / {b1/N:.1f}")
    tot['s0']+=ms.count(0); tot['a0']+=a0/max(n,1); tot['b0']+=b0/N; tot['s1']+=ms.count(1); tot['a1']+=a1/max(n,1); tot['b1']+=b1/N
print(f"UKUPNO: čistih {tot['s0']} / {tot['a0']:.1f} / {tot['b0']:.1f} | sa 1 promašajem {tot['s1']} / {tot['a1']:.1f} / {tot['b1']:.1f}")
