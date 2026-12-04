# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 9222 (admiral, maxbet, mozzart, soccerbet), kola 4-15. Čist test (posle podešavanja minus-modela): kola 8-15. Rang se računa unutar dana.

## Admiral, kola 8-15: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 2375 | 53.7% | 1.92 | +2.2% |
| samo minus-model, najjačih 30% dana | 719 | 56.5% | 1.93 | +8.2% |
| samo procene, najjačih 30% dana | 719 | 57.2% | 1.95 | +11.1% |
| **oba se slažu (oba u najjačih 30%)** | 306 | 59.8% | 1.96 | +16.1% |
| minus da, procene ne | 413 | 54.0% | 1.91 | +2.4% |
| procene da, minus ne | 413 | 55.2% | 1.95 | +7.5% |

## Admiral, kola 8-15: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 2375 | 46.3% | 1.88 | -14.0% |
| minus-model okrenut, najjačih 30% ka preko | 703 | 46.7% | 1.90 | -12.1% |
| procene, najjačih 30% ka preko | 703 | 48.1% | 1.91 | -9.7% |
| oba se slažu za preko | 269 | 48.3% | 1.93 | -7.8% |

## Sve kladionice, kola 8-15: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 7920 | 54.2% | 1.92 | +2.5% |
| samo minus-model, najjačih 30% dana | 2384 | 58.3% | 1.92 | +10.7% |
| samo procene, najjačih 30% dana | 2384 | 57.2% | 1.95 | +10.3% |
| **oba se slažu (oba u najjačih 30%)** | 994 | 60.5% | 1.94 | +15.6% |
| minus da, procene ne | 1390 | 56.8% | 1.90 | +7.1% |
| procene da, minus ne | 1390 | 54.9% | 1.96 | +6.4% |

## Sve kladionice, kola 8-15: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 7920 | 45.8% | 1.87 | -15.4% |
| minus-model okrenut, najjačih 30% ka preko | 2368 | 47.3% | 1.88 | -12.1% |
| procene, najjačih 30% ka preko | 2368 | 48.3% | 1.91 | -9.5% |
| oba se slažu za preko | 974 | 48.3% | 1.92 | -9.1% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 5-7: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 833 | 55.7% | 1.94 | +7.7% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 211 | 63.0% | 1.77 | +12.2% |
| ranije, po vrednosti (verovatnoća × kvota) | 211 | 59.7% | 1.97 | +17.3% |
| novo: + 0,30·procene, po verovatnoći | 211 | 61.6% | 1.83 | +12.3% |
| **novo: + 0,30·procene, po vrednosti** | 211 | 59.2% | 2.00 | +18.0% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 8-15: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 2264 | 53.1% | 1.94 | +2.4% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 570 | 57.2% | 1.76 | +0.1% |
| ranije, po vrednosti (verovatnoća × kvota) | 570 | 54.9% | 1.97 | +8.1% |
| novo: + 0,30·procene, po verovatnoći | 570 | 58.2% | 1.80 | +4.6% |
| **novo: + 0,30·procene, po vrednosti** | 570 | 56.1% | 2.01 | +11.8% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-15

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 780 | 57.9% | 1.86 | +7.5% |
| **minus-model se slaže (msig ≥ 0.35)** | 428 | 57.9% | 1.85 | +6.9% |
| izbačeni (minus-model se ne slaže) | 352 | 58.0% | 1.87 | +8.3% |

