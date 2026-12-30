# Dnevni tok za minuse (Admiral)

Sve skripte se pokreću sa `python3 -I`, putanje se računaju od korena repozitorijuma (`minusi/putanje.py`).

1. **Podaci posle kola:** `python3 baza/skripte/build.py` → `baza/rows.json`, pa `python3 baza/skripte/ctx2.py baza/ctx2.json`.
2. **Ponuda u aplikaciju:** `python3 minusi/optimizer/load.py <nova_app.html> baza/ponude/admiral/<datum>_<x>.json [--kvote kvote.json] [--povrede povrede.json]`.
   Polazi od `minusi/aplikacija/evroliga-minusi.html` i snima novu kopiju; bez `--kvote` i `--povrede` ostaju postojeće u stanju.
3. **Kandidati iz Generatora:** `python3 minusi/optimizer/scrape.py <nova_app.html> <pool.json> "" ""`.
4. **Ulaz za optimizer:** `python3 minusi/optimizer/izbor.py <pool.json> <ponuda.json> <sel.json> --najmanja 1.60`.
   Od 7.11.2026 verovatnoća `pr` = tržište + 0,15·minus (aplikacija) + 0,30·model procena (`spoj/signali.py`); stara je u `pr_staro`
   (`--bez-procena` vraća staro). Pre ovoga osvežiti `baza/rows.json` (procene računaju iz utakmica pre dana).
5. **Tiketi:** `python3 minusi/optimizer/optg7.py '<cfg JSON>'` (primeri cfg u `minusi/arhiva/kola/r10d3/`; ključevi `sizes`, `gcaps`, `tcap`, `maxu`, `pmax`, `lowu`, `lowmax`, `lowothers`, **`kv`**).

## Spoj sa procenama i isplata (od 7.11.2026)
- U cfg staviti `"kv": 1`: dobitni tiket se broji po isplati (proizvod kvota), ne samo po broju dobitnih. Bez toga optimizer bira najniže kvote, a one ne prolaze češće nego što kvota kaže.
- Provera (`spoj/provera/izvestaj.md`, kola 8–10, Admiral, najboljih 25% dana): staro 53,3% prolaza, kvota 1,78, povraćaj −5,6%; novo (procene + izbor po vrednosti) 56,1%, kvota 2,01, +12,3%. Simulacija planova za 6 dana (260 tiketa): parovi 53,6% → 53,8%, prosečna kvota para 1,86 → 1,96.
- Ispis optimizera sada ima i `isplata` (očekivani povraćaj po ulogu, 1,0 = nula; bez povraćaja i bonusa).
- Ponoviti `python3 spoj/provera.py` posle svakog kola; ako spoj prestane da pomaže, vratiti `kv: 0` i `--bez-procena`.

## Stalno pravilo: ograničeno ponavljanje (od 6.11.2026)
Nikola je odredio da se ponavljanje ograničava čak i po cenu slabijih parova: jedan igrač (stavka) ne sme na više od ~15% tiketa plana.
U optg7 cfg: `maxu = pmax = ceil(0.15 * broj_tiketa)` (40 tiketa → 6; 30 → 5; 20 → 3), `tcap` 2, `gcaps` 3 za osmice i 4 za desetke.
Razlog: 6.11. su Brown, Hoard, Pajola (po 10 tiketa) i Wright IV, Kabengele, Diarra (po 9) srušili 35 od 40 tiketa, iako je cela ponuda pogodila 58,5%.
Test na istoj ponudi: ograničenje 10 → 6 smanjuje očekivani broj dobitnih tiketa za ~8% (0,189 → 0,174, model), a deljenje igrača među tiketima pada sa 19% na 12%. Zato se isplati.

## Novi parametri i pravila izbora (od 12.11.2026; analiza `spoj/analiza/IZVESTAJ_2026-11-12.md`)
- `izbor.py` sada računa `pr` naučenim spojem (`signali.spoj2`, težine `spoj/tezine.json`): tržište + oba modela + izostanci u timu
  + granica prema proseku igrača + kazna za poene 7,5–10,5. Stari spoj je u `pr1`.
- Filteri: tim kome fali 35+ minuta rotacije (izveštaj o povredama `procene/podaci/povrede.json`, `--van`/`--igra` za vesti dana),
  osim poena 3–5. strelca; `--ranija <ponuda>` izbacuje minuse kojima je granica podignuta od ranijeg snimka.
- Bazen: `--vrh 0.38` (nivo A = oba modela u najjačih 30% dana, plus najboljih 38% po vrednosti). Manji bazen znači više ponavljanja:
  za tikete od 8 parova i ponavljanje do 20% treba oko 40 parova; desetke i dvanaestice traže više.
