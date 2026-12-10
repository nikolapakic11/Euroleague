# Uputstvo za Claude

Korisnik je Nikola. Piše na srpskom i očekuje odgovore na srpskom (latinica).

## Dva projekta, jedna baza, jedan razgovor (od 7.11.2026)

- `baza/`: javni podaci (zapisnici, raspored, statistika, ponude kladionica). Koriste je oba projekta.
- `minusi/`: Nikolina lična igra (minusi na igrače Evrolige, AdmiralBet, MaxBet kao rezerva). Privatno.
- `procene/`: procene igrača, poređenje kladionica i javni sajt.
- `spoj/`: zajednički deo oba modela (minus-model u Pythonu, signali, provera). Vidi `spoj/README.md`.
- Od 7.11.2026 oba projekta se vode u **jednom razgovoru** i koriste oba modela (odluka Nikole). Logika modela sme u oba smera (preko `spoj/`). Nikolini tiketi, rezultati tiketa, ulozi i pravila povraćaja ostaju samo u `minusi/` i nikad ne idu u `procene/` ni na javni sajt.

## Baza

- Zapisnik: `https://live.euroleague.net/api/Boxscore?gamecode=N&seasoncode=E2026` (curl sa `-H "User-Agent: curl/8.5.0"`), čuva se kao `baza/zapisnici/N.json`.
- Raspored: `https://api-live.euroleague.net/v2/competitions/E/seasons/E2026/games` → `baza/games.json`.
- `baza/skripte/build.py` pravi `rows.json` (igrač po utakmici), `ctx2.py <izlaz>` pravi kontekst (odbrana po poziciji `of`, tempo `lgp`/`tm`, igrači `pl`, dozvoljeno po timu `ta`).
- Ponude: `baza/ponude/<kladionica>/<datum>_<snimak>.json`. Soccerbet je dostupan direktno (`https://www.soccerbet.rs/restapi/offer/sr/...`, odgovor je gzip); igrači Evrolige su liga „Evroliga Igrači“ u sportu B, kače se na dan utakmice. Admiral i MaxBet dolaze preko pomoćnika (bookmarklet) koje Nikola pokreće; Mozzart i MaxBet nisu dostupni iz radnog okruženja (403).

## Rad u jednom razgovoru

- Ranije su minusi i procene rađeni u dva razgovora; od 7.11.2026 sve ide kroz jedan. Na početku rada `git pull`.
- Posle svakog kola: `baza/` (zapisnici, raspored, rows, ctx2, ponude), pa `minusi/` i `procene/`, pa `python3 spoj/provera.py` (provera spoja na novim ishodima).
- Dnevni tok za minuse: `minusi/optimizer/TOK.md`. Za procene: `procene/RAD.md`.
- Pre svakog slanja: `git pull --rebase`, pa `git push`.

## Minusi

- Aplikacija je artefakt na claude.ai, od 13.11.2026 na ovom nalogu: `https://claude.ai/artifact/RmJZ3fTLPcKPkeHx3bFA93` (slug c88adeef-7ec5-4c41-a2aa-9f8606cfc866, sposobnosti artifact i sample). Stari link sa drugog naloga (AgLfxisKjdPWbAZM1Dr5cL) se više ne ažurira. Posle svakog upisa u minusi/aplikacija/evroliga-minusi.html objaviti novu verziju (publish_files, base_version = poslednja). Aplikacija sama sebe čuva kad Nikola nešto unese u nju; pre objave proveriti da li je verzija na sajtu novija od poslednje koju smo objavili (get_artifact), i ako jeste, prvo preuzeti njeno stanje. Stanje je JSON u `<script type="application/json" id="state">`, kod u `<script id="app">` (izvor `minusi/aplikacija/app.js`).
- Stalna pravila igre (najmanja kvota 1,65, jedan igrač jedna stavka u listama, ponavljanje igrača do oko 22% tiketa (od 19.11.2026, ranije 30%), od 14.11.2026 ravnomerna raspodela igrača po tiketima (`minusi/optimizer/TOK.md`), povraćaji, bonusi, dozvoljeni skokovi i asistencije protivnika) zapisana su u beleškama u stanju aplikacije (`notes`).
- Oznaka „Treba za nulu“ je namerno uklonjena iz aplikacije; ne vraćati je.
- Od 6.12.2026 plan minusa pravi `minusi/optimizer/ravnomerno.py` (ravnomerno iz najverovatnijih stavki, fokus čist tiket, bez jurenja kvote); od 10.12.2026 isti igrač sme sa više stavki na različitim tiketima (ne ponavlja se STAVKA), skokovi samo po tržištu i najviše jedan po tiketu; pravila u `minusi/optimizer/TOK.md`, odeljak „Od 6.12.2026“.
