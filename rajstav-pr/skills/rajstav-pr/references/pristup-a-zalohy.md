# Prístup k súborom a zálohovanie cez PR

Tento postup dopĺňa jadro PR. Vždy sa vzťahuje na aktuálny chat, nástroje a účet; nepredpokladá sa prenos oprávnení z iného prostredia.

## Pred používateľskou navigáciou

1. Prečítaj pravidlo pre daný cieľ, najmä pravidlo 5c pre D:\1Rajstav.
2. Skontroluj nástroje, ktoré už poskytuje aktuálny chat: lokálne shell/file tools, pripojené aplikácie, PR a relevantné skilly.
3. Over presnú fyzickú cestu a rozsah prístupu. Ak požiadavka je na celý priečinok, výber jedného súboru cez „+“ túto požiadavku nespĺňa.
4. Čítanie a zápis označuj samostatne. Prístup na čítanie potvrdí bezpečná kontrola cesty a výpis. Zápis potvrď cez oprávnenia nástroja alebo až úspešným zápisom súboru, ktorý patrí do zadania. Nevytváraj pomocný súbor len preto, aby si otestoval zápis.
5. Ak cesta nie je dostupná, skús relevantný už nastavený PR postup a dostupné pripojenia. Používateľa naviguj až potom a uveď presný požadovaný krok. Nikdy netvrď, že PR samo pripojilo disk.

## Vytvorenie zálohy do D:

1. Rozlíš zálohu workspace Notionu od zálohy prevádzkových súborov SRAI. Pri nejasnom rozsahu využi tému a existujúcu kotvu; pýtaj sa len vtedy, keď bez odpovede nemožno bezpečne vybrať zdroj alebo cieľ.
2. Over alebo získaj cieľovú vetvu podľa 5c. Nový číslovaný priečinok nezakladaj bez oprávnenia. Zachovaj existujúce zálohy a zvoľ novú verziu s jednoznačným dátumom.
3. Over dostupnosť exportu v aktuálnom Notion nástroji. Ak nástroj nevie vytvoriť full workspace export, povedz to pred vytvorením a ponúkni overený dostupný postup. Nesimuluj export cez prílohu.
4. Pre živé databázy použi konzistentný snapshot/SQLite Backup API. Zaznamenaj potrebné prevádzkové konfiguračné súbory a vylúč tajné hodnoty, pokiaľ schválené šifrované uloženie neurčuje inak.
5. Po zápise over existenciu, názvy, veľkosť a SHA-256. Pri prenose over zhodu manifestov/hashov. Skús bezpečne otvoriť reprezentatívne súbory.
6. Obnovu vykonaj len do testovacieho priestoru oddeleného od produkcie. Zaznamenaj výsledok obnovy samostatne od integrity archívu.
7. V stave úlohy a správe oddeľ: (a) cesta a prístup, (b) čo sa vytvorilo, (c) kontroly integrity, (d) výsledok obnovy, (e) čo stále chýba.

## Vzor krátkeho hlásenia

`Prostredie: [konkrétne prostredie] | Cieľ: [presná cesta] | Čítanie: [potvrdené/neprístupné] | Zápis: [potvrdený/neoverený/neprístupný] | Vykonané: [konkrétny krok alebo blokácia]`

Tento vzor vypĺňaj len skutočnými výsledkami. Existujúce kontrolné súčty potvrdzujú integritu konkrétnych archívov, nie aktuálnosť, úplnosť ani skúšku obnovy.
