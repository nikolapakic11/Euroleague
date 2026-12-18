import json,math,collections,sys
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
def pc(x):
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    return sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
S={(x['p'],x['s'],x['l']):x for x in json.load(open('/tmp/r18d2/sel_sve.json'))}
T=json.load(open(sys.argv[1]))['tickets']
k=lambda l:(l['p'],l['s'],l['l'])
P=lambda l: (S[k(l)]['fair']+0.05) if l['s']=='S' else pc(S[k(l)])
pr=[math.prod(P(l) for l in t['legs']) for t in T]
ci=collections.Counter(k(l) for t in T for l in t['legs']); cp=collections.Counter(l['p'] for t in T for l in t['legs'])
cg=[max(collections.Counter(S[k(l)]['g'] for l in t['legs']).values()) for t in T]
ov=[len({k(l) for l in a['legs']}&{k(l) for l in b['legs']}) for i,a in enumerate(T) for b in T[i+1:]]
B={8:.16,10:.26}
ev=sum(t['stake']*math.prod(P(l)*l['u'] for l in t['legs'])*(1+B[len(t['legs'])]) for t in T)
kv=[round(math.prod(l['u'] for l in t['legs'])) for t in T]
print(f"  tiketa {len(T)} ulog {sum(t['stake'] for t in T):.0f} | stavki {len(ci)}, igrača {len(cp)} | stavka najviše {ci.most_common(1)[0][1]} ({ci.most_common(1)[0][1]/len(T):.0%}), igrač najviše {cp.most_common(1)[0][1]} ({cp.most_common(1)[0][0]}) | očekivano čistih {sum(pr):.2f}, bar jedan {1-math.prod(1-p for p in pr):.0%} | parovi dele prosek {sum(ov)/len(ov):.2f} max {max(ov)} | 3+ iz iste utakmice na {sum(c>=3 for c in cg)} tiketa | kvote {min(kv)}-{max(kv)} | model isplata {ev:.0f}")
