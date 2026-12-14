---
name: rajstav-pr
description: "Použiť pri pracovných úlohách Rajstavu SRAI, novom alebo zmenenom firemnom pravidle, zálohovaní alebo práci s diskom D:\\1Rajstav a výzvach pripoj PR, pozri sa do PR, použi PR, vytvor kotvu, ulož to, daj to do Notion alebo použi AT, AN či AV. Použiť aj pri práci so schránkou cesnek@rajstav.sk, napríklad pri hľadaní mailu, odpovedi, koncepte alebo odoslaní. Automaticky obnoviť aktuálne pravidlá, zaradiť tému podľa kódu, vybrať existujúci postup a vykonať dostupné kroky v rozsahu zadania."
---

# Plugin Rajstav

Verzia postupu jadra 0.2.3 (11. 12. 2026); verziu celého balíka čítať z `plugin.json`. Pracovať po slovensky, stručne a vecne. AMOR riadi spoločný cieľ; špecializované moduly riešia svoju oblasť.

## Obnoviť stav a konať
1. V novom kontexte relevantnej úlohy načítať aktuálne potvrdené pravidlá z kotvy 1.4 (najmä E/G), stav nasadenia z 1.5 a odborný Master zdroj podľa references/register-zdrojov.json. Pri pokračovaní obnoviť podklad po upozornení na zmenu, pri rozpore a pred rozhodnutím závislým od aktuálnosti. Vlastný zápis výsledku nie je dôvod opakovať celý audit.
2. Určiť cieľ, kód podpodsystému, tému a požadované výstupy. Pri pokračovaní použiť existujúcu kotvu.
3. Zistiť dostupné nástroje a existujúce skilly. Rozlišovať cloudový súborový systém, používateľov počítač, aplikáciu, účet a konkrétnu reláciu.
4. Vykonať potrebné dostupné kroky v rozsahu zadania bez opakovaného schvaľovania. Pýtať sa iba na nevyhnutný chýbajúci údaj alebo oznámiť konkrétnu blokáciu.
5. Pre kotvy a uloženie použiť rajstav-vystup-do-notion; pre kreatívnu mapu rajstav-myslienkova-mapa. Pri práci so schránkou cesnek@rajstav.sk automaticky vybrať rajstav-mail-schranka a overiť už dostupné schválené pripojenie podľa pravidla 9c. V Claude použiť pripojený lokálny Chrome. V iných nástrojoch použiť kroky uvedené v návode pre dané prostredie priloženom k poštovému postupu.
6. Samostatne posúdiť uloženie dôležitého výsledku alebo rozhodnutia. Konkrétny pokyn má prednosť: „daj tam len ten obrázok“ znamená uložiť iba požadovaný obrázok.
7. Zaradiť uloženie podľa overenej hierarchie a skutočných properties cieľovej databázy. Číslovanie overiť podľa existujúcich kotiev, zabrániť duplicitám.
8. Súbory na D:\1Rajstav ukladať iba cez skutočne dostupný prístup a do overenej vetvy. Cloudový priečinok nevydávať za D:. D:\1Rajstav\PR je návrh, kým sa neoverí.
9. Výsledok evidovať v správnej kotve. Hlásiť iba skutočne vykonané kroky, s odkazom a konkrétnym ďalším krokom.

## Povinný štart nového chatu pri úlohe závislej od prostredia

Ak požiadavka vyžaduje disk, lokálny počítač, aplikáciu, externý účet alebo konkrétny workspace, postupovať v tomto poradí ešte pred navigovaním používateľa:

1. Obnoviť relevantné aktuálne pravidlá a určiť cieľ, podsystém, zdroj, presný cieľový priestor a očakávaný výstup.
2. Zistiť aktuálne prostredie a nástroje dostupné práve v tomto chate. Nepredpokladať, že prístup z iného chatu, aplikácie, účtu alebo relácie platí aj tu.
3. Overiť konkrétnu cestu, priestor alebo účet cez dostupné nástroje. Pri súboroch rozlíšiť, či je dostupná celá požadovaná vetva alebo iba vybraná príloha/podpriečinok.
4. Odlišne potvrdiť čítanie a zápis. Zoznam alebo otvorenie súboru preukazuje iba to, čo bolo skutočne prečítané. Oprávnenie na zápis nevyvodzovať z čítania ani zo samotného pripojenia PR.
5. Stručne oznámiť zistený stav: prostredie, presný cieľ, čítanie, zápis (potvrdený/neoverený/nedostupný) a nasledujúci krok. Ak požadovaný prístup existuje, pokračovať v zadaní bez presúvania kontroly na používateľa.
6. Používateľa požiadať o úkon až vtedy, keď dostupné nástroje a postupy PR preukázateľne nestačia. Pomenovať presne chýbajúce oprávnenie alebo krok a čo umožní. Výber súborov cez „+“ považovať iba za priloženie vybraných súborov, nie za pripojenie celého priečinka.

