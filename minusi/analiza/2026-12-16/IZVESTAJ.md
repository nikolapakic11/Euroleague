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
