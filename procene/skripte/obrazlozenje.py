"""Obrazloženja predloga ljudskim jezikom: zašto očekujemo to što očekujemo, bez procenata i računice.

Za igrača, stavku i granicu skuplja razloge iz statistike (procene/podaci/statistika.json), table (minuti, sastav,
odsutni), izveštaja o povredama i domaćih utakmica, i za svaki razlog zna na koju stranu gura (preko ili ispod).
  razlozi(...)  -> lista dict(p=važnost, d=+1 preko / -1 ispod, t=rečenica, kr=kratko, za zaključak)
  analiza(...)  -> rečenice u prilog strani (prva je zaključak: zašto je granica iznad ili ispod onoga što očekujemo),
                   a sa protiv>0 i rečenice koje govore protiv
Koriste ga predlozi.py (kartice predloga i kartica Igrači).
"""
import datetime as dt, math, os, re
from zajedno import PROCENE, ucitaj, nk

IME = {'MAD': 'Real', 'BAR': 'Barselona', 'BAS': 'Baskonija', 'BES': 'Bešiktaš', 'DUB': 'Dubai', 'HTA': 'Hapoel', 'IST': 'Efes',
       'MIL': 'Milano', 'MUN': 'Bajern', 'OLY': 'Olimpijakos', 'PAM': 'Valensija', 'PAN': 'Panatinaikos', 'PAR': 'Partizan',
       'PRS': 'Pariz', 'RED': 'Zvezda', 'TEL': 'Makabi', 'ULK': 'Fenerbahče', 'VIR': 'Virtus', 'ZAL': 'Žalgiris', 'ASV': 'Asvel'}
GEN = {'MAD': 'Reala', 'BAR': 'Barselone', 'BAS': 'Baskonije', 'BES': 'Bešiktaša', 'DUB': 'Dubaija', 'HTA': 'Hapoela', 'IST': 'Efesa',
       'MIL': 'Milana', 'MUN': 'Bajerna', 'OLY': 'Olimpijakosa', 'PAM': 'Valensije', 'PAN': 'Panatinaikosa', 'PAR': 'Partizana',
       'PRS': 'Pariza', 'RED': 'Zvezde', 'TEL': 'Makabija', 'ULK': 'Fenerbahčea', 'VIR': 'Virtusa', 'ZAL': 'Žalgirisa', 'ASV': 'Asvela'}
POZ_NOM = {'G': 'bekovi', 'F': 'krila', 'C': 'centri'}
POZ_AK = {'G': 'bekove', 'F': 'krila', 'C': 'centre'}
POZ_JED = {'G': 'bek', 'F': 'krilo', 'C': 'centar'}
BROJ = ['nula', 'jedan', 'dva', 'tri', 'četiri', 'pet', 'šest', 'sedam', 'osam', 'devet', 'deset']


def ime(kod):
    return IME.get(kod, kod)


def gen(kod):
    return GEN.get(kod, kod)


def broj(n, s=None):
    """Broj rečima do deset (ženski rod za asistencije: jedna, dve), veći ciframa."""
    n = int(n)
    if s == 'A' and n in (1, 2):
        return 'jedna' if n == 1 else 'dve'
    return BROJ[n] if 0 <= n <= 10 else str(n)


def imenica(n, s):
    """Oblik imenice uz broj: poen, skok, asistencija, minut."""
    n = int(n)
    d, s100 = n % 10, n % 100
    jed = d == 1 and s100 != 11
    mal = 2 <= d <= 4 and not 12 <= s100 <= 14
    if s == 'P':
        return 'poen' if jed else 'poena'
    if s == 'S':
        return 'skok' if jed else 'skoka' if mal else 'skokova'
    if s == 'A':
        return 'asistencija' if jed else 'asistencije' if mal else 'asistencija'
    if s == 'min':
        return 'minut' if jed else 'minuta'
    return ''


GEN1 = {'P': 'jednog poena', 'S': 'jednog skoka', 'A': 'jedne asistencije', 'min': 'jednog minuta'}


