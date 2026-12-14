# Návod pre ChatGPT, Codex, Gemini a iné AI nástroje

Zdroj pravdy: KatalogPravidiel 9c (https://app.notion.com/p/41d2c5163565815f8493d7a5a7f83a3f).

## Princíp
Prístup do schránky = lokálny Chrome majiteľa, v ktorom je WebHouse prihlásený. AI sa nikdy neprihlasuje a heslo nepozná. Cloudový prehliadač (ChatGPT agent, Codex cloud) nemá cookies majiteľa, preto sa v ňom schránka bez prihlásenia neotvorí – zabezpečená prihlasovacia výzva môže skončiť stavom `declined` ešte pred WebHouse.

## Codex a ChatGPT
1. Vyhľadaj dostupný nástroj na ovládanie prehliadača v aktuálnej relácii. Použi pripojený lokálny Chrome majiteľa, ak je dostupný. Inak použi cloudový prehliadač, ak umožňuje majiteľovi prevziať kartu a prihlásiť sa podľa pravidla 9c. Pri prihlasovacom formulári odovzdaj majiteľovi prihlásenie v tej istej karte podľa možností nástroja. Heslá, kódy ani údaje relácie nikdy nepýtaj v chate. Pri nedostupnom prehliadači alebo prevzatí pomenuj prekážku.
2. Pri overení neprečítaných otvor `https://mail.webhouse.sk/?_task=mail&_mbox=INBOX`, over účet cesnek@rajstav.sk a prečítaj počítadlo celého priečinka Doručená pošta. Správy pri tejto kontrole neotváraj. Nulu uveď iba ak ju potvrdzuje zobrazený stav priečinka.
3. Pri práci so správami použi ovládacie prvky Roundcube. Pri koncepte over adresáta a prílohy v uloženom koncepte. Prílohy pridávaj cez nástroj na nahrávanie súborov dostupný v aktuálnej relácii. Odosielaj iba po výslovnom súhlase a over výsledok v Odoslaných.
4. Overenie v jednej relácii preukazuje prístup v tejto relácii. V novej relácii over prístup znova. Webmailový postup nevyžaduje SSH.

## Prvá kontrola v novom nástroji
1. Kde beží prehliadač: lokálny Chrome majiteľa, alebo cloud?
2. Test bez prihlasovania: otvoriť `https://mail.webhouse.sk/?_task=mail&_mbox=Drafts`. Zoznam konceptov = funguje. Prihlasovací formulár = nástroj nepoužíva profil majiteľa.
3. Vie nástroj nahrať súbor do skrytého file inputu a spustiť JavaScript v stránke? Na tom stojí koncept s prílohami a odoslanie.

## Varianty
| Stav | Postup |
| --- | --- |
| Nástroj ovláda lokálny Chrome majiteľa (rozšírenie alebo MCP pripojený k bežiacemu Chrome s jeho profilom) | rovnaký postup ako SKILL.md Krok 0–5 |
| Iba cloudový prehliadač | prihlásiť sa môže iba majiteľ (prevzatie ovládania); inak pripraviť text mailu + prílohy ako súbory na ručné vloženie |
| Bez prehliadača | pripraviť text a prílohy; majiteľ vloží koncept sám |

## Pravidlá pre všetky nástroje
- Najprv koncept, odoslanie až po výslovnom súhlase majiteľa, potom overenie v Odoslaných.
- Heslo, kódy a údaje relácie nikdy nepýtať ani neukladať.
- Výsledok zapísať do kotvy zákazky v Notion podľa pravidla 4c.
