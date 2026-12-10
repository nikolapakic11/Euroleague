# 10.12.2026 (kolo 16, dan 1) — plan 55 tiketa, 5.000 din (svež novac)
- Ponuda: baza/ponude/admiral/2026-12-10_b.json (16:50); jutarnja _a za filter 'granica podignuta'.
- Izbor: izbor.py --najmanja 1.60 --sa-zatamnjenim --bez-filtera --ranija ..._a.json
  --igra "nick weiler babb,nikola djurisic,stefan miljenovic,david kramer" (Nikola o Zvezdi) -> sel_sve_c.json
- Plan: ravnomerno.py sel_sve_c.json --kolo 16 --osmice 45 --desetke 10 --min-p 0.545 --min-p-b 0.53 --b-po-tiketu 1
  --b-samo-desetke --van "$(bash van.sh)" --izlaz minusi/planovi/plan_admiral_55_10dec.txt
  (van: povređeni i upitni iz izveštaja + Carter, koji kao plej dobija Batlerove minute)
- Nikola: 15% ponavljanja stavke, 5.000 din, osmice i desetke. Stavka A na 7 (53 stavke) ili 8 (3) od 55 tiketa,
  skok na 5-6; svaki tiket jedan skok (tržište >= 0,53); desetke i jedna stavka B (0,53-0,545).
- Hapoel nije bio u popodnevnoj ponudi (Admiral skinuo njihove igrače).
