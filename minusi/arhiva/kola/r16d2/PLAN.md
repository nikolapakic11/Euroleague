# 11.12.2026 (kolo 16, dan 2) — plan 30 osmica
- Ponuda: baza/ponude/admiral/2026-12-11_a.json (18:43; Dubai – Bešiktaš već počeo, Olimpijakos bez igrača u ponudi).
- Povrede osvežene 18:44 (eurohoops, kolo 16). Van: povređeni i upitni za PAN, OLY, VIR, TEL, PAR, BAR + Oshae Brissett
  (upitan, ime u izveštaju „o shae j brissett“). Barselona bez Puntera, Brizuele, Neba i Makoundoua.
- Izbor: izbor.py --najmanja 1.60 --sa-zatamnjenim --bez-filtera -> sel_sve.json
- Plan: ravnomerno.py sel_sve.json --kolo 16 --osmice 30 --desetke 0 --min-p 0.545 --van "$(cat van.txt),Oshae Brissett" --seme 1
  31 stavka A, svaka na 7-8 od 30 (25%); skokova po tržištu >= 0,53 sa kvotom >= 1,65 nema. Kvote 130-160, očekivano čistih 0,33.
  Sa 3 utakmice 15% ponavljanja nije moguće bez slabijih stavki (0,53 -> 39 stavki, 21%, očekivano 0,31).
- Fajlovi: minusi/planovi/plan_admiral_30_11dec.txt (100 din) i _50din.txt (50 din).
- Odigrano: 30 osmica po 100 (3.000 svežeg novca), upis upis11.py. Povraćaj 300 od 10.12. Nikola potrošio van igre.
- Dubai – Bešiktaš 103:82 (nije igran, kasna ponuda): Soccerbet glavne granice od 10:09 (dub_sb.json, model preko load/scrape/izbor
  -> sel_dub.json): cela ponuda ispod 20/33 (61%, očekivano 49%), poeni 9/17, asistencije 3/7, skokovi 8/9; procena >= 0,545: 7/8.
  Izveštaj o povredama za Dubai netačan (Bacon, Shengelia, Wright igrali).