- Posle svakog kola: `python3 spoj/provera.py && python3 spoj/analiza/prep.py && python3 spoj/tezine.py` (nove težine).
- Dužine: osnova su osmice; desetke i dvanaestice samo po Nikolinoj želji, po 50 din, iz istog bazena.

## Hibrid raspored (od 12.11.2026; od 14.11. ZAMENJEN ravnomernom raspodelom, jezgro podrazumevano 0)
- `optg7.py` ključ `"jezgro"` (podrazumevano trećina tiketa, najkraći): ti tiketi smeju samo najjače parove (nivo A + najboljih
  `"jtop"` po vrednosti, podrazumevano četvrtina bazena); ostali tiketi su mešani. `"jezgro": 0` vraća stari raspored.
- Provera unazad (`spoj/analiza/raspored.py`, 16 odigranih dana, isti parovi, samo drugi raspored): isplata/ulog 1,78 (hibrid)
  prema 1,12 (raspršeno) i 1,45 (čisti slojevi); prednost dolazi iz 3 dana, ređi dobitni dani. Pratiti 2–3 kola.

## Od 13.11.2026

- `pr` u `izbor.py` (spoj2) ima i trend minuta, formu, tempo i kolebanje minuta (mali dobitak) i dodatak kad je granica
  spuštena od ranijeg snimka (`--ranija`; polje `spustena`). Posle kola: `provera.py`, `analiza/prep.py`, `tezine.py`.
- Nalaz za tikete (nije primenjeno, odluka Nikole): skokovi ispod koje spoj najviše ceni ne prolaze češće od ostalih;
  asistencije ispod su najjače. Po verovatnoći (ne po vrednosti) vrh prolazi ~68% uz kvotu ~1,80.

- Svako jutro posle dana sa utakmicama: `python3 spoj/posle_kola.py` (zapisnici, baza, ponovno učenje spoja, provera pravila, učinak sajta). `load.py` sada sam osvežava statistiku timova, raspored i povrede u aplikaciji.

- Svaki plan koji pošalješ Nikoli dodaj i u aplikaciju: `python3 -I minusi/uzivo/dodaj_plan.py <plan.txt> <sel.json> --oznaka "..." --kolo N`, pa objavi aplikaciju. Ručni generator u aplikaciji je isključen (GEN_OFF), kartica se zove „Ponuda i planovi“.

## Raspodela parova (analiza 14.11.2026)
`python3 minusi/analiza/raspodela.py --n 200 --izlaz minusi/analiza/raspodela_rezultat.txt`: isti odigrani parovi, isti tiketi i ulozi, samo drugačija izloženost. Na 24 dana (107.893 din): stvarno 155% vraćeno, ista izloženost nasumično 163%, ublaženo (koren) 184%, ravnomerno 206%. Pet najzastupljenijih parova po danu prošlo je 51%, svi parovi 57%. Zaključak: unutar užeg izbora rang ne razlikuje sigurnije od manje sigurnih parova; ravnomerna raspodela daje bolji prosek i manji raspon gubitka.

## STALNO PRAVILO od 14.11.2026: ravnomerna raspodela (odluka Nikole)
- `optg7.py` podrazumevano radi ravnomerno (`"ravnomerno": 1`): svaki IGRAČ ide na približno isti broj tiketa (prosek ±`tol`, podrazumevano 10%);
  njegove stavke dele tu kvotu. `maxu`/`pmax` iz cfg se tada zanemaruju, jezgro je 0. `"ravnomerno": 0` vraća staro.
- Veličina bazena: igrač je na (zbir dužina / broj igrača) tiketa. Da bude ≤25–30% tiketa: osmice ≥32 igrača, desetke ≥40. Optimizer upozorava preko 32%.
  Kad je ponuda mala (dan sa 3 utakmice), radije manje tiketa nego veće ponavljanje.
- Dužine (`minusi/analiza/raspodela2.py`, isti budžet, ravnomerno, 23 dana): osmice 220%, sedmice 193%, šestice 165%, desetke po 50 223%.
  Osmice > šestice u 16/23 dana (pouzdano), osmice > sedmice 13/23; desetke ≈ osmice. Osnova ostaju osmice, šestice izbegavati.
- Jezgro uz ravnomerno: 232% prema 216%, ali bolje samo 7/23 dana (P<0 ≈ 0,42), pa nije podrazumevano.
- Povraćaj (14.11.): proporcionalan ulogu. Tiketi od 9–10 parova do sada uvek 5x uloga (50 din → 250, 100 → 500), od 7–8 parova 1x–5x (prosek 2,5x).
  Sa tim (raspodela2.py): desetke po 50 229%, devetke po 50 231%, osmice po 50 215%, osmice po 100 207–220%, šestice 162%.
  Desetke nad osmicama bolje u 10/23 dana (P<0 ≈ 0,10): blaga prednost, nije sigurna. Šum simulacije je oko ±10 procentnih poena.

