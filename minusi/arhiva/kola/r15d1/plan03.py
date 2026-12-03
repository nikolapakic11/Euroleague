"""Pravi fajl za pomoćnik (v3) iz plana optg7 i proverava pravila. Upotreba: python3 plan03.py <sel> <plan> <ponuda> <izlaz>"""
import json,sys,collections
sel,plan,ponuda,izlaz=sys.argv[1:5]
P=json.load(open(sel)); T=json.load(open(plan))['tk']; A=json.load(open(ponuda))['picks']
code={(x['p'],x['s']):x for x in A}
STAKE={8:100,10:50,12:50}; GC={8:2,10:2,12:3}
FT={'Real Madrid','Barcelona','Baskonia','Fenerbahce','Crvena Zvezda'}
tickets=[]; err=[]
for n,t in enumerate(T,1):
    L=len(t); g=collections.Counter(P[i]['g'] for i in t); tm=collections.Counter(P[i]['t'] for i in t)
    pl=[P[i]['p'] for i in t]; us=[P[i]['u'] for i in t]
    if len(set(pl))!=L: err.append((n,'isti igrač dvaput'))
    if max(g.values())>GC[L]: err.append((n,'utakmica',g))
    if L==12 and sum(1 for v in g.values() if v>=3)>2: err.append((n,'12: više od 2 utakmice sa 3'))
    if max(tm.values())>2: err.append((n,'tim',tm))
    low=[u for u in us if u<1.65]
    if min(us)<1.60 or len(low)>1 or (low and min(u for u in us if u>=1.65)<1.75): err.append((n,'kvote',sorted(us)))
    legs=[]
    for i in t:
        o=code.get((P[i]['p'],P[i]['s']))
        if not o or o['l']!=P[i]['l'] or o['u']!=P[i]['u']: err.append((n,'ponuda se ne slaže',P[i]['p'],P[i]['s'])); continue
        legs.append({"c":o['c'],"p":o['p'],"t":o['t'],"s":o['s'],"l":o['l'],"u":o['u']})
    tickets.append({"stake":STAKE[L],"legs":legs})
sig=collections.Counter(tuple(sorted(t)) for t in T)
if max(sig.values())>1: err.append(('dupli tiketi',))
out={"v":1,"round":15,"tickets":tickets}
json.dump(out,open(izlaz,'w'),ensure_ascii=False,separators=(',',':'))
N=len(T); ic=collections.Counter((P[i]['p'],P[i]['s']) for t in T for i in t); pc=collections.Counter(P[i]['p'] for t in T for i in t)
print('tiketa',N,'| po dužini',dict(collections.Counter(len(t) for t in T)),'| ulog',sum(x['stake'] for x in tickets),'| greške',err or 'nema')
print('stavki',len(ic),'igrača',len(pc),'| najviše stavka',max(ic.values()),f'({max(ic.values())/N:.0%})','igrač',max(pc.values()),f'({max(pc.values())/N:.0%})')
mix={(x['p'],x['s']):x['mix'] for x in P}; filt={(x['p'],x['s']):x.get('filt') for x in P}
print('slabe (<0,54) najviše',max([v for k,v in ic.items() if mix[k]<.54] or [0]),'| dopuna iz filtriranih najviše',max([v for k,v in ic.items() if filt[k]] or [0]))
print('raspodela igrača (broj tiketa: igrača)',sorted(collections.Counter(pc.values()).items()))
pr=[__import__('math').prod(P[i]['u'] for i in t) for t in T]
for L in (8,10,12):
    v=sorted(p for t,p in zip(T,pr) if len(t)==L); print(f'  {L}: kvota od {v[0]:.0f} do {v[-1]:.0f}, medijana {v[len(v)//2]:.0f}')
gu=collections.Counter(P[i]['g'] for t in T for i in t); print('mesta po utakmici',dict(gu))