def oko(x, s):
    """„oko tri skoka“, „tri do četiri skoka“, „oko 13 poena“, „oko jednog skoka“."""
    r = round(x * 2) / 2
    if r == int(r):
        if int(r) == 0:
            return 'skoro ništa'
        if int(r) == 1:
            return 'oko ' + GEN1.get(s, 'jednog')
        return f'oko {broj(r, s)} {imenica(r, s)}'
    a, b = int(math.floor(r)), int(math.ceil(r))
    if b > 10:
        return f'{a} do {b} {imenica(b, s)}'
    return f'{broj(a, s)} do {broj(b, s)} {imenica(b, s)}'


def utak(n):
    """„od 9 utakmica“, „od 3 utakmice“."""
    n = int(n)
    d, s100 = n % 10, n % 100
    return 'utakmice' if (d == 1 and s100 != 11) or (2 <= d <= 4 and not 12 <= s100 <= 14) else 'utakmica'


def zr(x):
    return f'{x:g}'.replace('.', ',')


def prezime(puno):
    w = [x for x in str(puno).split() if x.rstrip('.').lower() not in ('jr', 'sr', 'ii', 'iii', 'iv')]
    return w[-1] if w else puno


def spisak(L):
    L = list(L)
    return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' i ' + L[-1]


class Kontekst:
    """Sve što obrazloženja čitaju, učitano jednom."""

    def __init__(self, B, domacin):
        self.B, self.domacin = B, domacin
        p = os.path.join(PROCENE, 'podaci', 'statistika.json')
        self.ST = ucitaj(p) if os.path.exists(p) else {'timovi': {}, 'igraci': {}, 'liga': {}}
        p = os.path.join(PROCENE, 'podaci', 'domace', 'utakmice.json')
        self.dom = list(ucitaj(p).values()) if os.path.exists(p) else []

    def domace_pre(self, kod, k, dan, dana=3):
        """Domaće utakmice tima u `dana` dana pre dana utakmice i minuti igrača u njima: [(dana pre, minuti)]."""
        d0 = dt.date.fromisoformat(dan)
        kljuc = k.split()
        out = []
        for u in self.dom:
            if u['kod'] != kod or not u.get('igraci'):
                continue
            du = dt.datetime.fromtimestamp(u['t'], dt.timezone.utc).date()
            razlika = (d0 - du).days
            if not 1 <= razlika <= dana:
                continue
            sk = u['skr'][0] if u['kuca'] else u['skr'][1]
            for ime_fs, m, *_ in u['igraci'].get(sk, []):
                t = [x for x in nk(ime_fs).split() if len(x) > 1]
                if t and kljuc[-len(t):] == t:
                    out.append((razlika, m))
        return out