## Kolo 12, utorak 17.11.2026: plan (odluka Nikole 16.11.)
- Budžet 11.000 din, dva talasa, ravnomerno (optg7 podrazumevano). Bonus 14 parova 46% (potvrđeno), najmanji ulog 20 din (igramo ≥50), najveći dobitak 25 mil.
- Talas 1 (ujutru, prva ponuda): 50 osmica po 100 + 60 desetki po 50 (deo može devetke po 50) = 8.000.
- Talas 2 (popodne, posle zvaničnog izveštaja o povredama i nove ponude): 40 dvanaestica po 50 + 20 četrnaestica po 50 = 3.000; prednost spuštenim granicama.
- Za četrnaestice treba bar ~56 igrača u bazenu (≤25% tiketa po igraču); ako ih nema, prvo smanjiti četrnaestice.
- Šanse po tiketu (model 57–60% / do sada stvarno): osmica 1/69–1/47 / 1/97, desetka 1/180–1/115 / 1/276, dvanaestica 1/460–1/270, četrnaestica 1/1130–1/620 (`minusi/analiza/plan_sim.py`).

## Lista 20 najboljih minusa (od 17.11.2026)
- Redosled: prvo parovi gde se i minus-model slaže (`msig` ≥ 0,35, isto kao pravilo sajta) i forma nije protiv (ispod granice bar u polovini poslednjih 8), po verovatnoći spoja; ostali („samo model“) u drugom redu.
- Razlog: Vajli 17.11. bio prvi samo po spoju (69%) iako se minus-model nije slagao (0,29). Na vrhu dana (oko 3 po utakmici, kola 4–11, van uzorka) slaganje 69,1% (n=191), neslaganje 63,6% (n=44).
- Provereno i odbačeno: slabije skupljanje ka proseku pozicije za igrače bez prošle sezone (K_NOVI 10–40) i zamena stvarnim učinkom po minutu kad odstupa >20% kvare procenu (log verovatnoća, kola 4–11), pa model ostaje kakav jeste.
- Od 17.11.2026 (odluka Nikole): kad za duge tikete (12, 14) nema dovoljno igrača, bazen se širi igračima van modela, ali sa manjom težinom
  (`"tezine_igraca"` u cfg optg7: oba modela 1,0, jedan model 0,8, van modela 0,4). Bolje da igrač van modela bude na nekoliko tiketa
  nego da isti igrači budu na još više tiketa.

## Opseg poena igrača (Admiral specijal), 19.11.2026
- Ponuda: Specijali → Evroliga → Opseg poena igrača, po igraču 2–3 opsega od 5 poena (npr. 15–20 za 3,00). Pomoćnik v3 ih ubacuje (stavka `s:"R"`, `r:"15-20"`, `c` = šifra igrača sa liste).
- Kvote opsega su šablon po granici igrača (svi sa 11,5 imaju 2,50/3,10/4,30), ne zavise od kvota over/under ni od igrača. Zato su potcenjeni opsezi na strani na koju naginju tržište i naš model.
- Istorija (`spoj/analiza/opseg_istorija.py`, kola 6+, procena samo iz ranijih kola, uz pretpostavku da je šablon isti i ranije): svi opsezi naslepo −5% do −21%; opsezi sa procenjenom vrednošću ≥ +20%: povrat +47% do +61% (n 52–134), 7 od 7 kola u plusu. Neprovereno: šablon u ranijim kolima, pravilo granice (da li 15 ulazi u 10–15), limiti. Igrati kao probu malim ulogom i pratiti.

## 19.11.2026: ishod i nova pravila
- **Opseg: gornja granica se računa.** Shorts 20 poena na opsegu 15–20 je prošao (Nikolin tiket 9, 4 opsega, kvota 267,3, 100 din → isplaćeno 27.531 din, bonus oko 3% na 4 para). U `spoj/analiza/opseg*.py` važi tumačenje „sa gornjom“ (istorija: opsezi sa procenom ≥ +20% povrat oko +47%, n=134). Prvih 9 igrača opsega: 5 od 9 u opsegu (procena 30–40%).
- **Ponavljanje igrača najviše oko 22% tiketa (Nikola: „definitivno mora manje, možda i manje od 25%“).** U `optg7.py` parametar `maxpct` (podrazumevano 0,22) seče granicu svakog igrača bez obzira na težinu. Za to treba širi bazen (više igrača sa težinom 0,4) ili manje dugih tiketa.
- 19.11. minusi: nijedan dobitni od 74 iako po mestima 68% (asistencije 88%, skokovi 49%); pali su igrači sa 23 tiketa (Nunn, Washington, Wright). Parovi na 18+ tiketa 10/16, na 10–17 tiketa 9/12.

