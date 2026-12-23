# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 10889 (admiral, maxbet, mozzart, soccerbet), kola 4-19. Čist test (posle podešavanja minus-modela): kola 8-19. Rang se računa unutar dana.

## Admiral, kola 8-19: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 3325 | 53.0% | 1.91 | +0.6% |
| samo minus-model, najjačih 30% dana | 1008 | 53.7% | 1.93 | +2.8% |
| samo procene, najjačih 30% dana | 1008 | 54.4% | 1.95 | +5.4% |
| **oba se slažu (oba u najjačih 30%)** | 439 | 55.1% | 1.95 | +7.0% |
| minus da, procene ne | 569 | 52.5% | 1.91 | -0.5% |
| procene da, minus ne | 569 | 53.8% | 1.95 | +4.2% |

## Admiral, kola 8-19: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 3325 | 47.0% | 1.88 | -12.5% |
| minus-model okrenut, najjačih 30% ka preko | 985 | 47.4% | 1.90 | -10.4% |
| procene, najjačih 30% ka preko | 985 | 48.1% | 1.92 | -9.3% |
| oba se slažu za preko | 378 | 48.7% | 1.93 | -7.0% |

## Sve kladionice, kola 8-19: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 9587 | 53.4% | 1.91 | +0.9% |
| samo minus-model, najjačih 30% dana | 2887 | 55.5% | 1.92 | +5.3% |
| samo procene, najjačih 30% dana | 2887 | 55.5% | 1.95 | +6.8% |
| **oba se slažu (oba u najjačih 30%)** | 1231 | 56.6% | 1.94 | +8.3% |
| minus da, procene ne | 1656 | 54.7% | 1.90 | +3.1% |
| procene da, minus ne | 1656 | 54.6% | 1.96 | +5.7% |

## Sve kladionice, kola 8-19: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 9587 | 46.6% | 1.88 | -13.7% |
| minus-model okrenut, najjačih 30% ka preko | 2865 | 47.7% | 1.89 | -11.1% |
| procene, najjačih 30% ka preko | 2865 | 48.5% | 1.91 | -8.9% |
| oba se slažu za preko | 1167 | 48.6% | 1.92 | -8.3% |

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
| sve | 3171 | 52.6% | 1.93 | +0.9% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 799 | 57.9% | 1.75 | +0.9% |
| ranije, po vrednosti (verovatnoća × kvota) | 799 | 53.6% | 1.97 | +5.4% |
| novo: + 0,30·procene, po verovatnoći | 799 | 57.7% | 1.80 | +3.3% |
| **novo: + 0,30·procene, po vrednosti** | 799 | 53.3% | 2.00 | +6.0% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-19

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 861 | 57.4% | 1.86 | +6.4% |
| **minus-model se slaže (msig ≥ 0.35)** | 466 | 56.0% | 1.85 | +3.2% |
| izbačeni (minus-model se ne slaže) | 395 | 59.0% | 1.87 | +10.2% |

