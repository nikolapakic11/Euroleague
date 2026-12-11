# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 9805 (admiral, maxbet, mozzart, soccerbet), kola 4-16. Čist test (posle podešavanja minus-modela): kola 8-16. Rang se računa unutar dana.

## Admiral, kola 8-16: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 2536 | 53.4% | 1.92 | +1.4% |
| samo minus-model, najjačih 30% dana | 768 | 54.6% | 1.93 | +4.6% |
| samo procene, najjačih 30% dana | 768 | 56.2% | 1.95 | +9.3% |
| **oba se slažu (oba u najjačih 30%)** | 333 | 57.1% | 1.96 | +10.8% |
| minus da, procene ne | 435 | 52.6% | 1.91 | -0.2% |
| procene da, minus ne | 435 | 55.6% | 1.95 | +8.2% |

## Admiral, kola 8-16: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 2536 | 46.6% | 1.88 | -13.2% |
| minus-model okrenut, najjačih 30% ka preko | 751 | 46.5% | 1.90 | -12.3% |
| procene, najjačih 30% ka preko | 751 | 47.9% | 1.92 | -9.8% |
| oba se slažu za preko | 286 | 47.9% | 1.93 | -8.4% |

## Sve kladionice, kola 8-16: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 8503 | 53.6% | 1.91 | +1.4% |
| samo minus-model, najjačih 30% dana | 2559 | 56.2% | 1.92 | +6.6% |
| samo procene, najjačih 30% dana | 2559 | 56.3% | 1.95 | +8.5% |
| **oba se slažu (oba u najjačih 30%)** | 1087 | 57.6% | 1.94 | +10.2% |
| minus da, procene ne | 1472 | 55.2% | 1.90 | +4.0% |
| procene da, minus ne | 1472 | 55.4% | 1.96 | +7.2% |

## Sve kladionice, kola 8-16: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 8503 | 46.4% | 1.87 | -14.4% |
| minus-model okrenut, najjačih 30% ka preko | 2542 | 47.3% | 1.88 | -11.9% |
| procene, najjačih 30% ka preko | 2542 | 48.3% | 1.91 | -9.3% |
| oba se slažu za preko | 1040 | 48.1% | 1.92 | -9.3% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 5-7: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 833 | 55.7% | 1.94 | +7.7% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 211 | 63.0% | 1.77 | +12.2% |
| ranije, po vrednosti (verovatnoća × kvota) | 211 | 59.7% | 1.97 | +17.3% |
| novo: + 0,30·procene, po verovatnoći | 211 | 61.6% | 1.83 | +12.3% |
| **novo: + 0,30·procene, po vrednosti** | 211 | 59.2% | 2.00 | +18.0% |

## Minusi (Admiral, kvota ispod ≥ 1,60), kola 8-16: najboljih 25% dana

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| sve | 2420 | 52.8% | 1.94 | +1.5% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 609 | 57.0% | 1.76 | -0.3% |
| ranije, po vrednosti (verovatnoća × kvota) | 609 | 53.5% | 1.97 | +5.3% |
| novo: + 0,30·procene, po verovatnoći | 609 | 57.6% | 1.80 | +3.4% |
| **novo: + 0,30·procene, po vrednosti** | 609 | 54.8% | 2.00 | +9.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-16

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 819 | 57.6% | 1.86 | +6.9% |
| **minus-model se slaže (msig ≥ 0.35)** | 448 | 56.7% | 1.85 | +4.4% |
| izbačeni (minus-model se ne slaže) | 371 | 58.8% | 1.87 | +9.8% |