## 20.11.2026: dugo odsutni i raspored po dužinama (Nikola)
- Izostanak igrača koji ne igra već 5 ili više utakmica tima zaredom (sezonska povreda, svađa, duga pauza: Mike James, Dorsey, Deck, Montero) više se ne računa u filter izostanaka (`spoj/signali.py`, `DUGO_ODSUTAN = 5`). Tim se navikao bez njega.
- Raspored po dužinama: osmice što ravnomernije (ponavljanje ispod 20%) da na loš dan ne padnu sve i da redovno donose povraćaje; veći tiketi (desetke) sa više ponavljanja najjačih, kao bonus.
- Plan za 20.11. (duplo kolo, izuzetak): 5.000 din = 80 osmica + 20 desetki po 50; ubacuju se i igrači koji su blizu praga modela; ostatak za opsege.
- Statistika timova (Admiral, sva kola, minusi naspram tržišta): igrači Zvezde 61% (+11,8; skokovi 64%, asistencije 64%), najbolji tim u ligi; protiv odbrane Zvezde 57% (+7,9). Igrači Barse 46% (−3,2, među najgorima), ali protiv odbrane Barse 56% (+6,4). Odmor do 2 dana: minusi 51,9% naspram 55,6% sa 4+ dana (n=393), dakle u duplom kolu minusi ne prolaze češće.
- 20.11.: desetke smeju 3 para iz dve utakmice (3+3+2+2); Barsa–Zvezda ulazi uprkos svežim izostancima (Zvezda punom težinom, Barsa manjom).

## 20.11.2026: ishod (kolo 13, dan 2)
- Minusi 0/60 (bez povraćaja). Cela Admiral ponuda ispod 59/115 (51%, asistencije 9/24): loš dan za minuse. Model po proceni: ≥0,62 21/31 (68%), 0,54–0,62 19/49 (39%). Naš plan: jedinstveni 29/60, po mestima 265/508 (52%). Ravnomernost sa tačno 2 para po utakmici na 4 utakmice traži oko 13 igrača po utakmici, pa ulaze igrači blizu praga, a oni su danas pali. Na danima sa 4 utakmice: manje osmica ili širi izbor samo do ~0,58.
- Opsezi 0/37. Naših 16 opsega 6 prošlo (ravnomerno +1,1 jed), cela ponuda 17/56 (−4,1); jezgro 1/4 (Vezenkov 14 na 15–20, Carlik Jones 21 na 15–20). Donja granica i dalje neproverena. Stevens nije igrao: pretpostavljeno vraćanje para, nepotvrđeno.
- Admiral bonus za 5 parova je 4% (ne 5%).

## 24.11.2026: opsezi, granice i preseci
- Admiral računa OBE granice opsega (Nikola 24.11.: „donja granica se računa, naravno“; Hifi 15 na 15–20). Za procenu opsega važi samo „obe“ (lo ≤ poeni ≤ hi); stroga varijanta se više ne koristi.
- Preseci: rizične igrače i broj tiketa navoditi SAMO za žive tikete (bez promašaja); koliko je pali igrač bio na tiketima koji su već pali nije bitno.
- Ponavljanje se broji po STAVCI (igrač+stavka): jedna stavka do ~18%, igrač ukupno sme više (optg7: maxpct po stavci, maxpct_igrac po igraču). Isti igrač ne može dva puta na isti tiket (Admiral ne dozvoljava). Slabiji igrači kao dopuna na 1–3 tiketa su poželjni.
- Do 3 para po utakmici je u redu (istorija: parovi iz iste utakmice praktično nezavisni; izuzetak dva ispod poena iz istog tima 0,97).

## 24.11.2026: ishod (kolo 14, dan 1)
- Minusi 0/56; dva tiketa sa jednim promašajem (r14d1-06 Wright P, r14d1-29 Shorts A 7 na 6,5) → povraćaj po pravilu 800. Cela Admiral ponuda ispod 103/175 (59%, ravnomerno +23,8 jed): dobar dan za minuse, a naš izbor 47/80 (59%), po mestima 292/501 (58%) – samo na nivou ponude.
- Model po proceni: ≥0,62 24/39 (62%), 0,58–0,62 19/37 (51%). Drugi dan zaredom pojas 0,58–0,62 ispod proseka ponude (20.11. 0,54–0,62 39%). Predlog za sledeće kolo: pojas 0,58–0,62 sa težinom ~0,4 umesto 0,7, a širinu (manje ponavljanje) dobijati iz ≥0,62 iz svih utakmica i dopunskih igrača na 1–3 tiketa.
- Opsezi: 1/18 dobitan (T4: Shorts 15 na 10–15, Yabusele 10 na 5–10, Hifi 15, Nwora 12 → ~7.546). Naših 18 opsega 9 prošlo (50%, ravnomerno +8,2 jed), cela ponuda 36/116 (31%, −9,0): izbor opsega drugi dan zaredom bolji od ponude. T17 pao samo na Shieldsu (26 na 15–20).
- Dan: uloženo 6.000, vraćeno ~8.346 (plus ~2.346), sve zahvaljujući opsezima.

