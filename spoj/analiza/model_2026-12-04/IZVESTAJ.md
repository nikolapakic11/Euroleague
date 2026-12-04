# Model i slaganje tiketa: provera 4.12.2026.

Ponovljivo: `python3 spoj/analiza/model_2026-12-04/a1_model.py` … `a8_stabilnost.py` (izlazi `a*_rezultat.txt`).

Podaci:
- **D1:** sve stavke iz izbora dana 12.11.–3.12. (8 dana, 1.088 stavki). Procene su onakve kakve su bile tog dana, a ishodi su iz `baza/rows.json`.
- **D2:** svi odigrani tiketi iz aplikacije od 24.9. (1.718 tiketa, 15.159 nogu).

## Šta važi

1. **Admiral potcenjuje minuse.** Tržište bez marže kaže 48,9%, a prošlo je 54,0% (D1). Kola 4–14 pokazuju isto.
2. **Model pomaže, ali malo.**
   - AUC 0,544 prema 0,533 za samo tržište. Regresija: ishod ≈ tržište + 0,41·(mix − tržište), 90% interval 0,24–0,62.
   - Najboljih 30% po danu prolazi 59,6% (+10% po nozi), ostalo 51,7%.
   - Model je preoptimističan za oko 3 poena procenta: najboljih 40 ima srednji mix 0,625, a prošlo je 59,6%.
3. **Skokove model bira naopako.**
   - Skokovi sa mix ≥ 0,62 prolaze 50%, a oni sa mix < 0,54 prolaze 57% (D1).
   - Odigrani skokovi od 17.11. prolaze 44,1% (953 mesta, −13,5% po nozi). Poeni 56,8%, asistencije 62,3%.
   - U celoj ponudi skokovi ispod nisu loši (54%). Problem je izbor, ne tržište.
4. **Najboljih 40 P/A po danu bolje je od ostalih P/A svih 8 dana.** Ukupno 59,6% (+12,5%) prema 50,9% (−1,1%). Asistencije u tom delu prolaze 62,1%.
5. **Filter izostanaka ne pomaže.** U D1 filtrirani timovi prolaze 55,6%, a ostali 53,6%. U najboljih 40 je 61,3% prema 59,0%.
6. **Ishodi su nezavisni.** Korelacija je −0,009 za isti tim, −0,005 za protivnike i −0,007 za različite utakmice; za istog igrača sa drugom statistikom +0,087.
   - Raspored zato ne menja očekivani broj dobitnih tiketa, menja samo kolebanje.
   - Pošten test (isti igrač najviše jednom po tiketu): stvarno 4 čista prema 8,8 nasumično i 52 prema 52,5 sa jednim promašajem, za 15 dana od 27.10.
   - Raniji test je dozvoljavao duplikate, pa je precenjivao nasumični raspored (12,6).
7. **Dužine tiketa** (od 24.9.):

   | Dužina | Tiketa | Čistih |
   |---|---|---|
   | 8 | 940 | 8 |
   | 10 | 412 | 1 |
   | 12 | 149 | 0 |
   | 14 | 20 | 0 |

   - Sve se slaže sa računom za nezavisne noge.
   - 7 je slabije od 8 (bonus 11% prema 16%, isto pravilo povraćaja).
   - Za 11 i više nogu ne znamo da postoji povraćaj.
8. **Novac:**
   - Ukupno uloženo 148.088, vraćeno 196.749 (+33%).
   - Od 27.10. vraćeno je 57.466 na 82.437 uloženih (−30%).
   - Od 8 čistih osmica, 5 je iz prvog perioda.

## Proba predloga

Dani 12.11.–3.12. Osmice po 100, nasumično složene, prosek 60 slaganja. Pravila su birana na istim danima, pa je ovo gornja granica.

| Način | Tiketa | Noge | Čistih | Uloženo | Povrat |
|---|---|---|---|---|---|
| Kao sada (mix ≥ 0,50, sa skokovima, 60 dnevno) | 420 | 54,4% | 3,2 | 42.000 | +80% |
| Bez skokova, mix ≥ 0,50 | 420 | 55,7% | 3,7 | 42.000 | +108% |
| Najboljih 40 sa skokovima, 30 dnevno | 210 | 56,7% | 1,8 | 21.000 | +64% |
| **Najboljih 40 bez skokova, 30 dnevno** | 210 | 60,2% | 3,5 | 21.000 | +244% |
| Najboljih 30 bez skokova, 20 dnevno | 140 | 60,3% | 2,5 | 14.000 | +258% |

## Predlog

1. **Bez skokova na tiketima** (kao na sajtu), dok se ne napravi poseban model za njih.
2. **Na tikete idu samo najbolje P/A stavke dana** (oko 40 na danu sa 7 utakmica, mix oko 0,58 i više).
   - Broj tiketa prati broj dobrih stavki: otprilike 0,75 × broj stavki osmica.
   - Na dan od 7 utakmica to je oko 30 osmica, a na dan od 3 utakmice 10–15.
3. **Osmice su okosnica.**
   - Desetke samo kao mali dodatak po 50.
   - Dvanaestice i duže izbaciti: nijedna nije prošla, a nemaju povraćaj.
4. **Stavka i igrač smeju na oko 25% tiketa.** Raspoređivanje ne podiže broj dobitnih tiketa, a punjenje slabim nogama ga spušta.
5. **Filter izostanaka ne izbacuje.** Ostaje kao informacija.
6. **Procene za očekivanja se kalibrišu:** p ≈ tržište + 0,4·(mix − tržište).
7. **Opsezi na pauzi.** Naš izbor je dva dana zaredom ispod cele ponude (22% prema 33%).
