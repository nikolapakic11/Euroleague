# Kolo 20, dan 1 (29.12.2026) — ponuda 13:46 (`2026-12-29_a.json`)

- 5 utakmica: ULK–PAN 18:45, HTA–TEL 20:00, BAS–PAM 20:30, PAR–ZAL 20:45, MAD–DUB 21:00.
- Povrede (`povrede.py --kolo 20`, 13:47): iz ponude upitni van — Sylvain Francisco (nije otputovao, let na dan utakmice), Jasiel Rivero (doubtful), Lamar Stevens (game-time).
  Izostanci: MAD 72 (Campazzo, Luwawu-Cabarrot...), PAR 67, PAN 62, DUB 47, TEL 39, BAS 36.
- Bazen slabiji (kao 22.12): P/A ≥0,53: 61 (52 igrača), ≥0,56: 23, ≥0,58: 12.
- Nikola: samo osmice po 100 i 20 desetki po 50; akcenat na što manjem ponavljanju igrača.
- Najmanje moguće ponavljanje (sastav_v.py, najviše 3 slabe po tiketu, ≤2/utakmici na osmici, ≤3 na desetki) i simulacija (mc.py):
  20 osmica (3.000): prag 0,53 max 8 → 22,6% | 0,52 max 7 → 21,4% | 0,50 max 7 → 21,2%
  30 osmica (4.000): 0,53 max 9 → 28,1% | 0,52 max 9 → 27,8% | 0,50 max 8 → 27,1%
  40 osmica (5.000): 0,53 max 11 → 32,9% | 0,52 max 10 → 32,6% | 0,50 max 10 → 32,0%
- Poslato: `plan_admiral_40_29dec.txt` (20+20, prag 0,52, max 7), `_50_` (30+20, max 9), `_60_` (40+20, max 10).
- Ispravka: za 30 osmica prag 0,53 i 0,52 daju isto (max 9), a 0,53 ima manje slabih (85 prema 116 mesta) → `_50_` = prag 0,53.
  Za 20 osmica: `_40_` = prag 0,53 max 8 (66 slabih mesta, 12 tiketa sa 3 slabe); `_40_..._max7` = prag 0,52 max 7 (97 slabih, 24 tiketa sa 3).

## 15:15 — Nikola odigrao `plan_admiral_40_29dec_max7.txt` (20×8 + 20×10 = 3.000); dopuna 10 osmica po 100 (1.000)
- Nova ponuda 14:15 (`2026-12-29_b.json`, el preuzet iz _a): podignute granice Valančiūnas P 12,5→13,5, Bryant P 14,5→15,5, K. Hayes P 8,5→9,5 (van dopune).
  Valančiūnas P 12,5 je na 7 odigranih tiketa — proveriti sa kojom granicom je ušao.
- `dopuna10.py` → `plan_admiral_10_29dec_dopuna.txt`: prednost igračima najmanje korišćenim u odigranom planu, 8 novih igrača (procena 0,50–0,52),
  ukupno sa odigranim najviše 8 tiketa po igraču, isti par igrača najviše 2 puta, ≤2 po utakmici, ≤1 ispod 1,70. Model: 0,077 čistih (~7%).

## 15:18 — opsezi poena (Admiral, takmičenje 53223), 1.000 din
- Ponuda iz Chrome-a (getWebEventsSelections + betsAndGroups/46/1147/53223/<id>): 38 igrača → `baza/ponude/admiral_opsezi/2026-12-29_a.json`, šifre `baza/ponude/admiral/2026-12-29_opseg_sifre.json`.
- Procena: `minusi/analiza/2026-12-29/opsezi.py` (NB, obe granice uključene). Vrednost ≥1,10 ima 16 opsega, skoro svi „5-10“ ispod glavne granice (šablon kvota 3,1–5,5).
- `opsezi_plan.py` → `opsezi_predlog.json`: 6 trojki (4×200 + 2×100), svaka iz 3 utakmice, opseg najviše na 2 tiketa; model: bar jedan dobitan ~20%, prosečno nazad ~1.810. Francisco van.