## 25.11.2026: zašto tiketi ne prolaze (istorija 1.573 tiketa, `arhiva/kola/r14d2/ist.py`, `ist2.py`)
- Parovi po mestima 56,5% (kvota 1,90, nula 52,7%); od 5.11. 56,9%. Kvalitet parova se nije pogoršao.
- Osmice: dobitna 1 od ~134 (0,75%). Od 5.11. 314 osmica, očekivano ~3,5 dobitnih, stvarno 0 (nesreća, ~3%).
- Isti parovi iz odigranih osmica na kraćim tiketima (sve kombinacije): 4 para 1 od 9 (+42%), 5 parova 1 od 17 (+48%), 6 parova 1 od 32 (+52%), osmica +44% bez povraćaja (povraćaji su do sada ~13% uloga osmica). Od 5.11.: 4 para +40%, 5 parova +39%, osmice −100% (+ povraćaji). Isti očekivani povraćaj, mnogo manje kolebanje → predlog: deo budžeta na petice.
- Opsezi: 65 tiketa, ulog 5.732, isplata ~35.077 (2 dobitna) – najbolji deo, ali mali uzorak.
- 25.11.: Admiral NE dozvoljava kombinovanje opsega poena (Specijali) sa poenima/skokovima/asistencijama na istom tiketu – opsezi uvek posebni tiketi.

## 25.11.2026: ishod (kolo 14, dan 2) – prva dobitna osmica posle 5.11.
- Plan: 15×7 (113), 40×8 (100), 10×10 (50); stavka ≤9 (14%), igrač ≤13 (20%), težine skoro ravne (najbolja stavka + 0,1 po dodatnoj), filtrirani timovi po 5–6.
- Ishod: r14d2-48 prošla (30.590), 6 tiketa sa jednim promašajem (povraćaj ~1.778). Cela ponuda 54%, naš izbor 57% (po mestima 56%).
- Poređenje rasporeda sa nasumičnim rasporedom istih parova (`/tmp/cmp_dani.py`, kopija u arhiva/kola/r14d2): 20.11. (stavka do 28%) stvarno 0 čistih/0 sa jednim prema 0,28/2,1 nasumično; 24.11. (do 18%) 0/2 prema 0,57/3,3; 25.11. (do 14%) 1/6 prema 0,74/4,4. Ravniji raspored je jedini dan iznad nasumičnog – u skladu sa Nikolinom idejom, ali 3 dana je mali uzorak.
- Cena ravnomernosti: pojas procene <0,54 bio je na 91 mestu i prošao samo 38%. Predlog: stavke <0,54 ograničiti na ~4–5 tiketa, a mesta popuniti širim izborom igrača.
- Filtrirani timovi (Real, Baskonija, Partizan) u celoj ponudi ispod 23/42 (55%), isto kao ostali (54%) – filter danas nije pomogao; pratiti.
- Opsezi: naših 45 prošlo 22% (−13,7 jed) prema 32% cele ponude – loš dan za model opsega.
- 26.11.: r14d2-48 isplaćen 29.728 umesto 30.590 po kvotama iz plana – verovatno pale kvote između plana i uplate (stvarna kvota ~256,3 uz bonus 16%). Bonus za osmice ostaje 16%; pravu isplatu upisivati iz naloga.

## 3.12.2026 (r15d1, prvo kolo posle reprezentativne pauze)
- Struktura (Nikola): 50 osmica × 100, 20 desetki × 50, 10 dvanaestica × 50 = 6.500; 1.500 za opsege. Bez petica i sedmica.
- Novo u optg7: "cap_stavke" {"Ime|S": n} – posebna granica po stavci. Slabe stavke (mix 0,50–0,54) najviše 4 tiketa,
  dopuna iz filtriranih timova najviše 3; dopuna više ne podiže težinu igrača (r15d1/b03.py).
- 720 mesta na 87 igrača = prosek 8,3 po igraču, pa granice 10/8 nisu izvodljive (kapacitet 0,92×); uzeto igrač 12 (15%),
  stavka 10 (12,5%), tol 0,6 → kapacitet 1,09×. Raspored je skoro ravan: 43 stavke na 10 tiketa.
