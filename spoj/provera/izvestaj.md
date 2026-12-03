# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 7957 (admiral, maxbet, mozzart, soccerbet), kola 4-14. Čist test (posle podešavanja minus-modela): kola 8-14. Rang se računa unutar dana.

## Admiral, kola 8-14: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 2076 | 53.9% | 1.92 | +2.6% |
| samo minus-model, najjačih 30% dana | 628 | 55.6% | 1.93 | +6.3% |
| samo procene, najjačih 30% dana | 628 | 57.2% | 1.96 | +11.1% |
| **oba se slažu (oba u najjačih 30%)** | 261 | 60.2% | 1.95 | +16.5% |
| minus da, procene ne | 367 | 52.3% | 1.91 | -1.0% |
| procene da, minus ne | 367 | 55.0% | 1.96 | +7.2% |

## Admiral, kola 8-14: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 2076 | 46.1% | 1.88 | -14.3% |
| minus-model okrenut, najjačih 30% ka preko | 614 | 45.6% | 1.90 | -14.0% |
| procene, najjačih 30% ka preko | 614 | 47.7% | 1.92 | -10.2% |
| oba se slažu za preko | 238 | 48.3% | 1.93 | -7.7% |

## Sve kladionice, kola 8-14: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 6655 | 54.8% | 1.91 | +3.5% |
| samo minus-model, najjačih 30% dana | 2004 | 58.2% | 1.91 | +10.3% |
| samo procene, najjačih 30% dana | 2004 | 57.5% | 1.95 | +10.9% |
| **oba se slažu (oba u najjačih 30%)** | 835 | 60.7% | 1.94 | +16.2% |
| minus da, procene ne | 1169 | 56.5% | 1.89 | +6.0% |
| procene da, minus ne | 1169 | 55.2% | 1.96 | +7.2% |

## Sve kladionice, kola 8-14: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 6655 | 45.2% | 1.88 | -16.4% |
| minus-model okrenut, najjačih 30% ka preko | 1990 | 45.5% | 1.89 | -15.0% |
| procene, najjačih 30% ka preko | 1990 | 47.7% | 1.92 | -10.4% |
| oba se slažu za preko | 816 | 48.2% | 1.92 | -8.8% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 5-7: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 833 | 55.7% | 1.94 | +7.7% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 211 | 63.0% | 1.77 | +12.2% |
| ranije, po vrednosti (verovatnoća × kvota) | 211 | 59.7% | 1.97 | +17.3% |
| novo: + 0,30·procene, po verovatnoći | 211 | 61.6% | 1.83 | +12.3% |
| **novo: + 0,30·procene, po vrednosti** | 211 | 59.2% | 2.00 | +18.0% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 8-14: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 1973 | 53.2% | 1.94 | +2.5% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 497 | 57.7% | 1.76 | +1.1% |
| ranije, po vrednosti (verovatnoća × kvota) | 497 | 54.5% | 1.98 | +7.5% |
| novo: + 0,30·procene, po verovatnoći | 497 | 57.7% | 1.80 | +3.7% |
| **novo: + 0,30·procene, po vrednosti** | 497 | 55.3% | 2.01 | +10.4% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-14

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 604 | 59.1% | 1.86 | +9.7% |
| **minus-model se slaže (msig ≥ 0.35)** | 341 | 58.7% | 1.85 | +7.9% |
| izbačeni (minus-model se ne slaže) | 263 | 59.7% | 1.88 | +12.0% |

