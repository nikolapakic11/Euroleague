# 15.12.2026 (kolo 17, dan 1) — 40 osmica × 100 + 10 desetki × 50 = 4.500
- Ponuda 17:18 (baza/ponude/admiral/2026-12-15_a.json), 7 utakmica. Pomoćnik nije poslao 'el' (statistiku): raspored, klubovi i
  tmap dodati iz baza/games.json (ponuda_sa_rasporedom.json); odbrana timova ostaje iz aplikacije (11.12.).
- Povrede osvežene 17:20 (basketnews, kolo 17). Van: povređeni i upitni za 14 timova (van.txt).
- Nikola: budžet 4.500, sve utakmice, raznovrsnost, za više tiketa slabiji parovi.
- Plan: ravnomerno.py sel_sve.json --kolo 17 --osmice 40 --desetke 10 --ulog8 100 --ulog10 50 --min-p 0.545 --min-p-b 0.53
  --b-po-tiketu 1 --b-samo-desetke --s-po-tiketu 0 --van "$(cat van.txt)" --seme 1
  73 stavke A (svaka na 4-6 od 50 tiketa, ~12%), 10 B u desetkama, bez skokova (5 od 6 dobrih skokova na 1,65 sudara se sa pravilom
  „najviše jedna ispod 1,70“). Osmice 125-154, desetke 485-556; očekivano čistih 0,43 + 0,03.
- 17:27 Admiral spustio Ulanovasa na P 3,5: na tiketima 9, 14, 19, 23, 24 i 46 zamenjen (Bello A 3,5, Warren P 12,5, Joseph P 9,5, Ward P 10,5, Shorts A 5,5, Strazel P 11,5); plan ažuriran.
- Ishod: 0 čistih, 9 sa jednim promašajem (procena povraćaja ~2.350), sloj A 69,4%. Analiza: minusi/analiza/2026-12-15/IZVESTAJ.md.