- Filtrirani timovi (≥35 min izostanaka): RED (Chris Jones ručno van + Izundu + Djurisic = 38), BAS, ULK, MAD, BAR.
- Ručno: Jared Butler težina 0,5 i najviše 4 tiketa (2 utakmice ove sezone, bez Jonesa više minuta).
- Seed 22, 400 s; tržište: 0,19 dobitnih tiketa, 1,6 sa jednim promašajem (model: 1,4 i 6,7).
- 13:14 Nikola: Payne P spušten na 13,5 (@1,92); na 4 tiketa (12, 26, 27, 32) Payne nije odigran, pa su to sedmice (ispravka 23:35),
  ostalih 6 odigrano sa 13,5 (14, 17, 30, 31, 33, 40). Ostali tiketi odigrani: 76 od 80 (6.100 din).
- Opsezi: Admiral 47 igrača (`baza/ponude/admiral/2026-12-03_opseg_poena.txt`, šifre `_opseg_sifre.json`), šabloni
  kao ranije (Payne ostao na šablonu za 14,5: 5-10 @5,50). Bazen EV ≥ +12% (obe granice), u filtriranim timovima bez opsega
  ispod granice osim za igrače čiji su poeni u izboru (izbačeni Feliz, Horton-Tucker, Shields, Lawson 5-10, Robinson 10-15).
  15 × 4 opsega × 100, stavka i igrač najviše 3 tiketa, najviše 2 iz utakmice i 1 iz tima (r15d1/opseg03.py, seed 52).
- ISHOD 3.12.: nijedan čist tiket; 3 sa jednim promašajem (povraćaji ~600: r15d1-25 300, -42 200, -50 100 – kod 42 i 50 po
  jedan igrač nije igrao, pa preostala kvota pada ispod 70/50). Cela ponuda minusa 107/202 (53%, ravnomerno +2,9 jed);
  naš izbor po mestima 367/666 (55%); nivo ≥0,62 54%, 0,58–0,62 62%, 0,54–0,58 49%, <0,54 48%, dopuna iz filtriranih 62%.
  Filtrirani timovi 55% prema 52% ostali (filter opet ne pomaže). Po utakmici: BAS-TEL 75%, MAD-BAR 37%, HTA-MIL 40%.
  Nasumično raspoređeni isti parovi: 0,54 čista i 3,6 sa jednim (stvarno 0 i 3).
- Provera korelacije (r15d1/korelacija.py, 12 dana, nasumični tiketi od 8 iz cele ponude): najviše 2 po utakmici 0,57% čistih,
  bez ograničenja 0,58%, 2 utakmice × 4 0,52% → slaganje iz iste utakmice ne pomaže; ograničenje po utakmici ne smeta.
- Opsezi 3.12.: cela ponuda 44/130 (34%, +8,9 jed), naš bazen 6/29 (21%, −8,0). Dva dana zaredom naš izbor opsega je ispod cele
  ponude (25.11. 22% prema 32%); prošli su skoro samo gornji opsezi (10-15, 15-20, 20-25), a naši su uglavnom 5-10 ispod granice –
  model poena naginje ka „ispod“, pa opsezi nasleđuju tu pristrasnost.
- Sajt 3.12.: svih 5 predloga prošlo (+3,80 jed); povučeni Carter i Nwora bi prošli, Umude ne bi.

## 4.12.2026: provera modela i slaganja (spoj/analiza/model_2026-12-04/IZVESTAJ.md)
- Skokovi: model ih bira naopako (mix ≥ 0,62 → 50%, < 0,54 → 57%); odigrani skokovi od 17.11. 44,1% (953 mesta).
- Najboljih 40 P/A po danu 59,6% prema 50,9% za ostale P/A, svih 8 dana (12.11.–3.12.); filter izostanaka ne pomaže.
- Ishodi nezavisni (korelacija ≈ 0 za tim, utakmicu); raspored menja samo kolebanje, ne očekivani broj dobitnih.
- Ispravka testa rasporeda: stari nasumični test je dozvoljavao istog igrača dvaput na tiketu; pošten test (bez duplikata)
  od 27.10.: stvarno 4 čista prema 8,8, sa jednim promašajem 52 prema 52,5.
- Predlog (čeka Nikolu): bez skokova, samo najboljih ~40 P/A, broj osmica ≈ 0,75 × broj dobrih stavki, bez dvanaestica,
  stavka/igrač do ~25%, filter izostanaka bez izbacivanja, opsezi na pauzi.
- 4.12. greška: 12 kasnijih pojačanja bez pozicije (roster od 7.11.) -> model ih vodio kao krila; Evans A ispod 2,5 precenjen
  (mix 0,713, posle ispravke 0,554) i bio na 18 od 42 tiketa. Zaštita: izbor.py staje (izlaz 3) ako ijedan izabrani igrač
  ima utakmice u bazi, a nema poziciju; predlozi.py takve predloge ne objavljuje; build.py upozorava.