def razlozi(i, s, l, u, moja, tudja, K):
    """Svi razlozi za igrača i (iz table), stavku s, granicu l. moja/tudja: strana iz table (tim, igraci, nedostaju)."""
    B, ST = K.B, K.ST
    x = i['s'][s]
    g = [r for r in B.byk.get(i['k'], []) if r['dan'] < u['dan']]
    T = []
    sg = lambda v: (v > 0) - (v < 0)
    tim, prot = moja['tim'], moja['prot']
    van = {j['k'] for j in moja.get('nedostaju', [])} | {j['k'] for j in moja['igraci'] if j['ne_igra']}
    sti = ST['igraci'].get(i['k'], {})
    poz = i['pos']
    # 1) sezona naspram granice
    if g:
        n = len(g)
        pros = sum(r[s] for r in g) / n
        n_o, n_u = sum(r[s] > l for r in g), sum(r[s] < l for r in g)
        d = sg(n_o - n_u) or sg(pros - l)
        vrh = sorted((r[s] for r in g), reverse=True)
        if d > 0 and pros < l:
            # 4.12.2026: prosek ispod granice, a češće je preko -> prosek spuštaju pojedinačne slabe utakmice
            slabe = sorted(v for v in vrh if v <= l - max(3, 0.3 * l))[:2]
            T.append(dict(p=2, d=1, t=f"Ove sezone u proseku daje {oko(pros, s)}, ali taj prosek spuštaju pojedinačne slabe utakmice"
                                      + (f" ({spisak([str(v) for v in slabe])})" if slabe else '') + f"; granicu od {zr(l)} prebacio je u {n_o} od {n} {utak(n)}.",
                          kr='češće je preko nego ispod ove granice'))
        elif d > 0:
            T.append(dict(p=2, d=1, t=f"Ove sezone daje {oko(pros, s)} po utakmici i granicu od {zr(l)} prebacio je u {n_o} od {n} {utak(n)}.",
                          kr='redovno prebacuje ovu granicu' if n_o * 3 >= n * 2 else 'češće je preko nego ispod ove granice'))
        elif d < 0 and pros > l:
            # 4.12.2026: prosek iznad granice, a češće je ispod -> prosek podižu pojedinačne velike utakmice (Edwards: 32)
            velike = [v for v in vrh if v >= l + max(3, 0.3 * l)][:2]
            T.append(dict(p=2, d=-1, t=f"Ove sezone u proseku daje {oko(pros, s)}, ali taj prosek podižu pojedinačne velike utakmice"
                                       + (f" ({spisak([str(v) for v in velike])})" if velike else '') + f"; ispod {zr(l)} je ostao u {n_u} od {n} {utak(n)}.",
                          kr='češće ostaje ispod nego preko ove granice'))
        elif d < 0:
            T.append(dict(p=2, d=-1, t=f"Ove sezone daje {oko(pros, s)} po utakmici; ispod {zr(l)} je ostao u {n_u} od {n} {utak(n)}.",
                          kr='u većini utakmica ostaje ispod ove granice' if n_u * 3 >= n * 2 else 'češće ostaje ispod nego preko ove granice'))
        # 4.12.2026: jedna izuzetna utakmica pomera prosek preko granice (Edwards 15,9 sa utakmicom od 32, bez nje 14,7)
        if n >= 6:
            vals = [r[s] for r in g]
            mx, mn = max(vals), min(vals)
            bez_mx, bez_mn = (sum(vals) - mx) / (n - 1), (sum(vals) - mn) / (n - 1)
            if pros > l and mx >= 1.7 * pros and bez_mx <= l + 0.3:
                T.append(dict(p=3, d=-1, t=f"Prosek mu podiže jedna utakmica od {mx} {imenica(mx, s)}; bez nje daje {oko(bez_mx, s)} po utakmici.",
                              kr=f"prosek mu podiže jedna utakmica od {mx} {imenica(mx, s)}"))
            elif pros < l and pros >= 3 and mn <= 0.3 * pros and bez_mn >= l - 0.3:
                T.append(dict(p=3, d=1, t=f"Prosek mu spušta jedna utakmica od {mn} {imenica(mn, s)}; bez nje daje {oko(bez_mn, s)} po utakmici.",
                              kr=f"prosek mu spušta jedna utakmica od {mn} {imenica(mn, s)}"))
        # forma
        if n >= 4:
            l3 = [r[s] for r in g[-3:]]
            a3 = sum(l3) / 3
            if abs(a3 - pros) >= max(1.0, 0.15 * pros):
                vise = a3 > pros
                T.append(dict(p=5, d=1 if vise else -1,
                              t=f"U poslednje tri utakmice: {spisak([str(v) for v in l3])} {imenica(l3[-1], s)}, {'više' if vise else 'manje'} nego inače.",
                              kr=f"u poslednjim utakmicama daje {'više' if vise else 'manje'} nego inače"))
        # dom i gost
        je_kuca = u['dom'] == tim
        kuca = [r[s] for r in g if K.domacin.get(r['g']) == r['team']]
        gost = [r[s] for r in g if K.domacin.get(r['g']) and K.domacin.get(r['g']) != r['team']]
        if len(kuca) >= 2 and len(gost) >= 2:
            ak, ag = sum(kuca) / len(kuca), sum(gost) / len(gost)
            ova, druga = (ak, ag) if je_kuca else (ag, ak)
            if abs(ak - ag) >= max(1.0, 0.2 * max(ak, ag)):
                gde, gde2 = ('Kod kuće', 'u gostima') if je_kuca else ('U gostima', 'kod kuće')
                gl = {'P': 'postiže', 'S': 'hvata', 'A': 'deli'}[s]
                im = {'P': 'poena', 'S': 'skokova', 'A': 'asistencija'}[s]
                vise = ova > druga
                T.append(dict(p=9, d=sg(ova - druga), t=f"{gde} {gl} {'više' if vise else 'manje'} {im} nego {gde2} ({oko(ova, s)} naspram {oko(druga, s)}), a sada igra {gde.lower()}.",
                              kr=f"{gde.lower()} {gl} {'više' if vise else 'manje'}"))
        isti = [r for r in g if r['opp'] == prot]
        if isti and (all(r[s] > l for r in isti) or all(r[s] < l for r in isti)):
            T.append(dict(p=7, d=1 if isti[0][s] > l else -1,
                          t=f"Protiv {gen(prot)} je ove sezone imao {spisak([str(r[s]) for r in isti[-2:]])} {imenica(isti[-1][s], s)}.", kr=''))
    # 2) uloga u timu
    drug = [ST['igraci'][j['k']] for j in moja['igraci'] if j['k'] in ST['igraci'] and j['k'] != i['k'] and j['k'] not in van
            and ST['igraci'][j['k']]['n'] >= 3]
    if sti and sti.get('n', 0) >= 3:
        if s == 'S':
            sk = sorted(drug, key=lambda y: -y['S'])[:2]
            if poz == 'G' and sti.get('mS', 9) >= 3 and sk:
                T.append(dict(p=3, d=-1, t=f"Kao bek retko ide u skok; odbijene lopte kod {gen(tim)} uglavnom hvataju {spisak([prezime(y['ime']) for y in sk])}.",
                              kr='kao bek retko ide u skok'))
            elif sti.get('mS') == 1 or (sk and sti['S'] >= sk[0]['S']):
                T.append(dict(p=3, d=1, t=f"Glavni je skakač {gen(tim)}: niko u timu ne hvata više odbijenih lopti.", kr='glavni je skakač tima'))
            elif poz in ('F', 'C') and sk and sk[0]['S'] > sti['S'] + 1.5:
                T.append(dict(p=4, d=-1, t=f"Glavni skakač {gen(tim)} je {prezime(sk[0]['ime'])}, pa za njega ostaje manje odbijenih lopti.",
                              kr=f"glavni skakač tima je {prezime(sk[0]['ime'])}"))
        elif s == 'A':
            org = sorted(drug, key=lambda y: -y['A'])[:2]
            if sti.get('mA') == 1 or (org and sti['A'] >= org[0]['A']):
                T.append(dict(p=3, d=1, t=f"Prvi je organizator igre {gen(tim)}: lopta je najčešće u njegovim rukama.", kr='prvi je organizator igre'))
            elif org and org[0]['A'] > sti['A'] + 1:
                T.append(dict(p=3, d=-1, t=f"Nije glavni organizator; loptu kod {gen(tim)} uglavnom vode {spisak([prezime(y['ime']) for y in org])}.",
                              kr='nije glavni organizator igre'))
        elif s == 'P':
            st = sorted(drug, key=lambda y: -y['P'])[:2]
            if sti.get('mP', 9) <= 2 or (st and sti['P'] >= st[0]['P']):
                T.append(dict(p=3, d=1, t=f"Jedna je od prvih opcija u napadu {gen(tim)}.", kr='jedna je od prvih opcija u napadu'))
            elif len(st) == 2 and st[1]['P'] > sti['P'] + 2:
                T.append(dict(p=3, d=-1, t=f"Nije među prvim opcijama u napadu; više šuteva dobijaju {spisak([prezime(y['ime']) for y in st])}.",
                              kr='nije među prvim opcijama u napadu'))
        # minuti i uloga
        ods = i.get('odsustvo')
        m_sez = ods['min_staro'] if ods else i['min']
        if ods and i['min'] - m_sez >= 3:
            T.append(dict(p=2, d=1, t=f"Bez odsutnih saigrača trebalo bi da igra {oko(i['min'], 'min')}, a inače igra {oko(m_sez, 'min')}.",
                          kr='dobiće više minuta nego inače'))
        elif sti['st'] / sti['n'] < 0.4 and m_sez < 22:
            T.append(dict(p=4, d=-1, t=f"Dolazi sa klupe i igra {oko(m_sez, 'min')}.", kr='dolazi sa klupe'))
        elif m_sez >= 28:
            T.append(dict(p=4, d=1, t=f"Igra velike minute, {oko(m_sez, 'min')} po utakmici.", kr='igra velike minute'))
    pm = i.get('posl_min') or []
    if len(pm) >= 3:
        m3 = sum(pm[-3:]) / 3
        m_baza = (i.get('odsustvo') or {}).get('min_staro', i['min'])
        if abs(m3 - m_baza) >= 3 and not i.get('odsustvo'):
            # 4.12.2026: smer kao u naučenom spoju (osobina mt, kola 4-14): posle tri utakmice sa više minuta nego inače
            # igrač češće ostaje ispod granice (minutaža se vraća ka uobičajenoj), posle manje minuta češće prebacuje
            vise = m3 > m_baza
            T.append(dict(p=4, d=-1 if vise else 1,
                          t=f"U poslednje tri utakmice igrao je {'više' if vise else 'manje'} nego inače ({spisak([str(m) for m in pm[-3:]])} minuta, "
                            f"a obično igra {oko(m_baza, 'min')}); "
                            + ('takav skok minutaže se najčešće ne zadrži.' if vise else 'minutaža se posle takvog pada najčešće vrati na uobičajenu.'),
                          kr=f"u poslednje tri utakmice igrao je {'više' if vise else 'manje'} nego inače"))
    if i.get('min_cv', 0) >= 0.35:
        T.append(dict(p=8, d=-1, t='Minutaža mu dosta varira od utakmice do utakmice, pa je teško računati na veliki učinak.', kr='minutaža mu varira'))
    # 3) protivnik
    tp = ST['timovi'].get(prot, {})
    tz = tp.get('poz', {}).get(poz, {})
    if s == 'P' and tp:
        ip, dr = tz.get('iP', 1), tp.get('mesto', {}).get('drtg', 10)
        if ip <= 0.92 or (dr >= 16 and ip <= 1.0):
            T.append(dict(p=3, d=-1, t=f"{ime(prot)} dobro brani {POZ_AK.get(poz, 'ovu poziciju')}" + ('; to je i jedna od najboljih odbrana u ligi.' if dr >= 16 else '.'),
                          kr=f"{ime(prot)} dobro brani {POZ_AK.get(poz, 'ovu poziciju')}"))
        elif ip >= 1.08 or (dr <= 5 and ip >= 1.0):
            T.append(dict(p=3, d=1, t=f"Protiv {gen(prot)} {POZ_NOM.get(poz, 'igrači na ovoj poziciji')} postižu više nego protiv većine ekipa" + ('; odbrana im je među slabijim u ligi.' if dr <= 5 else '.'),
                          kr=f"protiv {gen(prot)} {POZ_NOM.get(poz, 'igrači na ovoj poziciji')} postižu više"))
    if s == 'S' and tp:
        m_dr, m_osk = tp.get('mesto', {}).get('dr_pct', 10), tp.get('mesto', {}).get('o_sk', 10)
        if m_dr <= 5 or m_osk >= 16:
            T.append(dict(p=5, d=-1, t=f"{ime(prot)} dobro zatvara skok: protiv njih se hvata malo odbijenih lopti.", kr=f"{ime(prot)} dobro zatvara skok"))
        elif m_dr >= 16 or m_osk <= 5:
            T.append(dict(p=5, d=1, t=f"Protiv {gen(prot)} se skače: dozvoljavaju dosta odbijenih lopti.", kr=f"protiv {gen(prot)} se skače"))
    if s == 'A' and tp:
        m_oa, ia = tp.get('mesto', {}).get('o_ast', 10), tz.get('iA', 1)
        if m_oa >= 16 or ia <= 0.9:
            T.append(dict(p=4, d=-1, t=f"{ime(prot)} ne dozvoljava laku igru dodavanjem; protiv njih se deli malo asistencija.", kr=f"{ime(prot)} ne dozvoljava mnogo asistencija"))
        elif m_oa <= 5 or ia >= 1.1:
            T.append(dict(p=4, d=1, t=f"Protiv {gen(prot)} lopta dobro kruži; dozvoljavaju dosta asistencija.", kr=f"protiv {gen(prot)} se lako dodaje"))
    # 4) tempo
    if s in ('P', 'A'):
        t1, t2 = ST['timovi'].get(tim, {}).get('mesto', {}).get('tempo'), tp.get('mesto', {}).get('tempo')
        if t1 and t2:
            # od 6.11.2026 (Nikola: „kako Makabi igra sporo?“): tvrdnja o obe ekipe samo kad važi za obe pojedinačno
            sr = (t1 + t2) / 2 if (max(t1, t2) <= 6 or min(t1, t2) >= 15) else 10
            if sr <= 6:
                T.append(dict(p=7, d=1, t='Obe ekipe vole brz ritam, pa će biti više napada nego obično.', kr='utakmica obećava brz ritam'))
            elif sr >= 15:
                T.append(dict(p=7, d=-1, t='Obe ekipe igraju sporo, pa će napada biti manje nego obično.', kr='obe ekipe igraju sporo'))
    # 5) saigrači: odsutni i povratak
    # odsutni saigrači: potvrđeno (izveštaj o povredama, sastav) ili samo pretpostavka (nema ih ni kod jedne kladionice)
    ned = [j for j in moja.get('nedostaju', []) if j['k'] != i['k']]
    # 4.12.2026: i igrači rotacije koji ne igraju po izveštaju (Mitoglou), ako izostanak nije star (do 2 propuštene utakmice);
    # dugi izostanci su već u brojkama ostalih
    _uk = {j['k'] for j in ned}
    _od = {j['k']: j.get('odsutan', 0) for j in moja['igraci']}
    ned = [j for j in ned if _od.get(j['k'], 0) <= 2] + [dict(k=j['k'], ime=j['ime'], min=j['min'], pos=j['pos'], zasto='van igre')
           for j in moja['igraci'] if j.get('ne_igra') and j['k'] != i['k'] and j['k'] not in _uk and j.get('min', 0) >= 10 and j.get('odsutan', 0) <= 2]
    pot = [j for j in ned if j.get('zasto') != 'nije u ponudi kladionica']
    pre = [j for j in ned if j.get('zasto') == 'nije u ponudi kladionica']
    if pot:
        T.append(dict(p=1, d=1, t=f"Kod {gen(tim)} ne {'igraju' if len(pot) > 1 else 'igra'} {spisak([j['ime'] for j in pot[:3]])}, pa ostaje više minuta i lopti za ostale.",
                      kr=f"bez {'njih' if len(pot) > 1 else 'njega'} ostaje više prostora"))
    if pre:
        T.append(dict(p=2 if pot else 1, d=1,
                      t=f"Kod {gen(tim)} kladionice nemaju u ponudi {spisak([j['ime'] for j in pre[:3]])}, što obično znači da {'neće igrati' if len(pre) > 1 else 'neće igrati'}; "
                        f"tada ostaje više minuta i lopti za ostale.",
                      kr='verovatno ostaje više prostora'))
    # odsutni protivnici na istoj poziciji: bitno za poene (slabija odbrana na toj poziciji) i za skok krila i centara;
    # za asistencije i za skok bekova nije
    ned2 = [j for j in tudja.get('nedostaju', []) if j['pos'] == poz]
    if ned2 and (s == 'P' or (s == 'S' and poz in ('F', 'C'))):
        sta = 'manje je onih koji ga čuvaju' if s == 'P' else 'manje je visokih koji se bore za skok'
        sig = all(j.get('zasto') != 'nije u ponudi kladionica' for j in ned2[:2])
        T.append(dict(p=6, d=1, t=f"Kod {gen(prot)} na njegovoj poziciji {'ne ' + ('igraju' if len(ned2) > 1 else 'igra') if sig else 'verovatno ne ' + ('igraju' if len(ned2) > 1 else 'igra')} "
                                  f"{spisak([j['ime'] for j in ned2[:2]])}, pa {sta}.", kr=''))
    # novi igrač na istoj poziciji (pojačanje koje može da debituje)
    if i.get('novi_saigrac'):
        nv = spisak(i['novi_saigrac'])
        T.append(dict(p=2, d=-1, t=f"{IME.get(tim, tim)} ima pojačanje na njegovoj poziciji ({nv}) koje može da debituje; to može da mu uzme deo minuta.",
                      kr='novo pojačanje može da mu uzme minute'))
    pv = i.get('povratak')
    if pv and abs(pv['sa'][s] - pv['bez'][s]) >= max(0.5, 0.15 * pv['bez'][s]):
        manje = pv['sa'][s] < pv['bez'][s]
        ko = spisak([prezime(x) for x in pv['ko']])
        vs, vb = pv['sa'][s], pv['bez'][s]
        T.append(dict(p=1, d=-1 if manje else 1,
                      t=f"Otkad se vratio {ko} ({pv['n']} {utak(pv['n'])}), igra oko {round(pv['min_sa'])} minuta i daje {zr(vs)} {imenica(round(vs), s)} po utakmici, "
                        f"naspram {zr(vb)} ranije; procena to uzima u obzir.",
                      kr=f"otkad se vratio {ko}, {'manje' if manje else 'više'} učestvuje"))
    # od 13.11.2026: saigrač koji se vraća posle izostanka (bilo koja pozicija) -> stvarni učinak igrača sa njim i bez njega
    # ove sezone (Malcolm: sa Dozierom 23 min i 7,7 poena, bez njega 30 min i 14,8)
    vraca_sv = [j for j in moja['igraci'] if j['k'] != i['k'] and j.get('izvestaj') == 'igra' and j['odsutan'] >= 1 and j['min'] >= 10]
    split_dodat = False
    for j in vraca_sv[:2]:
        dj = {r['dan'] for r in K.B.byk.get(j['k'], []) if r['min'] > 0 and r['dan'] < u['dan']}
        G = [r for r in K.B.byk.get(i['k'], []) if r['min'] > 0 and r['dan'] < u['dan']]
        sa, bez = [r for r in G if r['dan'] in dj], [r for r in G if r['dan'] not in dj]
        if len(sa) >= 3 and len(bez) >= 3:
            vs, vb = sum(r[s] for r in sa) / len(sa), sum(r[s] for r in bez) / len(bez)
            ms, mb = sum(r['min'] for r in sa) / len(sa), sum(r['min'] for r in bez) / len(bez)
            if abs(vs - vb) >= max(1.0 if s == 'P' else 0.6, 0.2 * max(vb, 1)):
                manje = vs < vb
                T.append(dict(p=1, d=-1 if manje else 1,
                              t=f"Vraća se {j['ime']}, koji je propustio poslednje {'tri' if j['odsutan'] == 3 else j['odsutan']} {utak(j['odsutan'])}. Ove sezone, kad je {prezime(j['ime'])} igrao, "
                                f"{prezime(i['ime'])} je imao oko {round(ms)} minuta i {zr(round(vs, 1))} {imenica(round(vs), s)}; bez njega oko {round(mb)} minuta i {zr(round(vb, 1))}.",
                              kr=f"vraća se {prezime(j['ime'])}, pa {'manje' if manje else 'više'} prostora"))
                split_dodat = True
    vraca = [j for j in moja['igraci'] if j['k'] != i['k'] and j.get('izvestaj') == 'igra' and j['odsutan'] >= 1 and j['pos'] == poz and j['min'] >= 12]
    if vraca and not pv and not split_dodat:
        T.append(dict(p=3, d=-1, t=f"Na raspolaganju je ponovo i {spisak([j['ime'] for j in vraca[:2]])}, pa minuti na njegovoj poziciji mogu da budu podeljeni.",
                      kr='minuti na njegovoj poziciji mogu da budu podeljeni'))
    # 6) raspored: domaća utakmica pre dva-tri dana sa velikom minutažom
    dp = K.domace_pre(tim, i['k'], u['dan'], dana=2)
    if dp:
        dana, m = min(dp)
        if m >= 28:
            T.append(dict(p=8, d=-1, t=f"{'Juče' if dana == 1 else 'Prekjuče'} je u prvenstvu igrao {broj(round(m))} {imenica(round(m), 'min')}, pa u ovu utakmicu ulazi bez pravog odmora.",
                          kr='u utakmicu ulazi bez pravog odmora'))
    # zaključak: granica naspram očekivanja
    mu = x['mu']
    raz = mu - l
    if abs(raz) >= 0.3:
        d = 1 if raz > 0 else -1
        T.append(dict(p=0, d=d, t=f"Granica od {zr(l)} je {'niža' if d > 0 else 'viša'} od onoga što realno očekujemo, a to je {oko(mu, s)}.", kr='', zak=True))
    return T


