# Kolo 19, dan 2 (23.12.2026) — ponuda 14:14 (`2026-12-23_a.json`)

- 5 utakmica: DUB–PAN 17:00, ZAL–PAM 19:00, RED–BAS 20:00, TEL–IST 20:05, MIL–PRS 20:30.
- Povrede: `procene/skripte/povrede.py --kolo 19` u 14:14 (Eurohoops R19 + basketnews). Iz ponude upitan samo Ntilikina (van plana).
  Izostanci: TEL 68 min (Madar, Theis, Sorkin, K. Baldwin), BAS 55, PAN 50 (Yabusele, Hayes-Davis), PRS 49, DUB 49, IST 41.
- Bazen jači nego 22.12: P/A ≥0,53: 68 (57 igrača), ≥0,56: 41, ≥0,58: 18. Posle Ntilikine i kvota ispod 1,65: 63 (A 36, B 27).
- Stara pravila (Nikola još nije potvrdio nova): prag 0,53, kapa igrač 17%, ≤2 po utakmici na osmici, ≤3 na desetki, najviše jedan par ispod 1,70.
- Predlog 3.500: 30×8 po 100 + 10×10 po 50 (`plan_admiral_40_23dec.txt`): model 0,36 čistih, bar jedan 30%.
- Varijanta 6.000: 50×8 + 20×10 (`plan_admiral_70_23dec.txt`): 0,60 čistih, bar jedan 45%, stavka do 12/70.

## 14:40 — poređenje sa predlogom (a)+(b) (`sastav_v.py --vrednost --b 0.53`, `plan_admiral_40_23dec_novo.txt`)
- Isti bazen i prag 0,53, isti broj tiketa. Težina po proceni × kvota (A ako ≥ 1,06), kvota ≤ 2,20, najviše jedna slaba (< 0,54) po tiketu.
- Sada: 13 tiketa sa 2–3 slabe stavke, ispod 1,80 87/340, prosečna kvota 1,872, čistih 0,355, osmica med 16.980, vraćeno od čistih 6.540.
- Predlog: 0 tiketa sa 2+ slabe, ispod 1,80 77/340, kvota 1,880, čistih 0,343, osmica med 18.330, vraćeno od čistih 6.732.

## 14:22 — Nikola: cilj je bar jedan čist tiket → po proceni + (b) najviše jedna slaba po tiketu (`sastav_v.py --slab-kapa`)
- 20 tik. 1.750: bar jedan 17% | 30: 2.600, 23% | 40: 3.500, 30% | 50: 4.400, 36% | 60: 5.250, 42% | 70: 6.000, 46% (model).
- Poslati `plan_admiral_40_23dec_b.txt` i `plan_admiral_50_23dec_b.txt`.

## 14:35 — Nikola: raznovrsnost važnija, slabije stavke su u redu; budžet 5.000 (40×8 po 100 + 20×10 po 50)
- Simulacija (`mc.py`, ishodi po stavci, mala korelacija dana i utakmice) — bar jedan čist:
  40 tik.: prag 0,53 max 7 po igraču 27,8% | 0,52 max 6 26,9% | 0,50 max 6 26,7%
  60 tik.: prag 0,53 max 11 34,0% | max 10 33,7% | 0,50 max 9 33,3% | 0,45 max 8 31,8%
- Zaključak: slabiji igrači radi manjeg ponavljanja malo smanjuju šansu (gubitak od slabijih parova veći od dobitka od manjeg preklapanja); razlika mala.
- Sa 5 utakmica i 60 tiketa ima 520 mesta: sa 55 igrača ≥0,53 prosek 9,5 po igraču; ni cela ponuda (68 igrača) ne spušta ispod ~8.
- Plan 5.000: `plan_admiral_60_23dec.txt` (prag 0,53, kapa 10 po igraču, najviše 3 slabe po tiketu; bez kape je jedan tiket imao 6 slabih). Simulacija 33,8% bar jedan, 0,55 čistih.
