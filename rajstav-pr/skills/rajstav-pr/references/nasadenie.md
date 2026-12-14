# Nasadenie PR
Rozlišovať uložený balík, sprístupnený balík, načítaný skill a úspešne vykonanú úlohu. Každý stav doložiť. Ručné čítanie SKILL.md nie je test automatickej aktivácie.

## Prostredia
- ChatGPT web Work: súkromný plugin s overenými aplikáciami Notion a Google Drive; overiť príslušný účet a nástroje.
- Počítačový Work: overiť skutočný prístup k počítaču, konkrétnej vetve D: a podľa úlohy k orchestrátoru. Samotné otvorenie aplikácie nepotvrdzuje lokálny prístup.
- Claude: kompatibilný plugin s manifestom `.claude-plugin/plugin.json` a pribalenými postupmi v `skills/`. Pripojenia k Notion a Drive používa z aktuálneho účtu Claude; `.app.json` je väzba pre ChatGPT, nenahrádza pripojenia Claude. Pôvodný Notion skill v1 má historickú Chrome-only cestu; integračná verzia uprednostňuje schopnosti aktuálneho pripojenia a šesť nových pravidiel.
- Gemini: rozlíšiť webové skilly a Gemini CLI. Vyžadované prijatie zmluvných podmienok je konkrétny krok používateľa.
- AT/AN/AV: overiť existujúce nástroje a skutočné vykonanie. Tento balík neposkytuje nový spúšťací server.

## Prístup k mail schránke
Pri úlohách so schránkou cesnek@rajstav.sk PR vyberie postup rajstav-mail-schranka podľa [pravidla 9c](https://app.notion.com/p/41d2c5163565815f8493d7a5a7f83a3f). V Claude použiť Claude in Chrome s prihláseným lokálnym profilom, ak relácia jeho nástroje skutočne má. V Claude Code relácii na D:\1Rajstav chýbali (kotva 1.5, 26. 11. 2026); vtedy použiť náhradný postup z references/zdroje.md a výsledok označiť ako overený cez majiteľa. V ChatGPT, Codexe a iných nástrojoch postupovať podľa [návodu pre iné AI](../../rajstav-mail-schranka/references/navod-ine-ai.md) a overiť aktuálne schválené pripojenie a viditeľnosť Konceptov. V cloudovom prehliadači s prihlasovacím formulárom musí prihlásenie dokončiť majiteľ. Pribalený postup sám nepridáva prístup k prehliadaču ani k schránke.

## Aktualizácia a návrat
Zachovať identitu pluginu a predošlé funkčné vydanie. Upraviť potrebné zdroje, zvýšiť verziu, skontrolovať manifest a archív, uložiť aktualizáciu do toho istého pluginu a otestovať dotknutý postup. Pri chybe zmenu opraviť alebo obnoviť predchádzajúcu funkčnú verziu. Výsledok viesť osobitne pre každé prostredie v kotve 1.5.

Zmena pravidiel Notion sama nevymieňa nainštalované súbory. Automatické opakované aktualizácie alebo plánované behy vyžadujú skutočný overený spúšťač.


## Jednoznačnosť vydania a dôkaz
Verziu určovať zo skutočného manifestu, doplniť identifikátor vydania alebo SHA256 a zoznam súčastí. Rozdielne balíky s rovnakým číslom neprepisovať naslepo; zlúčiť oprávnené zmeny a vydať vyššiu verziu. Zachovať pripojenia, názov PR a predvolené výzvy. Uložené vydanie nie je samo dôkazom automatickej aktivácie v novom chate; tú overiť samostatne explicitným aj relevantným bežným zadaním. Zmena načítavaného podkladu nemusí meniť balík; zmena zabaleného postupu vyžaduje úpravu a nasadenie.

## Overenie prístupu k súborom a disku

Pri každej požiadavke na lokálny súbor alebo disk vyhodnotiť zvlášť:

- **Prostredie:** kde práve beží tento chat a aký nástroj poskytuje prístup.
- **Cieľ:** presná cesta a schválená vetva SRAI; podľa pravidla 5c fyzickú cestu overiť a nezakladať nové vetvy naslepo.
- **Čítanie:** cestu vypísať alebo otvoriť dostupným nástrojom. Uviesť, či ide o koreň, podpriečinok alebo len vybranú prílohu.
- **Zápis:** potvrdiť samostatne. Čítanie a zobrazenie priečinka nepotvrdzujú zápis. Nevykonávať pomocný zápis mimo rozsahu úlohy len na skúšku.
- **Rozsah:** pomenovať, čo je skutočne prístupné v tejto relácii. PR, pripojenie aplikácie ani úspech v inom chate nevytvárajú lokálny prístup.

Dialóg „+“/výber súborov slúži na priloženie vybraných súborov do správy; nepovažovať ho za prístup ku koreňu disku ani k celému priečinku. Pred žiadosťou, aby používateľ niečo pripojil alebo ručne vyhľadal, skontrolovať dostupné pripojenia a nástroje v aktuálnom chate. Ak kontrola zlyhá, uviesť presný nástroj, cestu a chybu; až potom navrhnúť najmenší nevyhnutný krok používateľa.

Stav hlásiť stručne v tvare: **prostredie | cieľ | čítanie | zápis | vykonaný krok / blokácia**. Použiť len hodnoty potvrdené v tejto relácii.

## Postup vytvorenia a overenia zálohy

Pri zálohe odlíšiť štyri fázy: **príprava**, **vytvorenie**, **integrita** a **obnoviteľnosť**.

1. Určiť, či ide o export obsahu Notionu alebo o prevádzkové dáta SRAI. Vymenovať zahrnutý rozsah a známu medzeru; nesľubovať úplný workspace export, ak ho aktuálne nástroje nevedia vykonať.
2. Overiť cieľovú cestu podľa pravidla 5c a existujúceho členenia. Neprepísať jedinú existujúcu zálohu; vytvoriť novú jednoznačne pomenovanú verziu.
3. Zabezpečiť konzistentný zdroj. Živé SQLite súbory snímať cez SQLite Backup API alebo ekvivalent; nekopírovať otvorenú databázu ako obyčajný súbor. Tajné údaje vynechať alebo spracovať cez schválený bezpečný postup.
4. Po úspešnom zápise zaznamenať cestu, názvy, veľkosti, čas a SHA-256 a porovnať kontrolné súčty zdroja a cieľa, keď je to vhodné.
5. Integritu nepovažovať za dôkaz obnovy. Otvoriť bezpečnú vzorku; obnovu skúšať v oddelenom testovacom priestore, nie nad produkčnými dátami.
6. Zálohu označiť ako **Dokončenú** až po potvrdení súborov a kontrol. Uviesť osobitne, či prešla skúška obnovy. Ak vytvorenie alebo zápis zlyhal, stav úlohy zostáva rozpracovaný alebo sa označí presná blokácia; nikdy nehlásiť plán alebo kontrolu starých archívov ako novú zálohu.
