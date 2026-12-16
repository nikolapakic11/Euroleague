# Grupisanje jakih stavki ili ravnomerno mešanje? (16.12.2026)

## Odigrani planovi (`preklapanje.py`, procene kao u ravnomerno.py, simulacija ishoda iz procena)
| plan | raspored | očekivano čistih | bar jedan čist | parovi tiketa dele (prosek / najviše) |
|---|---|---|---|---|
| 10.12. (55) | odigrani | 0,55 | 38% | 0,89 / 4 |
| | nasumičan | 0,55 | 37% | 0,89 / 5 |
| | najmanje preklapanje | 0,55 | 39% | 0,89 / 3 |
| | GRUPISANO (jake zajedno) | 0,59 | 33% | 0,89 / 8 |
| 11.12. (30) | odigrani | 0,33 | 24% | 1,87 / 5 |
| | najmanje preklapanje | 0,33 | 24% | 1,87 / 3 |
| | GRUPISANO | 0,34 | 14% | 1,87 / 8 (12 identičnih parova) |
| 15.12. (50) | odigrani | 0,47 | 33% | 0,79 / 4 |
| | najmanje preklapanje | 0,47 | 34% | 0,79 / 2 |
| | GRUPISANO | 0,51 | 29% | 0,79 / 8 |

Zaključak: grupisanje diže očekivani broj čistih za 3-9%, ali tiketi postaju skoro isti (dele 5-8 stavki), pa šansa da dan
ima bar jedan čist tiket pada (38->33%, 24->14%, 33->29%). Jake stavke imaju i niže kvote, pa grupisani jaki tiketi plaćaju manje:
očekivana zarada se praktično ne menja. Sadašnji raspored (ravnomerno.py) je na nivou nasumičnog i najmanjeg preklapanja (razlika ~1 p.p.).
Odluka: bez promene.

## Napomena o pojednostavljenoj simulaciji (`grupisanje.py`)
Pojednostavljeni „ravnomerni“ raspored (redom po snazi u tiket sa najmanje stavki) pravi blokove tiketa koji dele mnogo stavki
i ima mnogo manju šansu za bar jedan čist (oko 10% prema 22% nasumično). Stvarni ravnomerno.py tu grešku nema (gore),
ali je to dobar podsetnik: preklapanje tiketa treba proveravati posle svake izmene alata.

# Veče 16.12.2026 (kolo 17, dan 2) — `vece.py`, izlaz `vece_16dec.txt`
Osmice: 30 × 100 = 3.000. r17d2-21 PROŠAO (8/8, kvota 130,5, isplata ~15.139 sa bonusom 16%); r17d2-30 jedan promašaj
(Hayes-Davis 14) -> povraćaj ~300; ostalo palo. Opsezi: 7 tiketa = 2.000, svi pali. Dan ~ +10.440 (čeka potvrdu isplate).

| grupa | stavki | prošlo | očekivano |
|---|---|---|---|
| cela ponuda ispod | 94 | 58,5% | 50,3% |
| sloj A (naš izbor) | 35 | 48,6% | 56,9% |
| samo tržište, isto toliko | 35 | 48,6% | 52,5% |
| skokovi po tržištu (nije igrano) | 4 | 4/4 | 60% |
| plan, po mestima | 234 | 48,7% | |

Bešiktaš – Milano: sloj A 4/11 (Wilbekin 20 + 5 ast, Wright 22, DeJulius 16, Hall 15, Bolmaro 13). Baskonija – Barselona 6/10,
Panatinaikos – Zvezda (91:103) 7/14. Iako je sloj A bio ispod očekivanja, jedan tiket je prošao.

Opsezi (5-10, obe granice): cela ponuda opsega 20/71 pogođeno, model očekivao 21,4 (dobro kalibrisan); naših 12 različitih
opsega 2/12 (Lawson 8, Balcerowski 6), očekivano 5,2 (loš dan). Chris Jones 25, Duarte 18, Lessort 18, Carter 16, Hall 15, Jeffries 12,
Cole 11; ispod: Bonga 1, Omoruyi 1, Perrin 4.
Sajt: Nunn A ispod 2,5 prošao; Francisco A ispod 4,5 (6) i Kamenjas P preko 6,5 (6) pali.

Ispravka prepoznavanja imena (status_dan.py, upis_rezultata.py): ako ime ne odgovara, uzima se jedinstveno prezime
(Admiral „Aleksander Balcerowski“, zapisnik „Olek“). Ispravljeni rezultati 9. i 16. kola (igrao 4 i 6 poena); ishodi tiketa isti.