- 4.12. ishod (r15d2, analiza: arhiva/kola/r15d2/analiza04.py): 0 od 42 čistih, jedan promašaj samo r15d2-03 (8 nogu, 2 vraćene)
  i četvorka #42. Stavke iz izbora 11/24 (46%; pcal očekivao 13,5, tržište 11,9); cela ponuda: A ispod 35% (tržište 48%),
  P 51% (50%), S 59% (48%). Šest stavki sa po 17 od 39 tiketa palo (Valančiunas 18, Edwards 22, Fournier 18, Wilbekin 13,
  Nunn 18, Joseph A 4). Pre utakmica očekivano 0,62 dobitna tiketa: na danu sa 3 utakmice nula je najverovatniji ishod.
  Mills i Crowder nisu bili među 12 ASVEL-a (sastav se objavljuje sat pred utakmicu) -> parovi vraćeni, kvota 1;
  povraćaj r15d2-03: Admiral NIJE dao povraćaj (6.12. Nikola) -> pravilo: povraćaj traži bar 7 VAŽEĆIH parova (vraćen par se ne broji). Opsezi 0/3 (3.12. 0/15).
  Presek: igrač kog nema među 12 u objavljenom zapisniku = vraćen; 40,0 min i nije nerešeno = kraj (dok API piše Live).
  Novac 3.12.-4.12.: uloženo 12.699 (minusi 10.899 + opsezi 1.800), vraćeno ~800 (povraćaji). Od 27.10. minusi -34%,
  a noge od 17.11. prolaze 54,9% uz kvotu 1,92 (+5% po nozi): gubitak je raspored ishoda osmica, ne slab izbor nogu.
  Predlog: na danima sa 3 utakmice manji budžet (do ~1.500), bez opsega dok se ne pokaže da izbor opsega prati meni.

## Od 6.12.2026: ravnomeran plan iz izbora (minusi/analiza/2026-12-06/IZVESTAJ.md, odluke Nikole 6.12.)
- Ponavljanje je bio glavni problem; vraća se ravnomerna raspodela (pravilo od 14.11. i 19.11.); pravila od 4.12. sa
  stavkom do 45% tiketa se ukidaju. FOKUS JE ČIST TIKET; povraćaji su nuspojava i ne jure se; bez jurenja veće kvote
  i bez rasporeda po kvoti; kvote na tiketima izbalansirane (ni sve niske ni sve preko 2). Desetke ostaju, iz istog izbora.
- Alat: `python3 minusi/optimizer/ravnomerno.py <sel_sve.json> --kolo N --osmice X --desetke Y [--ulog8 100 --ulog10 50]
  [--van "Ime,..."] --izlaz minusi/planovi/plan_admiral_..._DDmes.txt` (format pomoćnika v3).
  Pravila u alatu: P/A, kvota >= 1,65, bez 'granica podignuta', jedan igrač jedna stavka (najverovatnija), kalibrisana
  procena >= 0,55, SVE jake stavke (od 10.12.; Nikola: 22-25% je mnogo; ranije samo najjačih 37/46 za ~22%),
  svaka stavka isti broj puta (±1), najviše jedan par ispod 1,70 po tiketu, pa blago izjednačavanje ukupnih kvota
  (očekivani broj čistih se pri tome ne menja). Na malim danima (3 utakmice, ~25 jakih stavki) ponavljanje je ~33% i
  alat to javi: tada manje tiketa (manje novca na riziku), ne slabije stavke.
- Zašto procena >= 0,55 (spoj učen kroz vreme, kola 8-15, P/A): ispod 0,50 48%, 0,50-0,52 44%, 0,52-0,55 51%,
  0,55-0,58 57%, 0,58-0,62 59%, 0,62+ 64%.
- Desetke iz lošije polovine (van izbora): 17.11.-4.12. −39% prema +105% iz izbora (sim_desetke.py) -> ne.
- Udeo ponavljanja pri ravnomernom rasporedu = dužina tiketa / broj stavki (ne zavisi od broja tiketa).
- Forma (m4_forma.py): manja težina (DR 0,9) bolja na svim ishodima i na najboljoj četvrtini u obe polovine, ali malo
  slabija prema kvotama; razlike u granicama slučajnosti -> NE menja se (Nikola: samo ako se pokaže bolje); ponoviti posle kola 16.
- Asistencije: spoj (učen na svim stavkama) bira kao tržište (59%) uz veću kvotu -> bez promene.
- Sajt bez promene: Nikola nikad ne stavlja više od 6 predloga, i to samo kad ima igrača (sada: do 4 MINUS + do 2 PLUS,
  bez dopune do minimuma); uslov slaganja minus-modela ostaje.
