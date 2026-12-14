# Postup Roundcube – technické detaily (overené 16.–19. 11. 2026)

| Úloha | Overený spôsob |
| --- | --- |
| Kontrola prihlásenia | otvoriť `?_task=mail&_mbox=Drafts`; `rcmail.message_list.rowcount` > 0 alebo viditeľný zoznam |
| Priečinok zákazky (príklad) | `INBOX.1Rozpracovan%26AOk--%20Nacenen%26AOk-%20VO%20Uvo%20ePVO.4-14%20Martin%20prer%26AOE-bka%20Rampy` – názov zistiť z `rcmail.env.mailboxes` |
| Zoznam správ | `[...document.querySelectorAll('#messagelist tbody tr')].map(tr=>atob(tr.id.replace('rcmrow',''))+' '+tr.innerText)` |
| Výber v zozname | `rcmail.message_list.select('<UID>')` (UID ako text, nie base64) |
| Text tela | `#composebody` (value) – obyčajný text, citácia pôvodného mailu skrátená s `> ` |
| Prílohy | `file_upload` iba zo `/mnt/user-data/uploads/`; z `/mnt/user-data/outputs/` je odmietnuté |
| Ref prvkov | platí len po `find` na aktuálnej stránke; ref file inputu býva ref_176–ref_186 |
| Uloženie | `rcmail.command('savedraft')` |
| Odoslanie | `rcmail.command('send', {})` – bez `{}` padá chyba `nocheck` |
| Kôš | `rcmail.env.trash_mailbox` = `Trash`; po `delete` zoznam znova načítať |
| Prílohy zadávateľa | preposlanie `&_forward_uid=<N>` prenesie originálne prílohy; nepotrebné odstrániť |
| Čakanie | po uložení 4 s, po odoslaní 8–10 s |

Test 19. 11. 2026: koncept na cesnek@rajstav.sk s prílohou .txt → uloženie → odoslanie → Odoslané → doručenie do INBOX → oba testy presunuté do Koša. Výsledok OK.
