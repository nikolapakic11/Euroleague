# 16.12.2026 (kolo 17, dan 2) — 30 osmica × 100 = 3.000 (2.350 povraćaja od 15.12. + 650 svežeg)
- Ponuda: baza/ponude/admiral/2026-12-16_a.json (snimak 11:49). Nikolina „nova ponuda“ u 14:39 bila je isti snimak (isto vreme).
- Povrede osvežene 14:39: Joksimović postao upitan -> van (bio najjača stavka). van.txt = povređeni i upitni za BES, MIL, PAN, RED, BAS, BAR.
- Plan: ravnomerno.py sel_sve.json --kolo 17 --osmice 30 --desetke 0 --ulog8 100 --min-p 0.545 --s-po-tiketu 0 --van "$(cat van.txt)" --seme 1
  39 stavki A, svaka na 6-7 od 30 (najviše 23%), bez skokova (svi dobri na 1,65-1,67). Kvote 116-143, očekivano čistih 0,34,
  bar jedan čist ~24%; parovi tiketa dele u proseku 1,43 stavke, najviše 5. Svaki tiket ima stavku iz 18:00.
- 14:41 nova ponuda (2026-12-16_b.json, snimak 14:41): pomerene granice (Koloko P 8,5->7,5, Nwora P 15,5->14,5, Perrin P 13,5->12,5,
  Simmons P 9,5->10,5, Dotson P 6,5->7,5) i kvote (Weiler-Babb A 1,72->1,60, Jeffries P 1,78->1,93). Plan ponovo složen
  (izbor --ranija _a, sel_sve_b.json): 36 stavki, svaka na 6-7 od 30, kvote 121-151, očekivano 0,33, bar jedan čist ~23%.
  Izbačeni Jeffries, Koloko, Weiler-Babb A; Nwora i Perrin poeni na novim granicama.
- 14:51 Nikola: opseg poena igrača (Admiral, takmičenje 53223), budžet 2.000 (300 za trojke, 200 četvorke, 100 petice), najveća šansa.
  Ponuda pročitana iz Chrome-a (betsAndGroups po događaju) -> baza/ponude/admiral_opsezi/2026-12-16_a.json.
  Procena: minusi/analiza/2026-12-16/opsezi.py (NB raspodela, sredina iz kalibrisane procene ispod glavne granice, CV iz sezone).
  Tumačenje granica „5-10“ nepoznato: uže (5-9 ili 6-10) i šire (5-10 uključeno). Istorija: prosek 12-14 -> 5-9 poena 25%, 5-10 30%;
  prosek 6-8 -> 44% / 50%. Dva paketa (6 trojki × 300 + 1 četvorka × 200): najveća šansa (opsezi_sansa.json, bar jedan dobitak
  25-41%, prosečno nazad 1.140-2.140) i vrednost (opsezi_vrednost.json, 9-15%, prosečno nazad 2.900-5.400).
- 14:57 Nikola: obe granice opsega se računaju. Predlog (opsezi_predlog.json): 5 trojki iz A + trojka Duarte/Perrin/Carter 5-10 + četvorka iz A; bar jedan dobitak ~40%, prosečno nazad ~2.680 od 2.000, dobitak >= 10.000 ~5,6%.
- Ishod: r17d2-21 PROŠAO (~15.139), r17d2-30 povraćaj ~300, opsezi svi pali. Analiza: minusi/analiza/2026-12-16/IZVESTAJ.md.
