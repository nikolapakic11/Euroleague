# 17.12.2026 (kolo 18, dan 1) — nacrt
- Ponuda 13:27 (baza/ponude/admiral/2026-12-17_a.json), 4 utakmice: HTA-ZAL 19:00, ULK-TEL i ASV-DUB 20:00, MAD-PAM 20:45. 'el' prazan:
  raspored iz baza/games.json (ponuda_sa_rasporedom.json).
- Povrede: izveštaj za 18. kolo još nije na Eurohoops. povrede.json = trenutni (Lo, Sirvydis upitni) + iz izveštaja 15.12. za današnje timove
  oni koji 15.12. nisu igrali (Nick Smith, Abalde, Jantunen, Rayman igrali -> nisu van).
- Nacrt: ravnomerno.py --kolo 18 --osmice 40 --desetke 10 --ulog8 100 --ulog10 50 --min-p 0.545 --min-p-b 0.53 --b-po-tiketu 1 --b-samo-desetke
  --s-po-tiketu 0: 48 stavki A, svaka na 6-7 od 40 osmica (~17%), osmice 116-145, očekivano 0,42 + 0,03, bar jedan čist ~30%.

## 13:36 — konačan dogovor (ponuda 13:27)
- 50 osmica × 100 din + 20 desetki × 50 din = 6.000 din, `ravnomerno.py --min-p 0.53 --min-p-b 0.52 --b-po-tiketu 1 --b-samo-desetke --s-po-tiketu 0 --seme 1`.
- 59 A stavki (svaka na 6–7 od 50 osmica, 14%) + 4 B samo u desetkama; bez skokova.
- Model: očekivano čistih 0,55, bar jedan čist 37%, parovi tiketa dele u proseku 1,08 stavki.
- Provera: sve kvote ≥ 1,65, najviše jedna < 1,70 po tiketu, nijedan igrač dvaput na istom tiketu.
- Ako stigne svežija ponuda pre 18:55, plan se pravi ponovo (`--ranija` ponuda 13:27).
