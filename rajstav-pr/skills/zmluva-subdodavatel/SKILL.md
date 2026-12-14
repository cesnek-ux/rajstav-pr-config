---
name: "zmluva-subdodavatel"
description: "Pripraviť alebo skontrolovať subdodávateľskú zmluvu o dielo Rajstavu, keď Rajstav zadáva časť zákazky subdodávateľovi alebo potrebuje poskytnutie kapacít do súťaže (4 Stavebné zákazky, 5 VO zákazky)."
---

# zmluva-subdodavatel – subdodávateľská zmluva o dielo

Verzia postupu 0.1.0 (16. 11. 2026). Zdroj: vzor `assets/vzor_zmluva_subdodavatelska_2026-11-16.docx`, vytvorený a uložený v Notion 5.1.1 Hričov, záznam „9 Subdodávateľská zmluva o dielo – návrh a vzor“ (https://app.notion.com/p/41a2c516356581908a6def9d1c9ec5d6); evidencia kotva 1.4.1 (https://app.notion.com/p/41a2c5163565813d8aabf25aa0990c1e). KatalogPravidiel podsystému 4: NEOVERENÉ – neexistuje.
Rozsah: smie pripraviť návrh zmluvy, doplniť údaje zo zákazky, porovnať ju s hlavnou zmluvou a označiť riziká. Nesmie zmluvu odoslať, podpísať ani vydávať za právne stanovisko. Odovzdáva: majiteľovi na rozhodnutie a advokátovi na kontrolu.

## Krok 0 – Kontext (povinné)
1. Načítať aktuálny vzor (záznam Hričov 9) a kotvu zákazky v Notion. Zákazku určiť z kontextu; miesto uloženia určuje zákazka (4.1 súkromné, 5.1 VO).
2. Načítať hlavnú zmluvu alebo návrh ZoD zákazky: termíny, splatnosť, pokuty, záruky, zábezpeky, NFP, kontrola. Ak chýba, zmluvu pripraviť ako všeobecnú a v hlásení uviesť NEZNÁME podmienky hlavnej zmluvy.
3. Overiť, či k zákazke už zmluva so subdodávateľom neexistuje; existujúcu aktualizovať, nie duplikovať.

## Krok 1 – Vstupy
- Subdodávateľ: identifikácia (overiť v ORSR/ŽRSR), platca/neplatca DPH, poistenie, oprávnenia.
- Rozsah prác: položky z výkazu výmer (Príloha 1) – výmery a ceny berie z AN (4.0.1), nepočíta ich nanovo.
- Režim: iba subdodávka, alebo aj poskytnutie kapacít podľa § 34 ods. 3 ZVO (článok 3 vzoru). Podmienku účasti prepísať doslovne zo súťažných podkladov.
- Údaje Rajstavu: Rajstav s.r.o., Kostolná 32/4, 015 01 Rajec, IČO 54 361 460, neplatiteľ DPH, OR Mestského súdu Žilina, Sro, vl. 79010/L, konateľ Ing. Ľuboš Cesnek (zdroj: D:\1Rajstav\…\1 Súťaženie Hričov sportový areál\Subdodavatelia_Benko\Benko_01). Bankové spojenie prevziať z toho istého zdroja.
- Ak k zákazke existuje Zmluva o budúcej zmluve alebo Zmluva o poskytnutí kapacít (napr. Benko_01, Benko_04), rozsah a referenciu prevziať z nich a v čl. 1 uviesť nadväznosť.

## Krok 2 – Spracovanie (back-to-back)
| Bod hlavnej zmluvy | Vo vzore | Pravidlo |
| --- | --- | --- |
| splatnosť | čl. 6.2 | subdodávateľovi nie kratšia ako Rajstav dostane, ak sa nedohodne inak; nad 30 dní zdôvodniť (§ 340b ObchZ) |
| záruka | čl. 9 | rovnaká dĺžka, beh od prevzatia hlavného diela; zádržné 5 % alebo banková záruka |
| pokuty | čl. 10 | vlastné pokuty primerané so stropom; sankcie hlavného objednávateľa preniesť ako náhradu škody |
| termíny | čl. 4, Príloha 2 | rezerva voči hlavnej zmluve |
| NFP, kontrola | čl. 6.5, 7.3 | prenesené, ak je zákazka z verejných zdrojov |
| účinnosť | čl. 1.3 | až po uzavretí hlavnej zmluvy |
Neznáme údaje nechať ako žlté polia `[...]`; nevymýšľať čísla, mená ani IČO. Štítky FAKT / PREDPOKLAD / NEZNÁME používať v hlásení.

## Krok 3 – Výsledok
- DOCX zmluvy z `assets/` so žltými poľami a interným kontrolným listom na konci.
- Krátka tabuľka rozdielov voči hlavnej zmluve a zoznam rizík pre Rajstav (najmä cash-flow a sankcie).

## Krok 4 – Výstupy
1. Kotva: záznam v databáze zákazky (napr. 5.1.1 alebo 4.1-1), postup rajstav-vystup-do-notion; DOCX do Files & media aj do tela.
2. Register: odkaz v kotve 1.4.x pri zmene vzoru.
3. Disk: priečinok zákazky na D:\1Rajstav podľa 5c (vzor: …\5_Súťaženie_UVO\5.1 Súťaženie_súťaže\1 Súťaženie Hričov sportový areál), inak NEULOŽENÉ NA DISK.
4. Správa majiteľovi: 3–5 riadkov, čo doplniť a že pred podpisom je potrebná kontrola advokátom.

## Zakázané
- Odoslať zmluvu subdodávateľovi alebo ju podpísať.
- Vydávať návrh za právne stanovisko alebo tvrdiť jeho právnu bezvadnosť.
- Dopĺňať nepotvrdené identifikačné údaje, ceny alebo podmienky.
- Prepočítavať výmery a ceny mimo AN.
