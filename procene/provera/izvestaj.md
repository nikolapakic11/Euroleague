# Provera modela raspona na ponudama

Parametri: kola 3-6, 836 učinaka, log ver -5417.3. Ponude: admiral, maxbet, mozzart, soccerbet, 2026-10-08 do 2026-12-10. Granica sa ishodom: 9805 (igrač nije igrao: 421, ne računa se).

Manji log gubitak i Brier znače bolje. „Kvote kažu“ je verovatnoća iz kvota bez marže. Kola 7 do 9 su van perioda podešavanja (pravi test).

## Tačnost verovatnoća

| skup | granica | stvarno preko | model kaže preko | kvote kažu preko | log gubitak model | log gubitak kvote | log gubitak pola-pola | Brier model | Brier kvote |
|---|---|---|---|---|---|---|---|---|---|
| sve | 9805 | 46.0% | 41.7% | 50.6% | 0.6957 | 0.6880 | 0.6828 | 0.2505 | 0.2474 |
| kola 4 do 6 (u periodu podešavanja) | 840 | 42.3% | 42.8% | 50.8% | 0.6822 | 0.6949 | 0.6802 | 0.2443 | 0.2508 |
| kola 7 do 9 (van podešavanja) | 8965 | 46.3% | 41.7% | 50.5% | 0.6970 | 0.6873 | 0.6830 | 0.2510 | 0.2471 |
| poeni | 5261 | 46.5% | 41.4% | 50.1% | 0.6937 | 0.6889 | 0.6835 | 0.2498 | 0.2479 |
| skokovi | 2678 | 45.8% | 42.8% | 51.2% | 0.7019 | 0.6883 | 0.6857 | 0.2535 | 0.2476 |
| asistencije | 1866 | 44.9% | 41.2% | 51.0% | 0.6923 | 0.6848 | 0.6765 | 0.2479 | 0.2458 |
| admiral | 3660 | 45.4% | 42.0% | 50.6% | 0.6964 | 0.6912 | 0.6846 | 0.2508 | 0.2490 |
| maxbet | 2121 | 47.0% | 42.0% | 50.6% | 0.7035 | 0.6888 | 0.6869 | 0.2541 | 0.2478 |
| mozzart | 1333 | 46.2% | 42.1% | 50.5% | 0.6947 | 0.6894 | 0.6834 | 0.2499 | 0.2481 |
| soccerbet | 2691 | 45.8% | 41.1% | 50.5% | 0.6891 | 0.6822 | 0.6767 | 0.2474 | 0.2446 |

## Kalibracija: kad model kaže X% za preko, koliko puta je stvarno bilo preko

| model kaže preko | granica | stvarno preko | kvote kažu preko |
|---|---|---|---|
| 0% do 20% | 107 | 46.7% | 45.1% |
| 20% do 30% | 1030 | 37.4% | 46.6% |
| 30% do 40% | 3171 | 42.9% | 49.3% |
| 40% do 50% | 3510 | 47.6% | 51.2% |
| 50% do 60% | 1591 | 50.7% | 53.3% |
| 60% do 70% | 353 | 58.1% | 55.4% |
| 70% do 80% | 42 | 71.4% | 56.3% |
| 80% do 100% | 1 | 100.0% | 57.3% |

## Razlika model minus kvote: da li prati ishod

Granice su podeljene po tome koliko model vidi veću verovatnoću za preko od kvota. Ako model nešto zna, u gornjim redovima stvarno preko treba da bude iznad onoga što kvote kažu, a u donjim ispod.

| model minus kvote (preko) | granica | kvote kažu preko | stvarno preko | razlika stvarno minus kvote |
|---|---|---|---|---|
| -100% do -15% | 2517 | 51.8% | 43.5% | -8.3% (±1.0%) |
| -15% do -8% | 2800 | 50.7% | 45.8% | -4.9% (±0.9%) |
| -8% do -3% | 1967 | 50.1% | 45.6% | -4.4% (±1.1%) |
| -3% do +3% | 1552 | 49.7% | 47.2% | -2.5% (±1.3%) |
| +3% do +8% | 600 | 49.3% | 50.5% | +1.2% (±2.0%) |
| +8% do +15% | 291 | 49.5% | 55.7% | +6.2% (±2.9%) |
| +15% do +100% | 78 | 47.4% | 46.2% | -1.2% (±5.7%) |

