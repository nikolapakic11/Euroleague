# Očekivani zbir poena utakmice i minusi (31.12.2026)

## 1. Veza na istoriji (`zbir.py` → `zbir.txt`)

- 3.504 minusa (P, A, S) iz prvog Admiralovog snimka dana, 28 dana (27.10.–30.12.), 119 utakmica; 2.374 sa našim modelom.
- Očekivani zbir = iz ranijih utakmica sezone (napad × odbrana protivnika). Raspon 152–194, sd 10; sa stvarnim zbirom korelacija samo 0,24.
- Prolaz po trećinama očekivanog zbira: nizak 54,9%, srednji 54,1%, visok 51,6% (fer kvota svuda ~49,5%).
- Posle kvote: −0,054 u logitu po 10 poena (90%: −0,114 do −0,003) → oko −1,3 poena prolaza po 10 poena zbira.
- Posle našeg modela: −0,015 (−0,062 do +0,036), nije sigurno. Ali od 1.12. model u visokim utakmicama precenjuje 3,7 poena (50,1 prema 53,8),
  u ostalim oko 1,2 → odatle umanjenje 0,02.

## 2. Pravilo na rasporedima (`pravilo_test.py` → `pravilo_test.txt`)

15 dana sa bazenom, 40 osmica + 20 desetki, b 0,53, po 8 rasporeda:

| Varijanta | Bar jedan čist | Čistih po danu | Neto po danu |
|---|---|---|---|
| A bez pravila | 41,7% | 0,72 | +2.735 |
| B pravilo, naša procena zbira | 44,2% | 0,75 | +3.385 |
| C pravilo, stvarni zbir (gornja granica) | 47,5% | 0,81 | +3.790 |

- Dani gde je pravilo nešto menjalo (B): bolje 5, gore 3, isto 2. Šum je veliki, razlika nije dokazana.
- Apsolutni brojevi su previše lepi (bazen sadrži i igrače koji posle nisu igrali, prag fiksan), važno je samo poređenje A/B/C.
- Admiralov zbir bi trebalo da bude između B i C → čuvati totale na dan utakmica.
- 30.12. pravilo sa našom procenom ne bi ništa promenilo (sve utakmice blizu medijane); 29.12. bi označilo Real–Dubai (190 poena, prošlo 43%).
