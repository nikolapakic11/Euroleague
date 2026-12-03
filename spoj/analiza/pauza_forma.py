import json,os,glob,collections,datetime as dt,statistics as stt,sys
def mn(m):
    if not m or m in ('DNP',): return 0.0
    a=str(m).split(':'); 
    try: return int(a[0])+int(a[1])/60
    except: return 0.0
RES=collections.defaultdict(lambda: collections.defaultdict(list))
for S in ('E2023','E2024','E2025'):
    gl=json.load(open(f'/tmp/hist/g_{S}.json')); gl=gl.get('data',gl) if isinstance(gl,dict) else gl
    rs={x['gameCode']:x for x in gl if x.get('played') and x['phaseType']['code']=='RS'}
    # datumi kola
    rd=collections.defaultdict(list)
    for x in rs.values(): rd[x['round']].append(dt.datetime.fromisoformat(x['date'][:19]))
    med={r:sorted(v)[len(v)//2] for r,v in rd.items()}
    rounds=sorted(med)
    posle=set()
    for a,b in zip(rounds,rounds[1:]):
        if (med[b]-med[a]).days>=9: posle.add(b)
    print(S,'kola posle pauze (razmak ≥9 dana):',sorted(posle),file=sys.stderr)
    logs=collections.defaultdict(list)
    n=0
    for code,x in rs.items():
        f=f'/tmp/hist/{S}/bs_{code}.json'
        if not os.path.exists(f) or os.path.getsize(f)<500: continue
        try: d=json.load(open(f))
        except: continue
        n+=1
        for t in d['Stats']:
            for p in t['PlayersStats']:
                m=mn(p['Minutes'])
                logs[p['Player_ID'].strip()].append((x['round'],x['date'],m,p['Points'],p['TotalRebounds'],p['Assistances']))
    print(S,'utakmica učitano',n,file=sys.stderr)
    for pid,L in logs.items():
        L.sort(key=lambda z:z[1])
        played=[z for z in L if z[2]>0]
        for i,z in enumerate(played):
            prev=played[:i]
            if len(prev)<6 or z[2]<10: continue
            last5=prev[-5:]
            grp='posle pauze' if z[0] in posle else 'obično'
            for j,st in ((3,'P'),(4,'S'),(5,'A')):
                sa=stt.mean(p[j] for p in prev); l5=stt.mean(p[j] for p in last5)
                act=z[j]
                R=RES[(grp,st)]
                R['ae_sez'].append(abs(act-sa)); R['ae_l5'].append(abs(act-l5)); R['ae_mix'].append(abs(act-(0.6*sa+0.4*l5)))
                R['ispod_sez'].append(act<sa); R['ispod_l5'].append(act<l5); R['razl'].append(act-sa)
                # da li je forma (l5-sa) pogodila smer
                if abs(l5-sa)>=0.15*max(sa,1): R['forma_smer'].append((act-sa)*(l5-sa)>0)
            R=RES[(grp,'min')]; R['razl'].append(z[2]-stt.mean(p[2] for p in prev))
for grp in ('obično','posle pauze'):
    for st in ('P','S','A'):
        R=RES[(grp,st)]; n=len(R['ae_sez'])
        print(f"{grp:12} {st}: n={n:5} | greška: prosek sezone {stt.mean(R['ae_sez']):.2f}, poslednjih 5 {stt.mean(R['ae_l5']):.2f}, mešano {stt.mean(R['ae_mix']):.2f} | ispod proseka sezone {100*stt.mean(R['ispod_sez']):.1f}% | prosečno odstupanje {stt.mean(R['razl']):+.2f} | forma pogodila smer {100*stt.mean(R['forma_smer']):.1f}% (n={len(R['forma_smer'])})")
    R=RES[(grp,'min')]; print(f"{grp:12} minuti: odstupanje od proseka {stt.mean(R['razl']):+.2f} (n={len(R['razl'])})")
