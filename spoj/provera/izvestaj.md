# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 10238 (admiral, maxbet, mozzart, soccerbet), kola 4-17. Čist test (posle podešavanja minus-modela): kola 8-17. Rang se računa unutar dana.

## Admiral, kola 8-17: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 2807 | 53.3% | 1.91 | +1.2% |
| samo minus-model, najjačih 30% dana | 850 | 54.2% | 1.93 | +4.0% |
| samo procene, najjačih 30% dana | 850 | 55.4% | 1.95 | +7.6% |
| **oba se slažu (oba u najjačih 30%)** | 368 | 55.7% | 1.96 | +8.2% |
| minus da, procene ne | 482 | 53.1% | 1.91 | +0.7% |
| procene da, minus ne | 482 | 55.2% | 1.95 | +7.2% |

## Admiral, kola 8-17: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 2807 | 46.7% | 1.88 | -13.2% |
| minus-model okrenut, najjačih 30% ka preko | 831 | 46.6% | 1.90 | -12.1% |
| procene, najjačih 30% ka preko | 831 | 47.5% | 1.92 | -10.5% |
| oba se slažu za preko | 315 | 47.9% | 1.93 | -8.6% |

## Sve kladionice, kola 8-17: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 8936 | 53.6% | 1.91 | +1.3% |
| samo minus-model, najjačih 30% dana | 2689 | 55.9% | 1.92 | +5.9% |
| samo procene, najjačih 30% dana | 2689 | 55.8% | 1.95 | +7.6% |
| **oba se slažu (oba u najjačih 30%)** | 1143 | 56.7% | 1.94 | +8.5% |
| minus da, procene ne | 1546 | 55.2% | 1.90 | +4.1% |
| procene da, minus ne | 1546 | 55.2% | 1.96 | +6.9% |

## Sve kladionice, kola 8-17: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 8936 | 46.4% | 1.88 | -14.2% |
| minus-model okrenut, najjačih 30% ka preko | 2671 | 47.4% | 1.88 | -11.8% |
| procene, najjačih 30% ka preko | 2671 | 48.2% | 1.91 | -9.4% |
| oba se slažu za preko | 1085 | 48.2% | 1.92 | -9.1% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 5-7: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 833 | 55.7% | 1.94 | +7.7% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 211 | 63.0% | 1.77 | +12.2% |
| ranije, po vrednosti (verovatnoća × kvota) | 211 | 59.7% | 1.97 | +17.3% |
| novo: + 0,30·procene, po verovatnoći | 211 | 61.6% | 1.83 | +12.3% |
| **novo: + 0,30·procene, po vrednosti** | 211 | 59.2% | 2.00 | +18.0% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 8-17: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 2677 | 52.8% | 1.93 | +1.4% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 674 | 57.9% | 1.75 | +1.1% |
| ranije, po vrednosti (verovatnoća × kvota) | 674 | 53.7% | 1.97 | +5.7% |
| novo: + 0,30·procene, po verovatnoći | 674 | 57.9% | 1.80 | +3.9% |
| **novo: + 0,30·procene, po vrednosti** | 674 | 54.3% | 2.00 | +8.0% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-17

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 846 | 57.6% | 1.86 | +6.8% |
| **minus-model se slaže (msig ≥ 0.35)** | 459 | 56.2% | 1.85 | +3.5% |
| izbačeni (minus-model se ne slaže) | 387 | 59.2% | 1.87 | +10.7% |