## Osnova bez modela: uvek ista strana

Da bi se videlo koliko model dodaje, ovo je ishod kad se bez ikakvog modela uvek uzme ista strana.

| stavka | granica | uvek ispod: povraćaj | uvek preko: povraćaj | prosečna marža |
|---|---|---|---|---|
| sve | 9805 | +2.3% | -15.0% | 7.0% |
| poeni | 5261 | +1.6% | -12.2% | 5.6% |
| skokovi | 2678 | +2.9% | -17.7% | 8.5% |
| asistencije | 1866 | +3.3% | -19.4% | 8.6% |

Model unutar ispod: povraćaj na granicama gde model kaže ispod (prednost iznad 5%) u odnosu na ostale granice gde se uzme ispod.

| stavka | model bira ispod: granica | povraćaj | ostale granice ispod: granica | povraćaj |
|---|---|---|---|---|
| sve | 6085 | +5.7% | 3720 | -3.4% |
| poeni | 3457 | +5.4% | 1804 | -5.6% |
| skokovi | 1506 | +4.9% | 1172 | +0.2% |
| asistencije | 1122 | +8.0% | 744 | -3.8% |

## Da se igralo po modelu: ravan ulog, jedna strana po granici

Igra se strana gde je model × kvota najveće, ako prelazi prag. Ovo je samo provera da li model hvata nešto što kvote ne hvataju, ne preporuka. Uz ovoliki broj granica slučaj lako pravi ±10%.

| prag prednosti | strana | stavka | igrano | prošlo | prosečna kvota | povraćaj na ulog |
|---|---|---|---|---|---|---|
| 0% | preko | sve | 913 | 471 | 1.94 | -2.3% |
| 0% | ispod | sve | 7110 | 3902 | 1.94 | +5.1% |
| 0% | obe | sve | 8023 | 4373 | 1.94 | +4.3% |
| 5% | preko | sve | 538 | 287 | 1.95 | +1.8% |
| 5% | preko | P | 273 | 161 | 1.92 | +13.3% |
| 5% | preko | S | 138 | 56 | 2.00 | -22.5% |
| 5% | preko | A | 127 | 70 | 1.96 | +3.5% |
| 5% | ispod | sve | 6085 | 3339 | 1.95 | +5.7% |
| 5% | ispod | P | 3457 | 1897 | 1.94 | +5.4% |
| 5% | ispod | S | 1506 | 805 | 1.99 | +4.9% |
| 5% | ispod | A | 1122 | 637 | 1.93 | +8.0% |
| 5% | obe | sve | 6623 | 3626 | 1.95 | +5.4% |
| 5% | obe | P | 3730 | 2058 | 1.94 | +5.9% |
| 5% | obe | S | 1644 | 861 | 1.99 | +2.6% |
| 5% | obe | A | 1249 | 707 | 1.93 | +7.6% |
| 10% | preko | sve | 328 | 171 | 1.96 | -0.7% |
| 10% | ispod | sve | 5021 | 2731 | 1.96 | +5.7% |
| 10% | obe | sve | 5349 | 2902 | 1.96 | +5.3% |
| 15% | preko | sve | 205 | 106 | 1.99 | +0.5% |
| 15% | ispod | sve | 3960 | 2190 | 1.98 | +8.3% |
| 15% | obe | sve | 4165 | 2296 | 1.98 | +8.0% |

## Raspon: koliko učinaka upada u procenjeni raspon (svi igrači, kola 7 do 9)

| stavka | učinaka | u rasponu 25. do 75. percentil | u rasponu 10. do 90. percentil |
|---|---|---|---|
| poeni | 2065 | 57.0% | 84.8% |
| skokovi | 2065 | 64.7% | 88.3% |
| asistencije | 2065 | 74.6% | 91.7% |

Kod celih brojeva raspon sa krajevima uključenim prirodno hvata nešto više od 50% i 80%.
