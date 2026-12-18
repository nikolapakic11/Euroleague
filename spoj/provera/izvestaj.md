# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 10611 (admiral, maxbet, mozzart, soccerbet), kola 4-18. Čist test (posle podešavanja minus-modela): kola 8-18. Rang se računa unutar dana.

## Admiral, kola 8-18: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 3180 | 53.5% | 1.91 | +1.5% |
| samo minus-model, najjačih 30% dana | 964 | 54.0% | 1.93 | +3.6% |
| samo procene, najjačih 30% dana | 964 | 54.6% | 1.95 | +5.8% |
| **oba se slažu (oba u najjačih 30%)** | 421 | 54.9% | 1.95 | +6.6% |
| minus da, procene ne | 543 | 53.4% | 1.91 | +1.3% |
| procene da, minus ne | 543 | 54.3% | 1.95 | +5.2% |

## Admiral, kola 8-18: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 3180 | 46.5% | 1.88 | -13.2% |
| minus-model okrenut, najjačih 30% ka preko | 942 | 47.1% | 1.90 | -10.8% |
| procene, najjačih 30% ka preko | 942 | 47.5% | 1.91 | -10.6% |
| oba se slažu za preko | 356 | 48.0% | 1.93 | -8.1% |

## Sve kladionice, kola 8-18: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 9309 | 53.6% | 1.91 | +1.4% |
| samo minus-model, najjačih 30% dana | 2803 | 55.7% | 1.92 | +5.7% |
| samo procene, najjačih 30% dana | 2803 | 55.5% | 1.95 | +6.9% |
| **oba se slažu (oba u najjačih 30%)** | 1196 | 56.4% | 1.94 | +7.9% |
| minus da, procene ne | 1607 | 55.3% | 1.90 | +4.1% |
| procene da, minus ne | 1607 | 54.9% | 1.96 | +6.2% |

## Sve kladionice, kola 8-18: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 9309 | 46.4% | 1.88 | -14.2% |
| minus-model okrenut, najjačih 30% ka preko | 2782 | 47.5% | 1.89 | -11.4% |
| procene, najjačih 30% ka preko | 2782 | 48.2% | 1.91 | -9.5% |
| oba se slažu za preko | 1126 | 48.2% | 1.92 | -8.9% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 5-7: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 833 | 55.7% | 1.94 | +7.7% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 211 | 63.0% | 1.77 | +12.2% |
| ranije, po vrednosti (verovatnoća × kvota) | 211 | 59.7% | 1.97 | +17.3% |
| novo: + 0,30·procene, po verovatnoći | 211 | 61.6% | 1.83 | +12.3% |
| **novo: + 0,30·procene, po vrednosti** | 211 | 59.2% | 2.00 | +18.0% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 8-18: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 3036 | 53.0% | 1.93 | +1.8% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 765 | 57.9% | 1.75 | +0.9% |
| ranije, po vrednosti (verovatnoća × kvota) | 765 | 54.0% | 1.97 | +6.2% |
| novo: + 0,30·procene, po verovatnoći | 765 | 57.8% | 1.80 | +3.4% |
| **novo: + 0,30·procene, po vrednosti** | 765 | 53.9% | 2.00 | +7.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-18

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 853 | 57.3% | 1.86 | +6.3% |
| **minus-model se slaže (msig ≥ 0.35)** | 463 | 55.9% | 1.85 | +3.0% |
| izbačeni (minus-model se ne slaže) | 390 | 59.0% | 1.87 | +10.3% |

