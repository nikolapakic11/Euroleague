"""Koje utakmice dana imaju visok očekivani zbir poena (pravilo od 31.12.2026, Nikola se složio).
Izvor zbira: Admiralov glavni zbir utakmice iz --totali (JSON {"IST-BAR": 171.5, ...}, čuva se u baza/ponude/admiral_totali/<datum>.json);
gde ga nema, naša procena iz ranijih utakmica sezone (slabija: korelacija sa stvarnim zbirom oko 0,24).
Visoke = najviše trećina utakmica dana (najmanje 1), samo ako je zbir bar --iznad poena iznad medijane dana, i samo u danu sa
bar 5 utakmica (sa 4 utakmice osmica već mora da ima po 2 iz svake, pa pravilo ne može da se primeni).
Ispis: tabela i red za sastav_v.py (--visoke "...").
    python3 -I minusi/optimizer/visoke.py --dan 2027-01-07 [--totali baza/ponude/admiral_totali/2027-01-07.json]
"""
import json, os, argparse, collections, statistics, sys
KOREN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def igre():
    G = json.load(open(os.path.join(KOREN, 'baza/games.json'))); G = G['data'] if isinstance(G, dict) and 'data' in G else G
    sve = {}; odigrane = {}
    for x in G:
        kod = x['gameCode']; sve[kod] = (x['date'][:10], x['local']['club']['code'], x['road']['club']['code'])
        f = os.path.join(KOREN, f'baza/zapisnici/{kod}.json')
        if os.path.exists(f):
            d = json.load(open(f))
            if not d.get('Live'):
                pts = [t['totr']['Points'] for t in d['Stats']]; odigrane[kod] = (x['date'][:10], sve[kod][1], sve[kod][2], pts[0], pts[1])
    return sve, odigrane

def procena(dan, h, a, odigrane):
    S = collections.defaultdict(list); Al = collections.defaultdict(list)
    for d2, h2, a2, ph, pa in odigrane.values():
        if d2 >= dan: continue
        S[h2].append(ph); Al[h2].append(pa); S[a2].append(pa); Al[a2].append(ph)
    if len(S[h]) < 4 or len(S[a]) < 4: return None
    liga = sum(sum(v) for v in S.values()) / sum(len(v) for v in S.values()); m = lambda L: sum(L) / len(L)
    return m(S[h]) * m(Al[a]) / liga + m(S[a]) * m(Al[h]) / liga

def visoke(dan, totali=None, iznad=4.0, odigrane=None, sve=None, stvarni=False):
    if sve is None: sve, odigrane = igre()
    R = []
    for kod, (d, h, a) in sve.items():
        if d != dan: continue
        g = f'{h}-{a}'
        if stvarni and kod in odigrane: z, izv = odigrane[kod][3] + odigrane[kod][4], 'stvarni'
        elif totali and g in totali: z, izv = float(totali[g]), 'Admiral'
        else: z, izv = procena(dan, h, a, odigrane), 'naša procena'
        R.append((g, z, izv))
    Z = [z for _, z, _ in R if z is not None]
    if len(R) < 5 or not Z: return R, []
    med = statistics.median(Z); n = max(1, len(R) // 3)
    V = [g for g, z, _ in sorted(R, key=lambda r: -(r[1] or 0))[:n] if z is not None and z >= med + iznad]
    return R, V

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dan', required=True); ap.add_argument('--totali'); ap.add_argument('--iznad', type=float, default=4.0)
    A = ap.parse_args()
    T = json.load(open(A.totali)) if A.totali and os.path.exists(A.totali) else None
    R, V = visoke(A.dan, T, A.iznad)
    if not R: sys.exit(f'nema utakmica za {A.dan}')
    for g, z, izv in sorted(R, key=lambda r: -(r[1] or 0)): print(f"  {g:9s} {z if z is None else round(z, 1)!s:>6} ({izv}){'  ← visoka' if g in V else ''}")
    print(f'--visoke "{",".join(V)}"')
