# Analiza 10.12.2026 (kolo 16, dan 1) i test ograničenja po utakmici (11.12.2026)

## Veče 10.12. (`vece_10dec.py`)
55 tiketa (45 osmica po 100, 10 desetki po 50, 5.000 din), nijedan čist; jedan sa jednim promašajem (r16d1-06, TyTy Washington P) → povraćaj 300 (kvota ostalih 77,3 → x3).

| grupa | stavki | prošlo | očekivano |
|---|---|---|---|
| cela Admiral ponuda ispod | 184 | 48,4% | 50,1% |
| sloj A (procena ≥ 0,545) | 57 | 42,1% | 57,0% |
| sloj B | 18 | 44,4% | 53,8% |
| sloj S (skokovi po tržištu) | 10 | 70,0% | 59,9% |
| isto toliko najboljih samo po tržištu | 57 | 50,9% | 52,0% |
| plan, po mestima | 446 | 46,0% | |

Utakmice: Valensija – Zvezda 221 (ponuda 38%, sloj A 3/15), Žalgiris – Baskonija 200 (35%, 1/7), Pariz – Real 155 (66%, 6/8).
Prosek tih timova ~173 poena po utakmici: nije se moglo predvideti iz proseka.

## Da li minusi iz iste utakmice padaju zajedno? (`korelacija_utakmice.py`, kola 8-16, 2.551 stavka, 86 utakmica)
Korelacija ostataka (ishod − tržište): ista utakmica +0,011 (permutacija p = 0,11), isti tim +0,010, protivnici +0,012,
različite utakmice istog dana +0,005. Varijansa odstupanja utakmice 1,43 (1 = nezavisno); utakmica ispod −2 SD: 2 (očekivano 2).
Zaključak: veza postoji, ali je vrlo mala; na verovatnoću čistog tiketa skoro ne utiče.

## Ograničenje udela jedne utakmice u izboru (`kapa_utakmice.py`, dani sa 4+ utakmice, 13 dana)
| izbor | bez | kapa 30% | kapa 20% | kapa 15% |
|---|---|---|---|---|
| najboljih 25% dana | 55,8% | 55,0% | 56,7% | 52,6% |
| najboljih 35% dana | 54,3% | 54,9% | 54,8% | 56,8% |
Procena izbora ista u svim varijantama; razlike su u granicama šuma (±2,6 p.p.), rasipanje po danima se ne smanjuje dosledno.
Odluka (po pravilu „menjamo samo ako se pokaže”): bez promene.
