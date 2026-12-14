---
name: rajstav-vystup-do-notion
description: "Použiť pri vytváraní alebo aktualizácii kotvy Rajstav SRAI a pokynoch daj to do Notion, ulož do Notion, zapíš kotvu, vlož obrázky, ulož to alebo daj tam len ten obrázok. Overiť databázu, zaradenie a číslo, uložiť požadovaný obsah a prílohy do aktuálnych properties a tela stránky."
---

# Rajstav výstup do Notion

Integračná verzia 0.1.1. Vychádza z existujúceho Claude skillu rajstav-vystup-do-notion v1, pravidla 4c a novšieho rozhodnutia majiteľa v kotve 1.4. Pôvodný skill v Claude sa týmto súborom nemení.

## Cieľ a rozsah
1. Určiť, či ide o novú kotvu, pokračovanie alebo doplnenie súboru. Pokyn vykonať v kontexte aktuálnej témy.
2. Konkrétne obmedzenie má prednosť. Pri „len obrázok“ nevytvárať DOCX ani nové súhrny a nemenovať či neprepisovať inú časť kotvy.
3. Vyhľadať číslo a názov v príslušnej vetve Notion, načítať stránku a overiť ancestor-path. Overiť nadväzujúce číslo a predísť duplicitám.
4. Načítať schému cieľovej databázy; použiť jej skutočný collection:// zdroj a presné názvy properties. Odkazy sú v references/zdroje.md.

## Príprava a zápis
- DOCX vytvoriť a vizuálne overiť dostupným dokumentovým postupom. Mapu vytvoriť podľa rajstav-myslienkova-mapa a pred uložením prezrieť.
- Potrebné výstupy vybrať podľa témy; tvorbu nesmie rozšíriť užší pokyn majiteľa.
- Pred vykonaním stručne oznámiť cieľ a činnosť. V rozsahu zadania pokračovať bez ďalšieho schvaľovacieho kola.
- Vhodnú existujúcu kotvu aktualizovať najmenším zásahom. Zachovať históriu, podstránky a prílohy.
- Pred zápisom načítať pravidlá Notion Markdown príslušného pripojenia. Titul novej stránky dať do title property.
- Vyplniť relevantné properties podľa skutočnej schémy: názov a číslo, dátum, Kotva ChatGpt, AIO súhrn, známe odkazy a požadované Files & media. Schémy rôznych databáz sa líšia.
- Neznáme URL chatu ani iné údaje nevymýšľať. V tele uviesť potrebný obsah, tabuľky a ďalšie kroky podľa zadania.

## Prílohy
- Prednostne použiť aktuálne dostupné Notion nástroje. V tomto prostredí bol 13. 11. 2026 overený create_file_upload, jeden multipart upload s vrátenými hlavičkami a vloženie cez file-upload://.
- Použiť vrátený markdown_source a identifikátor uploadu toho istého pripojenia; ID nevymýšľať.
- Vo Files & media zachovať pôvodné hodnoty a pridať iba požadované nové prílohy. Obrázok dať aj do tela ako samostatný image blok, DOCX podľa potreby ako file blok.
- Prílohu neoznačiť za uloženú iba na základe uploadu; musí byť pripojená ku konkrétnej stránke alebo property.
- Staršie tvrdenie „Notion API nevie Files & media“ nie je všeobecné pravidlo. Overiť schopnosti aktuálneho pripojenia.
- Prehliadač použiť až pri chýbajúcej schopnosti pripojenia. Dodržať jeho aktuálne pravidlá a bežný file chooser. Nevkladať skripty meniace HTMLInputElement alebo iné správanie stránky.

## Opakovanie a čiastočný zápis
Pred opakovaním po chybe overiť iba dotknuté miesto a skutočný stav. Ak už je rovnaká príloha pripojená, nepridať ju znovu. Ak uspel image blok, ale nie Files & media, doplniť iba property; pri opačnom stave doplniť iba blok. Zachovať ostatné metadáta a súbory. Kým nie sú dokončené obe požadované miesta, výsledok označiť ako čiastočný.

## Kontrola
Vyhodnotiť výsledok zápisu a varovania. Pri chýbajúcom dôkaze overiť presný dotknutý obsah, bez zbytočných opakovaných čítaní. Odovzdať stručné potvrdenie, čo je v properties a čo v tele, s odkazom na kotvu.

