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

## 13:41 — Sterling Brown P spuštena 8,5 → 7,5
- Bio na tiketima 14, 15, 26, 28, 30, 38, 50, 59, 65, 67. Tiket 14 odigran bez njega (7 stavki).
- Zamene: 15 Hoard P 7,5; 26 Sako P 6,5; 28 Clyburn P 11,5; 30 Tubelis P 13,5; 38 Okobo A 4,5; 50 Shields P 11,5; 59 Luwawu-Cabarrot P 11,5; 65 Waters A 4,5; 67 Maledon P 17,5.
- `minusi/planovi/plan_admiral_70_17dec.txt` je sada plan kako se igra (svih 70); `_od15` su samo neodigrani tiketi 15–70.

## 13:50 — Admiral skinuo igrače Reala
- Odigrani tiketi 1–15. Tiketi bez Reala (17, 19, 28, 35, 36, 43, 45, 47, 68) u `plan_admiral_17dec_bez_reala.txt`; ostali (46) u `plan_admiral_17dec_sa_realom.txt`, čekaju povratak ponude.
- 13:53 odigrano i 9 tiketa bez Reala. Ukupno odigrano 24 tiketa: 1–15, 17, 19, 28, 35, 36, 43, 45, 47, 68 (tiket 14 sa 7 stavki, bez Browna) = 2.350 din (ranije pogrešno 2.250).

## 14:10 — vesti o Realu (zašto su igrači skinuti)
- Luwawu-Cabarrot: uganuće desnog skočnog zgloba, ne igra protiv Valencije (OKDiario 13:24). Na odigranim tiketima 4 i 11 → stavka se poništava.
- Abalde, Jantunen, Sarr upitni (La Razón). Procida ranije izostao zbog virusa.
- TLC i Jantunen dodati u van.txt. Kad se Real vrati, 46 neodigranih tiketa se pravi ponovo iz nove ponude (povišene granice ne ulaze).

## 14:15 — nova ponuda (`baza/ponude/admiral/2026-12-17_b.json`), Real i dalje van ponude
- Promene prema 13:27: Brown P 8,5→7,5; Kabengele P 13,5→14,5 i Mirotić S 2,5→3,5 (podignute, van); Bryant P 15,5 kvota 1,80→1,92 (filter „granica podignuta“, van).
- Ostatak bez Reala: `ravnomerno.py --min-p 0.53 --b-po-tiketu 0 --s-po-tiketu 0`, pa `b1415/uravnotezi.py` (zamene da se stavke ravnomerno rasporede i sa već odigranim tiketima).
- Brown (P 7,5, spuštena) izbačen kao i u jutarnjim zamenama.
- Predlog 20 osmica × 100 + 10 desetki × 50 = 2.500 (`plan_admiral_17dec_ostatak_30.txt`): najčešća stavka na 7 od 43 osmice (16%), očekivano čistih 0,23.
- Rezerva 27 + 19 = 3.650 (`_ostatak_46.txt`): 8 od 50 (16%), očekivano čistih 0,33.

## 14:25 — odigrano i 30 tiketa ostatka. Ukupno 54 tiketa = 4.850 din, upisano u aplikaciju kao r18d1-01..54 (fond dobitak).

## 17:58 — Real vraćen u ponudu (`2026-12-17_c.json`), Nikola pita šta još za 1.650
- Real: sve P granice podignute za 1 (Abalde za 2) → van po pravilu; ostaju samo Campazzo A 5,5 (1,70) i Tavares P 8,5 (1,92).
- I van Reala 16 stavki pomereno ka preko (Juzang, Horton-Tucker, Waters, Shorts, Valančiūnas...). Bazen 44 A stavke, skoro sve već na 8–10 od 54 tiketa.
- Dodatak 13 osmica × 100 + 7 desetki × 50 = 1.650 (`plan_admiral_17dec_dodatak_20.txt`), uravnoteženo sa 54 odigrana: najčešća stavka 9 od 56 osmica (16%). Očekivano čistih 0,15.
- Preporuka: ne igrati (isti igrači, dan bi bio 6.500 umesto dogovorenih 6.000).
- 18:03 Nikola traži više raznovrsnosti, i stavke sa podignutom granicom. Novi dodatak (`c1758/raznovrsno.py 0.52 13 7`): bazen 61 stavka (procena ≥ 0,52, uključene podignute; van samo TLC i Jantunen), svaka stavka na 3–4 od 20 tiketa, biraju se najmanje korišćene danas. 10 stavki prvi put danas (Real P, Kabengele P 14,5, Sako P 5,5, Brown P 7,5, Wainright, Blossomgame). Očekivano čistih 0,14.
