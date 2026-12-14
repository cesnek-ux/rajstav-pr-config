# Zmena pravidla a aktuálnosť zdrojov

Verzia 0.1.0 (17. 11. 2026). Zdroj: kotvy 2, 2.1 a 2.2 v registri zdrojov.

## Pri významnej zmene
1. Overiť skutočný zdroj, pôsobnosť, platnosť a vzťah k staršiemu zneniu. Návrh a historickú poznámku nepovažovať automaticky za nové platné pravidlo.
2. Načítať aktuálny obsah relevantnej stránky; pri databáze aktuálne riadky a príslušné pravidlá. Čas poslednej úpravy je pomocný údaj, nie dôkaz významovej zmeny. V novom chate obsah obnoviť aj vtedy, keď zmenu už spracoval iný chat.
3. Určiť dopad podľa tabuľky. Zmena zdroja neznamená automaticky novú verziu pluginu.
4. Pri zmene balíka zachovať identitu, pripojenia a funkcie. Upraviť dotknuté súčasti, overiť príklad, vytvoriť jednoznačné vyššie vydanie a nasadiť ho do používaného prostredia. Uloženie a načítanie overiť osobitne. Ostatné AI neoznačiť za aktualizované len podľa zápisu do Notionu.
5. Významný výsledok zapísať do kotvy: zdroj a čas čítania, identifikátor zmeny, dopad, úprava balíka áno/nie a dôvod, výsledok skúšky, prostredie a stav nasadenia.

| Druh zmeny | Rozhodnutie |
| --- | --- |
| Aktuálna hodnota alebo podmienka, ktorú existujúci postup správne načítava | Obnoviť podklad a použiť pravidlo. Balík nemeniť iba kvôli hodnote. |
| Kroky, rozhodovacia logika, povinná kontrola, smerovanie alebo zabalená šablóna | Posúdiť dotknutý postup, upraviť a overiť ho; potom vydať a nasadiť zmenu balíka. |
| Poznámka alebo rozhodnutie konkrétnej zákazky | Uložiť do zákazky; všeobecnú platnosť posúdiť samostatne. |
| Návrh, rozporný údaj, neznáma pôsobnosť | Neoznačiť za platné všeobecné pravidlo; vyriešiť konkrétnu nejasnosť. |
| Zmena metadát alebo formátovania bez zmeny významu | Opraviť iba potrebný odkaz alebo evidenciu; funkčné vydanie nevytvárať bez dôvodu. |

## Pomocná kontrola odtlačku
Ak je dostupný súborový runtime, možno použiť scripts/over_zdroje.py. Vstupný JSON má sources s položkami id, status, content, prípadne url/read_at/last_edited_at, z aktuálneho autorizovaného čítania. Skript nie je pripojenie Notion ani trvalý sledovač. Sám nerozhoduje o platnosti pravidla.

Spustiť python scripts/over_zdroje.py --input aktualne_zdroje.json --state stav_zdrojov.json --commit. Stav ukladať do overeného pracovného priestoru prostredia alebo zákazky, nie do zdrojov pluginu. Bez --commit ide o porovnanie bez zápisu. V novom chate vždy najprv vykonať aktuálne čítanie, aj keď zdieľaný stav uvádza UNCHANGED.

BASELINE je prvý záznam, CHANGED zmenený obsah, UNCHANGED rovnaký normalizovaný obsah a UNAVAILABLE chýbajúce čítanie. CHANGED vyžaduje vecné posúdenie podľa tabuľky; samo neznamená nový balík. Posledný známy stav neprepisovať neúspešným čítaním. Poškodený stav riešiť ako chybu. Pri nedostupnom skripte vykonať aktuálne čítanie a vecné porovnanie cez dostupné nástroje; netvrdiť, že skript bežal.

## Prednosť a hranice
Konkrétne aktuálne zadanie majiteľa určuje rozsah. Použiť aktuálne potvrdené pravidlo pre danú činnosť; staré súhrny neprepisujú novšie rozhodnutie. Podklad nepridáva prístup k účtu ani disku. Trvalé sledovanie, automatické nahrávanie do inej AI a beh mimo úlohy neoznačovať za funkčné bez skutočného spúšťača a skúšky.
