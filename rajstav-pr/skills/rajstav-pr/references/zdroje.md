# Overené zdroje
- Pravidlá, rozhodnutie majiteľa 13. 11. 2026, časť E: https://app.notion.com/p/4172c5163565813cb8e4c0f74f8d02c1.
- Nasadenie a verzie: https://app.notion.com/p/4172c516356581288635f49b6db9cf83.
- Databáza vývoja: https://app.notion.com/p/b3c2c51635658366ab81013c70581365; collection://30c2c516-3565-830e-8aca-874af02c35a4.
- AMOR: https://app.notion.com/p/3862c516356580478ac6f1231f3a66df.
- 9c Práca s mail schránkou cesnek@rajstav.sk pre AI nástroje: https://app.notion.com/p/41d2c5163565815f8493d7a5a7f83a3f.
- 4c Číslovanie: https://app.notion.com/p/3c72c51635658138bfccf9f7440fc6ed.
- 5c Disk D: https://app.notion.com/p/3c72c516356581f58e15c4912350c46f. Cesty overovať a zrkadliť hierarchiu. Staršie všeobecné schvaľovanie vykladať podľa novšieho výslovného zadania majiteľa.
- Šablóna máp 2.4: https://app.notion.com/p/3a52c51635658014b8d9e4d0d244a373. Obsah bol v AIO súhrne a prílohách, telo bolo prázdne.
- Vývoj máp 1.3: https://app.notion.com/p/4172c5163565818dafa5f5b33602aa80.
- Pôvod Notion skillu v Claude: https://claude.ai/customize/skills/yours/id/skill_0139KekqQ14b4YPHPG3VT2w1/contents; v1 zapnutý, zdroj prečítaný 13. 11. 2026.

- Register skillov a štandard skillu (etapa 0, kotva 1.4.0; register 0.1.1 z etapy 1): skills/rajstav-pr/references/register-skillov.md a standard-skillu.md.
- Etapa 1 – pilot 4 Stavebné zákazky: https://app.notion.com/p/41a2c5163565813d8aabf25aa0990c1e.
- 4.0 MasterStave/Skills: https://app.notion.com/p/3da2c516356580c596d4e174fdc226e1; AN 4.0.1 collection://d0e2c516-3565-8315-9519-07682d6fa5be; AV 4.0.2 collection://22e2c516-3565-824f-ab00-87adc51ac7c9; metodika 4.3: https://app.notion.com/p/3fe2c51635658066a246c12b46450837.
- Vzor subdodávateľskej zmluvy, 5.1.1 Hričov záznam 9: https://app.notion.com/p/41a2c516356581908a6def9d1c9ec5d6.

## Stav inventúry
V Claude bolo 13. 11. 2026 overených 9 vlastných zapnutých skillov a ich verzie: rajstav-vystup-do-notion v1; aseo-zasah-wp v3; aseo-plan-decide v2; aseo-review v2; aseo-tech-audit v2; rajstav-sadzby-prieskum v1; web-quality-audit v1; frontend-visual-qa v2; website-mapper-lite v2. Pri Notion výstupe bol prečítaný aj zdroj; pri ostatných ôsmich overenie verzie a zapnutia nie je funkčný test. Skill máp sa v zozname vlastných skillov neobjavil; integračný postup v tomto balíku vznikol z doloženej šablóny 2.4. Plánových 10 hotových skillov nie je potvrdených. Samostatný ChatGPT doplnok rajstav-seo-webmaster má verziu 0.1.0; nie je totožný so štyrmi skillmi ASEO. Umiestnenie na D: treba overiť. Aktuálna evidencia je v kotve 1.5.

## Spresnenie fungovania a kontrola zdrojov
- Kotva 2: https://app.notion.com/p/41b2c516356580e2bc79e337a9dc94ab
- Kotva 2.1: https://app.notion.com/p/41b2c5163565808685a8d7ed9ffb1dbb
- Preverenie 2.2: https://app.notion.com/p/41b2c516356580ad8d10d251a26476d9
- Vstupné zdroje: references/register-zdrojov.json. Zmena pravidiel: references/zmeny-pravidiel.md.

## Obmedzenie Claude in Chrome (kotva 1.5, 26. 11. 2026; pravidlá 9c, 10c)
- Zdroj: kotva 1.5 Nasadenie PR, záznam „Over PR pripojenia (10c) – Claude in Chrome nedostupný priamo v relácii“: https://app.notion.com/p/4172c516356581288635f49b6db9cf83.
- V Claude Code relácii na D:\1Rajstav neboli dostupné nástroje Claude in Chrome (navigate, find, get_page_text, tabs_context_mcp, computer a ďalšie), hoci bolo rozšírenie v Chrome zapnuté. Rozšírenie tam fungovalo ako samostatný produkt s vlastným bočným panelom, nie ako ovládací kanál relácie.
- Dôsledok: bod 4 základných pripojení 10c (mail.webhouse.sk) a Krok 0 skillu rajstav-mail-schranka (9c) sa v takom prostredí nedajú vykonať automaticky. Rovnako nemožno automaticky overiť ciele 10c, ktoré idú cez prihlásený lokálny Chrome (wp-admin, setup.sk, icloud.com).
- Pred Chrome krokom overiť, či relácia nástroje Claude in Chrome skutočne má (ToolSearch). Ak chýbajú, nahlásiť presnú prekážku; plný prístup nepredpokladať.
- Náhradný postup: (a) zadanie priamo v bočnom paneli Claude in Chrome, alebo (b) majiteľ otvorí URL v bežnej karte Chrome a pošle snímku alebo popis. Výsledok označiť ako „overené cez majiteľa“, nie ako automatický Krok 0. Pri prihlasovacom formulári platí STOP podľa 9c.
- Záznam „Claude = plný prístup“ (19. 11. 2026, Claude Cowork) platí iba pre vtedajšie prostredie. Iné Claude prostredia toto zistenie nepotvrdzuje ani nevyvracia; overiť v konkrétnej relácii.
