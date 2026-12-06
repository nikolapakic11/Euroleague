# Test 1 (6.12.2026): ravnomerno slaganje prema stvarnim tiketima

Pitanje (Nikola): da li bi nasumično i što ravnomernije slaganje cele ponude (svaka stavka bar jednom, bez analize)
do sada prošlo bolje od naših tiketa, na kojima se najbolji igrači ponavljaju na 20–45% tiketa?

Metod (`sim_ravnomerno.py`, `ponuda_ishodi.py`): 25 dana sa tiketima i snimkom Admiral ponude (8.10.–4.12.), isti broj
tiketa, iste dužine i ulozi kao stvarno; stvarni ishodi; 300 nasumičnih rasporeda po danu; isti igrač najviše jednom po
tiketu; kvota ispod ≥ 1,65; isplata sa bonusom; povraćaj po pravilu (tačno 1 promašaj, bar 7 VAŽEĆIH parova).
Stvarni tiketi su računati istim pravilima.

| Prosečan povrat (vraćeno / uloženo − 1) | 8.10.–23.10. | 27.10.–13.11. | 17.11.–4.12. | Ukupno |
|---|---|---|---|---|
| Stvarno odigrano | +151% | −37% | −17% | +28% |
| A: cela ponuda, ravnomerno | +179% | +86% | +30% | +95% |
| B: cela ponuda bez skokova | +201% | +24% | +49% | +88% |
| D: naše stavke, ravnomerno | +111% | +122% | +74% | +101% |
| E: P/A, bolja polovina po proceni, ravnomerno | +341% | +162% | +79% | +188% |
| F: P/A, najboljih 30%, ravnomerno (više ponavljanja) | +296% | +241% | −39% | +159% |
| G: P/A, bolja polovina po vrednosti (verovatnoća × kvota) | +279% | +248% | +235% | +253% |

- Poslednji period je čista provera (procena i težine nisu podešavane na njemu); u prvom periodu E/F/G imaju curenje.
- U koliko rasporeda je bolje od stvarnog (ukupno): A 83%, D 91%, E 100%.
- Dana sa manje od 30% vraćenog: stvarno 16/25, A ~15, E ~13: i dalje većina dana gubi, dobit dolazi od retkih čistih tiketa.
- Ponavljanje ne nosi bolje stavke: stavke na ≥30% tiketa prolazile su 53%, na 20–30% 61%, na 10–20% 56%, ispod 10% 54%.
- Primer 19.11.: prošlo 35 od 52 naše stavke (67%), a nijedan čist tiket: Nunn, Wright i Washington (poeni) bili su na po 23
  od 74 tiketa i pali. Ravnomerno bi se očekivalo ~1,7 čistih.
- Noge (jedinstvene): cela ponuda 53,9% uz kvotu 1,95 (+4,8% po nozi), naše 55,8% uz 1,91 (+6,5%);
  17.11.–4.12.: bolja polovina P/A po proceni 57,6% (+8,1%), lošija polovina 49,0% (−3,1%). Izbor radi, ponavljanje ga ubija.
- Skokovi: cela ponuda ispod 53% uz kvotu 2,01, a naši izabrani skokovi 44% (model ih bira naopako).
- Rizik rasporeda uz iste verovatnoće (`sim_rizik.py`, p = 0,555 za svaku nogu, 27.10.–4.12.): zgusnut raspored u plusu
  85% puta, ravnomeran 91%; očekivanje slično. Stvarni ishod (−34%) bio je oko 5% najgorih ishoda za naš raspored.

Predlog: bazen P/A (bolja polovina po proceni), svaka stavka isti broj puta (±1), nijedna na više od ~15% tiketa,
broj osmica ≈ polovina broja stavki, bez skokova, desetke malo ili nimalo, opsezi na pauzi.

Odluka (Nikola, 6.12.): fokus je čist tiket; povraćaji su nuspojava. Rang po vrednosti (G, veća kvota zbog 5× povraćaja)
se NE koristi. Plan: najverovatnije P/A stavke (procena >= 0,55, jedan igrač jedna stavka), ravnomerno, stavka do ~22%
tiketa, kvote izbalansirane po tiketima, desetke iz istog izbora. Alat: minusi/optimizer/ravnomerno.py (TOK.md).
Dodatne provere: sim_desetke.py (desetke van izbora: −39% prema +105% u 17.11.-4.12.), sim_kvota_osmica.py.
