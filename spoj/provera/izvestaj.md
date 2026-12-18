# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 10437 (admiral, maxbet, mozzart, soccerbet), kola 4-18. Čist test (posle podešavanja minus-modela): kola 8-18. Rang se računa unutar dana.

## Admiral, kola 8-18: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 3006 | 53.2% | 1.91 | +0.9% |
| samo minus-model, najjačih 30% dana | 911 | 53.8% | 1.93 | +3.1% |
| samo procene, najjačih 30% dana | 911 | 54.7% | 1.95 | +6.1% |
| **oba se slažu (oba u najjačih 30%)** | 397 | 55.2% | 1.96 | +7.2% |
| minus da, procene ne | 514 | 52.7% | 1.91 | -0.2% |
| procene da, minus ne | 514 | 54.3% | 1.95 | +5.2% |

## Admiral, kola 8-18: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 3006 | 46.8% | 1.88 | -12.8% |
| minus-model okrenut, najjačih 30% ka preko | 890 | 46.7% | 1.90 | -11.8% |
| procene, najjačih 30% ka preko | 890 | 47.6% | 1.92 | -10.3% |
| oba se slažu za preko | 341 | 47.8% | 1.93 | -8.9% |

## Sve kladionice, kola 8-18: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 9135 | 53.5% | 1.91 | +1.1% |
| samo minus-model, najjačih 30% dana | 2750 | 55.7% | 1.92 | +5.6% |
| samo procene, najjačih 30% dana | 2750 | 55.6% | 1.95 | +7.0% |
| **oba se slažu (oba u najjačih 30%)** | 1172 | 56.5% | 1.94 | +8.1% |
| minus da, procene ne | 1578 | 55.1% | 1.90 | +3.7% |
| procene da, minus ne | 1578 | 54.9% | 1.96 | +6.2% |

## Sve kladionice, kola 8-18: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 9135 | 46.5% | 1.88 | -14.1% |
| minus-model okrenut, najjačih 30% ka preko | 2730 | 47.4% | 1.88 | -11.7% |
| procene, najjačih 30% ka preko | 2730 | 48.2% | 1.91 | -9.3% |
| oba se slažu za preko | 1111 | 48.2% | 1.92 | -9.2% |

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
| sve | 2867 | 52.6% | 1.93 | +1.0% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 722 | 57.9% | 1.75 | +0.9% |
| ranije, po vrednosti (verovatnoća × kvota) | 722 | 53.0% | 1.97 | +4.5% |
| novo: + 0,30·procene, po verovatnoći | 722 | 57.8% | 1.80 | +3.4% |
| **novo: + 0,30·procene, po vrednosti** | 722 | 53.5% | 2.00 | +6.4% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-18

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 848 | 57.5% | 1.86 | +6.8% |
| **minus-model se slaže (msig ≥ 0.35)** | 459 | 56.2% | 1.85 | +3.5% |
| izbačeni (minus-model se ne slaže) | 389 | 59.1% | 1.87 | +10.5% |

