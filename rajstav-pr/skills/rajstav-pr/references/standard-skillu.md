# Technický štandard skillu PR a šablóna Master → skill

Verzia 0.1.1 (17. 11. 2026, nadväzuje na etapu 0, kotva 1.4.0). Štandard vychádza zo štyroch overených skillov ASEO, ktoré slúžia ako vzor. Platné názvy a označenia existujúcich skillov sa nemenia.

## 1. Štandard
| Prvok | Pravidlo | Vzor ASEO |
| --- | --- | --- |
| Názov | Existujúce názvy zachovať. Nové: `<prefix podsystému alebo agenta>-<činnosť>`, malé písmená, pomlčky. Spoločné postupy začínajú `rajstav-`. | aseo-review, rajstav-vystup-do-notion |
| description | Po slovensky: čo robí, kedy ho použiť a v zátvorke podsystém alebo agent. Bez marketingu. | „… (agent 9.0.1 ASEO)“ |
| Verzia | Na začiatku tela uviesť riadok „Verzia postupu X.Y.Z (dátum)“. Pri existujúcich skilloch ho doplniť až pri ich najbližšej úprave. | chýba – doplniť pri úprave |
| Zdroj | Uviesť Master stránku alebo databázu (URL alebo collection://) a čísla pravidiel. Neznáme číslo nevymýšľať a označiť ho ako NEOVERENÉ. | 9.1-2 KatalogPravidiel_SEO 1c–1j |
| Rozsah oprávnení | Čo skill smie a čo nie. Ak podsystém má úrovne, uviesť ich, napríklad A0–A3. | „Úroveň A0 (len čítanie)“ |
| Krok 0 – Kontext | Povinné načítanie pravidiel a posledného stavu; pri chýbajúcom samostatnom katalógu použiť overený Master a platnú metodiku; pri chýbajúcom nevyhnutnom pravidle pozastaviť iba dotknutý krok; ochrana proti duplicite kotvy alebo záznamu. | Krok 0 vo všetkých 4 |
| Kroky | Očíslované, s dôkazom a štítkami FAKT / ODVODENÉ / HYPOTÉZA / NEZNÁME. Chýbajúce dáta nie sú nula. | aseo-review krok 1–3 |
| Výstupy | Kotva v správnej databáze podsystému, register a disk podľa 5c. Ak disk nie je dostupný, uviesť NEULOŽENÉ NA DISK. | Krok 4 „Výstupy (pravidlo 1j)“ |
| Zakázané | Krátky zoznam zakázaných krokov. | sekcia Zakázané |
| Odovzdanie | Komu skill odovzdáva výsledok. | review → plan-decide → zasah-wp |

## 2. Šablóna SKILL.md

```
---
name: "<prefix>-<cinnost>"
description: "<Čo robí> – <kedy ho použiť> (<podsystém alebo agent>)."
---

# <name> – <krátky názov>

Verzia postupu 0.1.0 (<dátum>). Zdroj: <Master stránka / collection://>; pravidlá <čísla>.
Rozsah: <čo smie> / <čo nesmie>. Odovzdáva: <ďalší skill alebo majiteľ>.

## Krok 0 – Kontext (povinné)
1. Načítať <overený Master zdroj / KatalogPravidiel / platnú metodiku>. Ak chýba samostatný katalóg, nepovažovať to automaticky za vecnú absenciu pravidiel. Pozastaviť iba krok bez nevyhnutného podkladu.
2. Načítať posledný stav: <kotva / register>.
3. Overiť, že rovnaký záznam ešte neexistuje.

## Krok 1 – <vstupy a dáta>
## Krok 2 – <spracovanie>
## Krok 3 – <rozhodnutie alebo výsledok>

## Krok 4 – Výstupy
1. Kotva: <databáza podsystému>, názov podľa 4c.
2. Register alebo tabuľka: <ak existuje>.
3. Disk: <cesta podľa 5c> alebo NEULOŽENÉ NA DISK.
4. Správa majiteľovi: 3–5 riadkov.

## Zakázané
<zoznam>
```

## 3. Postup Master → skill (kontrolný zoznam)
1. Načítať Master časť podsystému (iba čítanie) a platné zdroje podľa register-zdrojov.json; ak samostatný katalóg neexistuje, použiť overenú metodiku.
2. Každú položku zaradiť podľa kľúča 1.3-1: postup → skill, šablóna → súčasť skillu, pravidlo → odkaz na katalóg, znalosť a kotva ostávajú v Notion, zastarané → návrh na archiváciu.
3. Overiť, či skill už neexistuje (register-skillov.md, zoznam skillov v prostredí). Existujúci skill nekopírovať. Iba ho zmapovať a zaradiť.
   3a. Overiť aj existujúcich agentov podsystému (napr. AN, AV, AT v 4.0.x). Ak agent úlohu už vykonáva, skill nevytvárať a doplniť iba smerovanie do registra (doplnené v etape 1, kotva 1.4.1).
4. Pre nový skill nájsť skutočný príklad v podkladoch. O vstup požiadať iba ak nevyhnutne chýba.
5. Napísať SKILL.md podľa šablóny. Uviesť zdroj, čísla pravidiel a verziu.
6. Otestovať na 1–2 reálnych úlohách a výsledok zapísať do kotvy 1.4.x.
7. Doplniť register-skillov.md a zvýšiť verziu PR. Zmenu evidovať v kotve 1.5.
