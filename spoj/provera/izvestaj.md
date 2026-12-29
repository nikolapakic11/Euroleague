# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 11291 (admiral, maxbet, mozzart, soccerbet), kola 4-19. Čist test (posle podešavanja minus-modela): kola 8-19. Rang se računa unutar dana.

## Admiral, kola 8-19: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 3466 | 53.4% | 1.91 | +1.2% |
| samo minus-model, najjačih 30% dana | 1051 | 53.7% | 1.92 | +2.6% |
| samo procene, najjačih 30% dana | 1051 | 55.0% | 1.95 | +6.5% |
| **oba se slažu (oba u najjačih 30%)** | 451 | 55.0% | 1.95 | +6.5% |
| minus da, procene ne | 600 | 52.7% | 1.90 | -0.3% |
| procene da, minus ne | 600 | 55.0% | 1.95 | +6.5% |

## Admiral, kola 8-19: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 3466 | 46.6% | 1.88 | -13.1% |
| minus-model okrenut, najjačih 30% ka preko | 1027 | 46.7% | 1.90 | -11.6% |
| procene, najjačih 30% ka preko | 1027 | 47.9% | 1.92 | -9.7% |
| oba se slažu za preko | 393 | 48.1% | 1.93 | -8.1% |

## Sve kladionice, kola 8-19: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 9989 | 53.7% | 1.91 | +1.4% |
| samo minus-model, najjačih 30% dana | 3008 | 55.6% | 1.92 | +5.3% |
| samo procene, najjačih 30% dana | 3008 | 56.1% | 1.95 | +7.9% |
| **oba se slažu (oba u najjačih 30%)** | 1265 | 56.5% | 1.94 | +8.0% |
| minus da, procene ne | 1743 | 54.9% | 1.90 | +3.3% |
| procene da, minus ne | 1743 | 55.7% | 1.96 | +7.8% |

## Sve kladionice, kola 8-19: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 9989 | 46.3% | 1.88 | -14.3% |
| minus-model okrenut, najjačih 30% ka preko | 2985 | 47.0% | 1.89 | -12.2% |
| procene, najjačih 30% ka preko | 2985 | 48.1% | 1.92 | -9.4% |
| oba se slažu za preko | 1214 | 47.9% | 1.92 | -9.4% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 5-7: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 833 | 55.7% | 1.94 | +7.7% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 211 | 63.0% | 1.77 | +12.2% |
| ranije, po vrednosti (verovatnoća × kvota) | 211 | 59.7% | 1.97 | +17.3% |
| novo: + 0,30·procene, po verovatnoći | 211 | 61.6% | 1.83 | +12.3% |
| **novo: + 0,30·procene, po vrednosti** | 211 | 59.2% | 2.00 | +18.0% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 8-19: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 3300 | 52.9% | 1.93 | +1.5% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 832 | 58.2% | 1.75 | +1.3% |
| ranije, po vrednosti (verovatnoća × kvota) | 832 | 53.5% | 1.97 | +5.2% |
| novo: + 0,30·procene, po verovatnoći | 832 | 58.2% | 1.80 | +4.1% |
| **novo: + 0,30·procene, po vrednosti** | 832 | 53.7% | 2.00 | +6.7% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-19

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 915 | 58.1% | 1.86 | +8.0% |
| **minus-model se slaže (msig ≥ 0.35)** | 490 | 56.3% | 1.85 | +3.9% |
| izbačeni (minus-model se ne slaže) | 425 | 60.2% | 1.87 | +12.7% |