def analiza(i, s, pr, u, moja, tudja, K, najvise=6, protiv=0, rizik=False):
    """Rečenice u prilog strani pr['strana'] na granici pr['l'] (najviše `najvise`, prva je zaključak ako ga ima);
    sa protiv>0 vraća (za, protiv) sa do `protiv` rečenica koje govore protiv."""
    smer = 1 if pr['strana'] == 'o' else -1
    T = sorted(razlozi(i, s, pr['l'], u, moja, tudja, K), key=lambda y: y['p'])
    Z = [y for y in T if y['d'] == smer]
    ostali = [y for y in Z if not y.get('zak')]
    for y in Z:
        if y.get('zak'):
            # zaključak: kad nema drugih razloga, razlog ide u istu rečenicu; inače su razlozi u tačkama ispod
            kr = [z['kr'] for z in ostali if z['kr']][:2]
            if len(ostali) <= 1 and kr:
                y['t'] = y['t'][:-1] + ': ' + ', a '.join(kr) + '.'
                ostali = []
            elif ostali:
                y['t'] = y['t'][:-1] + ', iz ovih razloga:'
    za = [y['t'] for y in Z if y.get('zak')] + [y['t'] for y in ostali]
    za = za[:najvise]
    if rizik:
        # 4.12.2026: najjači razlog protiv, ako je važan (Tubelis ispod 12,5, a u poslednje tri 15, 17 i 21 poen)
        pr_ = [y for y in T if y['d'] == -smer and not y.get('zak') and y['p'] <= 5]
        if pr_:
            t0 = pr_[0]['t']
            za.append('Rizik: ' + t0[0].lower() + t0[1:] if not t0[:1].isupper() or t0.split(' ')[0] in ('U', 'Ove', 'Kod', 'Kao', 'Prvi', 'Glavni', 'Jedna', 'Nije', 'Igra', 'Dolazi', 'Protiv', 'Obe', 'Otkad', 'Vraća', 'Na', 'Minutaža') else 'Rizik: ' + t0)
    if not protiv:
        return za
    return za, [y['t'] for y in T if y['d'] == -smer][:protiv]
