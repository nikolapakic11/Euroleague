# Kolo 20, dan 2 (30.12.2026) — ponuda 16:10 (`2026-12-30_a.json`), budžet 5.000 + 300 (povraćaj r20d1-05)

- 5 utakmica: IST–BAR 18:30, MUN–BES 20:00, ASV–OLY 20:00, VIR–MIL 20:30, PRS–RED 20:45.
- Povrede 16:11: iz ponude upitan samo Bruno Fernando (game-time) → van. Loyd (IST) nije otputovao, Bolmaro (MIL) van.
- Rosteri BAR/OLY/BES/PRS osveženi (Dainja, McKissic, Perry, Beaubois), build.py ponovo.
- Bazen: ≥0,53: 70 stavki (57 igrača), ≥0,56: 29, ≥0,58: 13.
- Najmanje ponavljanje (sastav_v.py, ≤3 slabe po tiketu), simulacija: 20+20 (3.000) max 7 → 21,7% | 30+20 (4.000) max 8 → 28,3% | 40+20 (5.000) max 10 → 33,5%.
- Opsezi (Chrome, 52 igrača → `baza/ponude/admiral_opsezi/2026-12-30_a.json`): vrednost ≥1,10 ima 15, opet uglavnom 5-10 ispod glavne granice.
  Predlog `plan_admiral_opsezi_30dec.txt`: 6 trojki (4×200 + 2×100) = 1.000, model bar jedan dobitan ~20%.
- Predlog budžeta 5.300: minusi 4.000 (`plan_admiral_50_30dec.txt`, 30+20, max 8) + opsezi 1.000 + 300 po želji.
- **Odigrano (16:25): plan 60** (`plan_admiral_60_30dec.txt`, 40 osmica × 100 + 20 desetki × 50 = 5.000), opsezi nisu igrani.
  Upisano u aplikaciju kao r20d2-01..60 (fond „novi“), verzija 1798644329-9f8d.
- Šifre utakmica: 197 IST–BAR 18:30, 196 ASV–OLY 20:00, 198 MUN–BES 20:00, 199 VIR–MIL 20:30, 200 PRS–RED 20:45. Uživo: `--planovi minusi/planovi/plan_admiral_60_30dec.txt`, `--sel /tmp/r20d2/sel_sve.json`, `--prefiks r20d2-`.
