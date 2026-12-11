# Spoj minus-modela i modela procena: provera

Granica sa ishodom: 10045 (admiral, maxbet, mozzart, soccerbet), kola 4-16. Čist test (posle podešavanja minus-modela): kola 8-16. Rang se računa unutar dana.

## Admiral, kola 8-16: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 2614 | 53.3% | 1.92 | +1.3% |
| samo minus-model, najjačih 30% dana | 792 | 54.3% | 1.93 | +4.0% |
| samo procene, najjačih 30% dana | 792 | 55.7% | 1.95 | +8.3% |
| **oba se slažu (oba u najjačih 30%)** | 341 | 56.3% | 1.96 | +9.3% |
| minus da, procene ne | 451 | 52.8% | 1.91 | +0.0% |
| procene da, minus ne | 451 | 55.2% | 1.95 | +7.4% |

## Admiral, kola 8-16: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 2614 | 46.7% | 1.88 | -13.2% |
| minus-model okrenut, najjačih 30% ka preko | 774 | 46.6% | 1.90 | -12.1% |
| procene, najjačih 30% ka preko | 774 | 47.8% | 1.92 | -10.1% |
| oba se slažu za preko | 291 | 47.8% | 1.93 | -8.8% |

## Sve kladionice, kola 8-16: ISPOD

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek ispod | 8743 | 53.6% | 1.92 | +1.3% |
| samo minus-model, najjačih 30% dana | 2631 | 55.9% | 1.92 | +6.0% |
| samo procene, najjačih 30% dana | 2631 | 55.9% | 1.95 | +7.7% |
| **oba se slažu (oba u najjačih 30%)** | 1116 | 56.9% | 1.94 | +8.8% |
| minus da, procene ne | 1515 | 55.2% | 1.90 | +4.0% |
| procene da, minus ne | 1515 | 55.2% | 1.96 | +7.0% |

## Sve kladionice, kola 8-16: PREKO

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| uvek preko | 8743 | 46.4% | 1.87 | -14.2% |
| minus-model okrenut, najjačih 30% ka preko | 2614 | 47.4% | 1.88 | -11.8% |
| procene, najjačih 30% ka preko | 2614 | 48.3% | 1.91 | -9.2% |
| oba se slažu za preko | 1061 | 48.2% | 1.92 | -9.2% |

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
| sve | 2495 | 52.7% | 1.94 | +1.4% |
| ranije: po verovatnoći (tržište + 0,15·minus) | 628 | 57.3% | 1.76 | +0.2% |
| ranije, po vrednosti (verovatnoća × kvota) | 628 | 53.2% | 1.97 | +4.6% |
| novo: + 0,30·procene, po verovatnoći | 628 | 57.6% | 1.80 | +3.4% |
| **novo: + 0,30·procene, po vrednosti** | 628 | 54.1% | 2.00 | +7.7% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 5-7

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 670 | 57.8% | 1.90 | +9.6% |
| **minus-model se slaže (msig ≥ 0.35)** | 321 | 63.9% | 1.89 | +20.2% |
| izbačeni (minus-model se ne slaže) | 349 | 52.1% | 1.91 | -0.1% |

## Procene (sajt): MINUS kandidati po pravilu (prednost ≥ 6%, ≥ 54%), kola 8-16

| izbor | granica | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|
| svi kandidati | 845 | 57.5% | 1.86 | +6.7% |
| **minus-model se slaže (msig ≥ 0.35)** | 459 | 56.2% | 1.85 | +3.5% |
| izbačeni (minus-model se ne slaže) | 386 | 59.1% | 1.87 | +10.5% |