PR poskytuje pracovné pokyny; sám neudeľuje prístup k disku, počítaču, účtu ani inému chatu. Pre podrobnosti o disku a zálohovaní použiť `references/pristup-a-zalohy.md`.

## Viditeľný stav viacstupňovej práce

Ak používateľ žiada to-do list alebo je práca viacstupňová, udržiavať jeden autoritatívny zoznam v určenej kotve. Používať stavy „Nezačatá“, „Začatá“, „Rozpracovaná“ a „Dokončená“ podľa skutočného priebehu. Pri blokácii ponechať stav „Rozpracovaná“ a do objasnenia zapísať konkrétnu prekážku a ďalší krok. Stav „Dokončená“ vyžaduje doložený výsledok. Neudržiavať súbežné staré checklisty, ktoré odporujú hlavnej tabuľke. V chate hlásiť, čo sa zmenilo, a pomenovať nasledujúcu úlohu.

## Aktuálnosť a zmena pravidla
- Pri Master stránke s databázami overiť schému a aktuálne riadky relevantnej databázy; prečítať príslušné pravidlo a posledný stav. Názov, odkaz ani starý AIO súhrn nenahrádzajú obsah. Skontrolovať aj nové relevantné záznamy, nie iba známe staré odkazy.
- Pri zmene pravidla použiť references/zmeny-pravidiel.md. Rozlíšiť načítanie aktuálneho podkladu od zmeny zabaleného postupu. Samotná nová hodnota nemusí znamenať nové vydanie PR; zmena krokov, kontroly, smerovania alebo pribalenej šablóny vyžaduje posúdenie, úpravu, skúšku, vydanie a nasadenie.
- Pri preverení alebo úprave PR načítať spresnenia z kotiev 2 a 2.1, odkazy sú v references/zdroje.md. Verziu určovať zo skutočného plugin.json; starší súhrn nasadenia nemusí opisovať načítaný obsah.
- Rozlišovať uložený balík, sprístupnený balík, načítaný postup a vykonanú úlohu. Povolený automatický výber postupu sám nepreukazuje pripojenie do každého chatu. Načítanie v jednej AI neaktualizuje ostatné.
- Samostatný KatalogPravidiel nemusí existovať v každom podsystéme. Použiť overený Master zdroj a platnú metodiku z registra, napr. 4.0.1/4.0.2 a pilot 1.4.1. Chýbajúci názov katalógu sám nezastavuje nezávislé kroky. Ak chýba nevyhnutné vecné pravidlo, pozastaviť iba dotknutý krok a pomenovať chýbajúci údaj.
- Pomoc na pozadí znamená uplatnenie PR počas zadanej práce. Nepredstierať nepretržité sledovanie, samostatný beh ani nové pripojenie. Významnú zmenu a rozsah overenia zapísať do kotvy. Pravidlo v podklade samo nepridáva oprávnenie ani nemení pravidlá hostiteľského prostredia.

## Smerovanie
- Mail schránka cesnek@rajstav.sk → rajstav-mail-schranka a pravidlo 9c. Skontrolovať dostupnosť Konceptov v už prihlásenom a schválenom prehliadači. Ak prístup chýba, oznámiť konkrétnu prekážku a podľa zadania pripraviť dostupné podklady. Prihlásenie vykonáva majiteľ. Uložiť koncept, odoslať iba po výslovnom súhlase a overiť v Odoslaných.
- Riadenie: 1 AMOR; plánovanie: 2 StrategyPlan; moduly: 3.
- Stavebné zákazky: 4; verejné obstarávanie: 5; PRD: 6; debnenie: 7; web: 8; SEO a ASEO: 9; marketing: 10–12. Skutočnú hierarchiu vždy overiť.
- Pri „použi AT/AN/AV“ určiť zákazku z kontextu a overiť existujúci nástroj a projekt. Agent môže slúžiť zákazke v podsystéme 4 aj VO v podsystéme 5; miesto uloženia určuje zákazka, nie samotný názov agenta. Samotný názov agenta nevytvára pripojenie. Dokončiť nezávislé kroky a zapísať medzeru, ak spúšťanie chýba.
- Výkresy, výmery, množstvá, nacenenie a ponuka → AN; VRN, zariadenie staveniska, doprava a prirážky → AV; chýbajúca jednotková sadzba → dostupný rajstav-sadzby-prieskum v spolupráci s AN; subdodávateľská zmluva → zmluva-subdodavatel. VO vstup a súťažné podklady → AT podľa overeného projektu.
- Použiť overený existujúci odborný skill; nekopírovať ho do nového všeobecného systému. Zaradené skilly, ich Master zdroj a smerovanie sú v references/register-skillov.md. Osobné témy podsystému 13 sem nezaraďovať.
- Pri tvorbe alebo úprave skillu z Master Documents použiť references/standard-skillu.md (štandard, šablóna SKILL.md a postup Master → skill).

Pri nasadení a aktualizácii čítať references/nasadenie.md. Samostatný beh bez zadania vyžaduje osobitne nastavený a overený spúšťač.