- Rang po vrednosti i guranje ostatka kvote >= 100 (5× povraćaj) su isprobani 6.12. i ODBAČENI (Nikola).
- 10.12. (kolo 16, dan 1): 44 jake stavke -> jedan igrač na 8/44 = 18% osmica (sa 37 stavki bilo bi 22%), bez gubitka.
  Niže ponavljanje = niži prag = slabije stavke (25 osmica, očekivano čistih po modelu / po stvarnoj prolaznosti razreda):
  0,55 -> 18%, 0,30/0,29; 0,54 -> 15%, 0,28/0,24; 0,53 -> 12%, 0,25/0,21; 0,52 -> 10%, 0,23/0,19. Upitni (Obst, Moneke) van.
- 10.12. (Nikola): bitno je da se STAVKA ne ponavlja; isti igrač sme sa više stavki na različitim tiketima (ukinuto
  „jedan igrač jedna stavka“); skokovi dozvoljeni, ali manje. ravnomerno.py sada pravi slojeve: A = P/A sa procenom >= 0,55
  (sve stavke, i više po igraču), S = skokovi samo po tržištu (fer ispod >= 0,53; cela ponuda 0,53-0,56 -> 59,8%), po želji
  B = P/A 0,53-0,55 (~51%). Svaki tiket istog sastava (osmica: 7 A + 1 S), u sloju ravnomerno, zamene za kvote samo u sloju.
  10.12., 40 osmica + 12 desetki: A 54 stavke (svaka na 5-6 od 40 osmica, 15%), S 10 (4 od 40, 10%); očekivano čistih 0,48.
  Zvezda po Nikoli (--igra Weiler-Babb, Djurisic, Miljenovic, Kramer; Jones se vraća): fali 27 min umesto 62.
  Carter van bazena (dobija Batlerove minute kao plej -> ispod rizičnije); upitni Obst i Moneke van.

## Od 22.12.2026 (revizija)

- Pre `izbor.py` uvek osvežiti izveštaj: `python3 procene/skripte/povrede.py --kolo N`, i proslediti `--povrede procene/podaci/povrede.json`.
  `izbor.py` staje (izlaz 4) ako je izveštaj stariji od dana pre utakmica (`--stari-izvestaj` samo svesno).
- `povrede.py` više ne čita odmor u domaćem prvenstvu kao „upitan“.
- Nalazi i predlog novih pravila (čeka potvrdu): `minusi/analiza/2026-12-22_REVIZIJA.md`.

## Od 23.12.2026 (Nikolina odluka)

- Cilj je da dođe bar jedan čist tiket (bolje jedan od 15.000 nego nijedan od 20.000). Zato stavke i dalje biramo po proceni
  (predlog (a), procena × kvota, otpao: malo smanjuje šansu za bar jedan čist).
- Novo pravilo (b): najviše jedna slaba stavka (procena ispod 0,54) po tiketu. Plan: `minusi/optimizer/sastav_v.py --slab-kapa`
  (ostalo kao `sastav.py`: prag 0,53, A ≥ 0,56, kapa igrač, ≤2 po utakmici na osmici, ≤3 na desetki, jedan par ispod 1,70).
- Zabrana poena ispod 1,80 (predlog 2) i tvrd prag 0,55 (predlog 1) odbijeni.
- Povraćaj (potvrđeno 23.12.2026): kvota prošlih parova 96,7 dala je 3× (300 na 100), ne 5×; 5× tek od oko 99.

## Od 31.12.2026: manje parova iz utakmica sa visokim zbirom (Nikola se složio)

- Provera: `minusi/analiza/2026-12-31/IZVESTAJ.md` (`zbir.py`, `pravilo_test.py`). Efekat je mali, ali u dobrom smeru.
- Pre plana: `python3 -I minusi/optimizer/visoke.py --dan <datum> [--totali baza/ponude/admiral_totali/<datum>.json]`.
  - Totali: Admiralov glavni zbir po utakmici, JSON `{"IST-BAR": 171.5, ...}` (ključ kao `g` u bazenu: domaćin-gost, kodovi kluba).
    Čitati iz Chrome-a sa Admiralove stranice košarke (Evroliga) na dan utakmica; ako nema, `visoke.py` koristi našu procenu (slabija).
  - Visoka = najviše trećina utakmica dana, bar 4 poena iznad medijane dana; samo u danu sa bar 5 utakmica.
- U `sastav_v.py` dodati `--visoke "<iz visoke.py>"`: procena stavki iz tih utakmica −0,02 (`--visoke-umanji`), na osmici najviše 1 par
  iz takve utakmice (`--visoke-kapa`), na desetki najviše 2 (`--visoke-kapa-10`). Manja kapa važi samo kad zbir kapa po utakmicama
  ostavlja bar 2 mesta viška; inače ostaje samo umanjenje.
- `mc.py` ne zna za umanjenje, pa simulacija za takve dane malo precenjuje šansu.
