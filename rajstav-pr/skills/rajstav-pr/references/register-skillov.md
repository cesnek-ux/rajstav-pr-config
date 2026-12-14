# Register odborných skillov a agentov PR

Verzia registra 0.1.3 (19. 11. 2026, doplnený postup pre mail schránku). Predchádzajúca 0.1.2 (17. 11. 2026, etapa 1, kotva 1.4.1). Predchádzajúca 0.1.0 (17. 11. 2026, nadväzuje na etapu 0, kotva 1.4.0). PR existujúce externé odborné skilly nekopíruje; vlastné skilly zmluva-subdodavatel a rajstav-mail-schranka sú pribalené. Dostupnosť externých skillov a agentov overiť v konkrétnom prostredí. Iba určuje, kedy ich použiť, a odkazuje na ich Master zdroj. Verzie platia pre Claude a sú prevzaté z inventúry v kotve 1.5. Overenie verzie a zapnutia ešte nie je funkčný test.

## Zaradené skilly

| Podsystém | Skill | Verzia v Claude | Master zdroj | Stav v PR | Kedy použiť |
| --- | --- | --- | --- | --- | --- |
| 9 SEO | aseo-review | v2 | 9.0 Master_SEO → 9.0.1 ASEO; KatalogPravidiel_SEO 9.1-2 | zaradený – vzor | PULSE, formálne REVIEW, účinok zásahov |
| 9 SEO | aseo-plan-decide | v2 | 9.0.1 ASEO; 9.1-2 (1c, 1e–1j) | zaradený – vzor | priority a rozhodnutia nálezov |
| 9 SEO | aseo-zasah-wp | v3 | 9.0.1 ASEO; 9.1-2 (1c, 1d, 1e, 1g, 1j) | zaradený – vzor, s výhradou | vykonanie a kontrola SEO zásahu |
| 9 SEO | aseo-tech-audit | v2 | 9.0.1 ASEO; 9.1-2 (1c, 1e, 1j) | zaradený – beh neoverený | mesačný a cielený technický audit |
| 1 AMOR | rajstav-vystup-do-notion | v1 (Claude) / 0.1.1 v PR | 1.5 Plugin Rajstav, kotva 1.4 E, 4c | jadro PR | kotvy a prílohy v Notion |
| 1 AMOR | rajstav-myslienkova-mapa | 0.1.0 v PR | šablóna 2.4, kotva 1.3 | jadro PR | kreatívne myšlienkové mapy |
| 1 AMOR | rajstav-mail-schranka | 0.1.0 v PR | [KatalogPravidiel 9c](https://app.notion.com/p/41d2c5163565815f8493d7a5a7f83a3f) | pribalený, skúška práce so schránkou v Claude 19. 11. 2026, výber v novom chate overiť po inštalácii | čítanie, koncepty s prílohami, odoslanie na pokyn a kontrola v Odoslaných; bez nástrojov Claude in Chrome v relácii náhradný postup podľa references/zdroje.md (kotva 1.5, 26. 11. 2026) |
| 4 Stavebné zákazky | rajstav-sadzby-prieskum | v1 | 4.0.1 AN – metodika 4.3, GROUP L1b, H-WEB | zaradený, 3 formálne výhrady (1.4.1) | predbežná jednotková sadzba, keď AN nemá cenu |
| 4/5 Zákazky | zmluva-subdodavatel | 0.1.0 v PR | vzor 5.1.1 Hričov – záznam 9; kotva 1.4.1 | zaradený – vzor, test na 2. zákazke otvorený | subdodávateľská zmluva, poskytnutie kapacít § 34 ZVO |
| 8 Web | web-quality-audit | v1 | 8.1 MasterWeb – overiť v etape 6 | evidovaný, zaradenie v etape 6 | celková kvalita webu |
| 8 Web | frontend-visual-qa | v2 | 8.1 MasterWeb – overiť v etape 6 | evidovaný, zaradenie v etape 6 | vizuálna a responzívna kontrola |
| 8 Web | website-mapper-lite | v2 | 8.1 MasterWeb – overiť v etape 6 | evidovaný, zaradenie v etape 6 | mapa URL a základný audit |

„Zaradený“ znamená, že je overený voči Master časti a PR ho použije pri úlohe z daného podsystému. „Evidovaný“ znamená, že skill existuje, ale jeho súlad s Master časťou overí až príslušná etapa.

## Zaradení agenti (kód mimo PR, na D:\1Rajstav)

| Podsystém | Agent | Master zdroj | Stav | Kedy smerovať |
| --- | --- | --- | --- | --- |
| 4 Stavebné zákazky | AN – AgentNacenenia, Shared Construction Core (Responder, Drawing Analyzer, Takeoff, Method Planner, Pricing/KROS, Customer Quotation) | 4.0.1; metodika 4.3 (8 krokov, Human Approval) | zaradený; K5 FINAL P4 ACCEPTANCE PASS | výkresy, výmery, nacenenie výkazu, návrh ponuky |
| 4 Stavebné zákazky | AV – AgentVRN | 4.0.2; príručka CENKROS | zaradený s výhradou – orchestrácia AT–AN–AV neprijatá (stav 3. 11. 2026) | VRN, zariadenie staveniska, doprava, zimné a iné prirážky, verzie V1…Vn |
| 5 VO zákazky | AT – AgentTender | 5.0.1 (overí etapa 2) | evidovaný | súťažné podklady, BID/NO-BID filter, kompletizácia ponuky |

Agent sa spúšťa iba cez existujúci funkčný nástroj v prostredí so skutočným prístupom k jeho zdrojom. Názov aplikácie ani nájdenie D: spustenie nepotvrdzujú. Ak prístup v relácii chýba, PR pripraví zadanie pre agenta a zapíše medzeru; výpočty agenta nenahrádza.

## Smerovanie 4 Stavebné zákazky (etapa 1)
1. Výkresy, výmery, nacenenie výkazu a návrh ponuky → AN (8 krokov metodiky 4.3).
2. Položka bez ceny v AN → rajstav-sadzby-prieskum → sadzba PRELIMINARY_ASSISTANT_RATE späť do AN; nikdy záväzná.
3. VRN, zariadenie staveniska, doprava, prirážky → AV, nie rajstav-sadzby-prieskum.
4. Rozpor vo výmere (napr. tonáž) → AN Takeoff; nie je to úloha sadzieb.
5. Subdodávka alebo kapacity → zmluva-subdodavatel.
6. Výsledok a rozhodnutie → kotva zákazky cez rajstav-vystup-do-notion; cenu a podanie schvaľuje majiteľ.
Vyradené: navrhovaný skill vykaz-ponuka (duplicita krokov 5–7 AN, rozhodnutie 1.4.1).

## Smerovanie 9 SEO (vzor)
1. Meranie a review → aseo-review → nálezy do aseo-plan-decide.
2. Technický audit → aseo-tech-audit → nálezy do aseo-plan-decide.
3. Rozhodnutie → aseo-plan-decide → VYKONAŤ do aseo-zasah-wp, ostatné do registra zásahov.
4. Zásah → aseo-zasah-wp → register zásahov, účinok hodnotí aseo-review.
5. Kotvy SEO patria do 9.1 GSC_SEO table, nie do 1.5. PR o nich nerozhoduje mimo pravidiel 9.1-2.

## Otvorené výhrady
Etapa 0 (ASEO):
- aseo-zasah-wp a aseo-plan-decide stále obsahujú vetu, že v cloude bez prehliadača sa zásah nevykonáva. Protokol 4 ASEO (10D, 10E) overil cloudový zápis title a meta cez Z-007 v2 a bránu 10F. Návrh úpravy čaká na uloženie majiteľom. Do uloženia platí text skillu.
- Rámec 1.1 ASEO uvádza, že agent číta pri každom behu stránku 5 ASEO- CIELE CYKLU. Skilly ju zatiaľ neuvádzajú; je iba v prompte úlohy PULSE.
- Skilly nemajú v texte číslo verzie. Verzia je iba v Claude (v1–v3).
- aseo-tech-audit ešte nemal ostrý beh. Prvý je naplánovaný na 1. 12. 2026.

Etapa 1 (rajstav-sadzby-prieskum, odovzdané podsystému 4):
1. Názvy polí výstupu overiť voči an_contract.py po GROUP O1 (rate→other_rate, rate_source→source).
2. Firemný cenník: `_claude_staging/RAJSTAV_CENNIK/` v skille vs. owner_rate_store v AN – zjednotiť.
3. Chýba riadok verzie, Master zdroj a Krok 0 podľa štandardu – doplniť pri najbližšej úprave.

Pripojenia cez Chrome (9c, 10c, kotva 1.5, 26. 11. 2026):
- rajstav-mail-schranka a ciele 10c cez prihlásený lokálny Chrome predpokladajú priame nástroje Claude in Chrome. V Claude Code relácii na D:\1Rajstav chýbali; overenie schránky prebehlo náhradne cez majiteľa. Či fungujú v inom Claude prostredí, zostáva neoverené. Postup je v references/zdroje.md.

## Dostupnosť v konkrétnom prostredí
V balíku PR sú jadro, Notion, mapa, zmluva-subdodavatel a rajstav-mail-schranka. ASEO, webové skilly, sadzby a agenti sú externé súčasti. Záznam v tabuľke nie je dôkazom ich dostupnosti v každom chate. Pri chýbajúcej súčasti dokončiť dostupnú prípravu a oznámiť konkrétnu medzeru. V ChatGPT možno podľa zadania použiť dostupný samostatný postup rajstav-seo-webmaster; nie je totožný so štyrmi skillmi ASEO.
