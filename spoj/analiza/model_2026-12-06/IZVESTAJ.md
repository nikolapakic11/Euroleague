# Test 2 (6.12.2026): minuti, forma, odbrana po poziciji, tempo, izostanci

Pitanje (Nikola): prosek je nebitan; da li bi bolje radio izbor zasnovan na očekivanim minutima, učinku po minutu,
izostancima i povratcima saigrača, tempu, odbrani protivnika po poziciji i formi?

Podaci: 3.499 Admiral granica (8.10.–4.12.), sve osobine samo iz utakmica pre dana. Ocena pošteno kroz vreme:
težine se uče na ranijim kolima, provera na kolima 8–15 (1.674 granice P/A). Mere: koliko varijanta dodaje tržištu
(log-gubitak) i prolaznost/povrat najboljih 25% po danu (kvota ispod ≥ 1,60). Skripte: m1_osobine.py, m2_ocena.py, m3_spoj.py.

Model procena već jeste „minuti × učinak po minutu × odbrana protivnika po poziciji × tempo“ (procene/skripte/model.py).

| P/A, kola 8–15 | dodaje tržištu | top 25%: prošlo | povrat |
|---|---|---|---|
| samo tržište | 0 | 55,5% | −1,7% |
| čist prosek stavke | +0,0005 | 56,5% | +1,4% |
| model procena (sada) | +0,0018 | 58,9% | +7,6% |
| minuti iz poslednje 3 utakmice | +0,0005 | 55,3% | −1,1% |
| skorašnji minuti + izostanci (naša procena) | +0,0020 | 58,9% | +7,7% |
| jača forma (DR 0,6, upola manje skupljanje) | +0,0011 | 57,5% | +4,1% |
| slabija forma (DR 0,9) | +0,0023 | 60,4% | +10,7% |
| dvostruka odbrana po poziciji | +0,0019 | 58,7% | +7,6% |
| dvostruki tempo | +0,0020 | 58,4% | +6,7% |
| model procena + STVARNI sastav (ko je igrao) | +0,0041 | 60,1% | +11,0% |
| SADA spoj (9 osobina, oba modela) | −0,0016 | 62,3% | +17,6% |

- Greška u minutima: sezonski prosek 4,17 min, ponderisano 4,18, poslednje 3 utakmice 4,43, medijana 5 4,38;
  + naša procena izostanaka 4,4–4,5 (gore), + stvarni sastav 4,12 (jedino bolje).
- Poeni: spoj (sada) top 25% 60,4% (+15,7%), po vrednosti 62,5% (+20,9%). Skokovi: ništa ne pomaže.
- ISPRAVKA (m5_asistencije.py): u m3 je spoj za asistencije bio učen SAMO na asistencijama (malo podataka) i zato loš.
  Učen kao u proizvodnji (sve stavke): bolja polovina asistencija po spoju 59,3% uz kvotu 1,87 (+9,1%), po tržištu 59,3%
  uz 1,77 (+4,1%); najboljih 25%: spoj 65,8% (+20,2%), tržište 66,7% (+11,6%). Asistencije ostaju po spoju.
- Minus-model sam od 8. kola ne dodaje (P/A −0,0003; poeni −0,0018); procene + minus gore nego samo procene.
- Sajt: MINUS kandidati kola 8–15 sa slaganjem minus-modela 57,9%, izbačeni 58,0% (spoj/provera/izvestaj.md) → uslov
  slaganja ne pomaže.

- Forma (m4_forma.py, mreža DR × K, po polovinama 8-11 / 12-15): DR 0,9 bolja verodostojnost svih ishoda i najbolja
  četvrtina (60,1% / 62,1% prema 59,1% / 58,7%), ali malo slabije prema kvotama; razlike u granicama slučajnosti -> bez promene.

Zaključak: prosek zaista ne vredi, ali ga modeli i ne koriste; forma i skorašnji minuti su uglavnom šum; najveći dobitak
je tačan podatak o tome ko igra. Predlozi: izbaciti uslov slaganja minus-modela na sajtu, povrede/sastav pre uplate;
forma i asistencije bez promene.
