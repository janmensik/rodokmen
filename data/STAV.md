# Stav rodokmenu a pravidla práce



Tento soubor je vstupní bod. Po každém restartu (nová konverzace, zkrácený kontext) ho Gemini čte jako první,

pak konec `research_log.md` a sekci „Rozpracováno“.



## Pro koho

- Výchozí osoba: **Jan Menšík** (* 7. 1. 1980)

- Kdo s Gemini pracuje a jak chce komunikovat: Jan Menšík (česky, stručně, srozumitelně)



## Kde co je

| Soubor | Obsah |

|---|---|

| `data/osoby.py` | Přímí předci podle Kekulého čísla + rody, boční příbuzní, otevřené otázky, hypotézy. |

| `data/zaznamy.json` | Každý použitý zápis z matriky (klíč = název obrázku). |

| `data/svazky.json` | Matriční svazky (archiv, signatura, odkaz). |

| `data/prepisy.json` | Přepis originálu a český překlad každého zápisu. |

| `data/zvyrazneni.json` | Rámečky – které místo výřezu čteme. |

| `data/research_log.md` | Deník VŠECH hledání, i neúspěšných. |

| `data/udaje_od_rodiny.md` | Co řekla rodina, rodinné dokumenty. |

| `data/zajimavosti.md`, `data/pribeh.md` | Texty na web. |

| `data/archivni_dotazy.md` | Co by šlo zjistit jen v archivu. |

| `data/mista.json`, `data/dokumenty.json`, `data/web.json` | Mapa, rodinné fotky a dokumenty, nastavení webu. |

| `vyrezy/`, `zdroje/` | Výřezy zápisů pro web (1800 px) a v plném rozlišení. |

| `dokumenty/` | Rodinné dokumenty a fotky od uživatele (originály). |

| `pracovni/` | Pracovní soubory (stažené stránky, kontrolní obrázky) – nejdou na web. |

| `web/` | Rodinný web. `cd web && npm run data && npm run build`, náhled `npm run preview`. |



## Pravidla

1. Než něco ohlásím jako nové, prohledám `osoby.py`, `zaznamy.json` a `research_log.md` (jméno, místo, rok).

2. Údaj je „doloženo“ (doc) jen tehdy, když jsem ho přečetl přímo na snímku. Čtení od pomocníků ověřím sám.

3. Každé hledání (i neúspěšné) zapíšu do `research_log.md`.

4. Nejistá čtení označím (?) – nic nedomýšlím.

5. Ke každému novému zápisu: výřez (`tools/vyrez.py`), rámeček (`tools/ramecek.py`) a přepis s překladem.

6. Po změně dat spustím `python -I -X utf8 tools/kontrola.py` a otestuji `python -I -X utf8 tools/export_web.py`.

7. **Git a živý web (GitHub Pages):** Repozitář je na GitHubu (`https://github.com/janmensik/rodokmen.git`) a web na `https://janmensik.github.io/rodokmen/`. Po každé úpravě (noví předci, matriky, texty, úpravy kódu) proveď Git commit a push do větve `main` (`git push origin main`). GitHub Actions workflow automaticky zaktualizuje web.



## Rozpracováno (aktualizovat průběžně)

- 10. 11. 2026: V matrice narozených farnosti Krucemburk pro Staré a Nové Ransko (SOA Zámrsk / ARON, sign. 8327, sn. 47, 2. zápis r. 1820) nalezen a primárně doložen pra-pradědeček 7. generace **Jan Holánek** (* 18. 6. 1820 Staré Ransko čp. 45):
    - Narozen a pokřtěn 18. 6. 1820 ve Starém Ransku čp. 45 kaplanem Josefem Flepplem jako Jan.
    - Otec: **Josef Holánek** (č. 176), mistr kovářský ze Starého Ranska čp. 45, poddaný panství Polná.
    - Matka: **Barbora** (č. 177), katolička, manželská dcera **Jana Slámy** (č. 354), mistra tesařského ze Starého Ranska čp. 33 a **Alžběty rozené Dymáčkové** (č. 355) z Ranska.
    - Kmotři: Jan Schmoranz, mistr kolářský ze Starého Ranska čp. 49 a Kateřina manželka jeho.
    - Zvláštní hodnota zápisu: přímo a nezvratně dokládá datum i místo narození Jana Holánka (* 1820), potvrzuje kovářské řemeslo jeho otce Josefa Holánka i rodný dům čp. 45 a povyšuje další 2 předky v 9. generaci v tesařské linii ze stavu am na doc (**č. 354 Jan Sláma** a **č. 355 Alžběta Dymáčková**).
    - V rodokmenu celkem evidováno **252 přímých předků** (z toho **83 doložených primárních zápisů** v **92 svazcích**, **108 řádků deníku hledání**).

- 8. 11. 2026: V matrice narozených farnosti Krucemburk pro Nové a Staré Ransko (SOA Zámrsk / ARON, sign. 711, sn. 183, Fol. 180, 2. zápis r. 1854) nalezena a primárně doložena prapraprababička 6. generace **Julie Šímová** (* 16. 3. 1854 Staré Ransko čp. 46):
    - Narozena 16. 3. 1854 ve Starém Ransku čp. 46, pokřtěna 18. 3. 1854 kaplanem Ferdinandem Rimešem.
    - Otec: **Matěj Šíma** (č. 90), katolík, **kovolijec** (v rodinné tradici dosud chybně tradováno jako 'horolezec' – opraveno a doloženo z originálního rukopisu!), manželský syn **Tomáše Šímy** (č. 180), drába z Ranska čp. 2 a **Marie rozené Halíkové** (č. 181) z Volešné (Olešné) čp. 25 okresu Přibyslavského.
    - Matka: **Františka** (č. 91), manželská dcera **Františka Bena** (č. 182), mistra hamernického z Ranska čp. 41 a **Karoliny rozené Králíčkové** (č. 183) z České Kamenice.
    - Kmotři: Jan Šíma, kovolijec z Ranska čp. 84 a jeho manželka Marie Šímová.
    - Zvláštní hodnota zápisu: povyšuje Julii Šímovou (č. 45) ze stavu `fam` na `doc`, vyvrací a napravuje letitý rodinný omyl ohledně profese Matěje Šímy (byl to kovolijec v raneckých železárnách, nikoli 'horolezec') a primárně potvrzuje a dokládá dalších 6 předků v hutnických a řemeslnických liniích (č. 90, 91, 180, 181, 182, 183).
    - V rodokmenu celkem evidováno **252 přímých předků** (z toho **82 doložených primárních zápisů** v **91 svazcích**, **107 řádků deníku hledání**).

- 8. 11. 2026: Ve farním indexu narozených farnosti Krucemburk (SOA Zámrsk / ARON, sign. 2985, sn. 24, litera H, 7. zápis pod rokem 1889) nalezen a primárně doložen pradědeček 5. generace **Julius Holánek** (* 20. 7. 1889 Staré Ransko čp. 55):
    - Úřední zápis farního úřadu: *'55 Holánek Julius (František) Ransko ... 20 července TI 124'*.
    - Potvrzuje přesné datum narození (20. 7. 1889), rodný dům (Staré Ransko čp. 55), otce Františka Holánka (zámečníka v čp. 55) a odkazuje na navazující farní matriku narozených Ranska označenou literou TI, folio 124 (kniha dosud uložená na příslušném matričním úřadě z důvodu 100leté ochranné lhůty).


- 7. 11. 2026: V matrice oddaných farnosti Krucemburk (SOA Zámrsk / ARON, sign. 2975, sn. 42, Pag. 74, 3. zápis r. 1816) nalezen a primárně doložen sňatek pra-pra-prarodičů 9. generace **Jana Kasala** (* 1792) a **Apoleny Kasalové** (* 1784):
    - Oddáni 11. 8. 1816 v chrámu sv. Mikuláše v Krucemburku kaplanem Josefem Flepplem (dům čp. 43).
    - Ženich: Jan Kasal (č. 378), 25 let, svobodný (* 1792), syn Václava Kasala, familianta z Krucemburku (č. 756).
    - Nevěsta: Apolena Kasalová (č. 379), 29 let, svobodná (* 1784), dcera Františka Kasala, familianta z Krucemburku čp. 43 (č. 758).
    - Svědkové: Jakub Pátek, rychtář a Jan Pytlík, soused z Krucemburku.
    - Zvláštní hodnota zápisu: spojuje rodové linie Kasalů v 9. a 10. generaci, dokládá přesné datum sňatku předků 7 měsíců před narozením dcery Josefy (* 6. 3. 1817) a potvrzuje status familiantů na panství Polná.
    - V rodokmenu celkem evidováno **252 přímých předků** (z toho **80 doložených primárních zápisů** v **90 svazcích**, **105 řádků deníku hledání**).

- 7. 11. 2026: V matrice narozených farnosti Krucemburk (SOA Zámrsk / ARON, sign. 708, sn. 40, Pag. 72, 1. zápis r. 1784) nalezena a primárně doložena pra-pra-prababička 9. generace **Apolena Kasalová** (* 13. 4. 1784 Krucemburk čp. 23):
    - Narozena 13. 4. 1784 v Krucemburku čp. 23, pokřtěna téhož dne kaplanem Václavem Heřmanem jako Apollonia (vyhledáno pomocí generálního farního indexu sign. 714 sn. 24 pod zápisem 'Kasal Apolena E 72').
    - Otec: František Kasal (č. 758, 'Kassal Franciscus casarius, uxor Anna subditi Polna').
    - Matka: Anna (č. 759).
    - Kmotra: Apolena, manželka Jana Novotného, domkaře z Krucemburku; svědek: Václav Bukovský, barvíř z Krucemburku.
    - Zvláštní hodnota zápisu: přináší přesné datum narození a původ Apoleny Kasalové (13. 4. 1784 v Krucemburku čp. 23) a přímo potvrzuje rodiče Františka Kasala a Annu v 10. generaci.
    - V rodokmenu celkem evidováno **252 přímých předků** (z toho **79 doložených primárních zápisů** v **90 svazcích**, **104 řádků deníku hledání**).

- 7. 11. 2026: V matrice narozených farnosti Krucemburk (SOA Zámrsk / ARON, sign. 708, sn. 61, Pag. 113, 4. zápis r. 1792) nalezen a primárně doložen pra-pra-pradědeček 9. generace **Jan Kasal** (* 3. 5. 1792 Krucemburk):
    - Narozen 3. 5. 1792 v Krucemburku čp. 49 (79), pokřtěn téhož dne kaplanem Janem Sauzerem jako Jan (vyhledáno pomocí generálního farního indexu sign. 714 sn. 25 pod zápisem 'Kasal Jan * 1792 E 113').
    - Otec: Václav Kasal (č. 756, 'Wácslaw Kasal').
    - Matka: Magdalena dcera Vytiskova (č. 757, 'Magdalena dcera Wytiskowa').
    - Kmotři: Jakub Paukert a Eva Podstatnická.
    - Zvláštní hodnota zápisu: potvrzuje otcovství Václava Kasala (č. 756) a odhaluje novou přímou předkyni v 10. generaci – matku **Magdalenu rozenou Vytiskovou (č. 757)**.
    - V rodokmenu celkem evidováno **252 přímých předků** (z toho **78 doložených primárních zápisů** v **90 svazcích**, **103 řádků deníku hledání**).


- 7. 11. 2026: V matrice narozených farnosti Krucemburk (SOA Zámrsk / ARON, sign. 705, sn. 104, Pag. 201, poslední zápis r. 1776) nalezena a primárně doložena pra-pra-prababička 9. generace **Kateřina Pátková** (* 9. 11. 1776 Chlum čp. 58):
    - Narozena 9. 11. 1776 v Chlumu čp. 58, pokřtěna 10. 11. 1776 kaplanem Janem Daňkem jako Catharina (vyhledáno pomocí generálního farního indexu sign. 713 sn. 32 pod zápisem '58 Chlum Pátek Catharina IV 201').
    - Otec: Martin Pátek (č. 754), sedlák ('Pátek Martinus rusticus'), poddaný panství Chrást ('Subditi Chrastenses').
    - Matka: Magdalena (č. 755), manželka Martina Pátka.
    - Kmotra: Anna, manželka ševce Vojtěcha Staňka z Chlumu; svědek: Matěj Tejřaj, kolář z Chlumu.
    - Zvláštní hodnota zápisu: přináší přesné datum narození a místo původu Kateřiny Pátkové (Chlum čp. 58) a odhaluje novou předkyni v 10. generaci – matku **Magdalenu (č. 755)**.
    - V rodokmenu celkem evidováno **251 osob** (z toho **77 doložených primárních zápisů** v **89 svazcích**, **102 řádků deníku hledání**).

- 7. 11. 2026: V matrice oddaných farnosti Krucemburk (SOA Zámrsk / ARON, sign. 2975, sn. 23, Pag. 36, předposlední zápis r. 1794) nalezen a primárně doložen sňatek pra-pra-prarodičů 9. generace **Tomáše Pospíchala** (* cca 1763/1764 Chlum) a **Kateřiny Pátkové** (* cca 1774/1775 Krucemburk čp. 122):
    - Oddáni 28. 1. 1794 v chrámu sv. Mikuláše v Krucemburku kaplanem Janem Sauzerem (vyhledáno pomocí generálního farního indexu sign. 714 sn. 86 pod zkratkami 'Pospichal Tomáš I: 36' a 'Patek Kateřina I: 36').
    - Ženich: Tomáš Pospíchal (č. 376), 30 let (* cca 1763/1764), svobodný katolík z Chlumu (syn chalupníka Vojtěcha Pospíchala z Chlumu).
    - Nevěsta: Kateřina Pátková (č. 377), 19 let (* cca 1774/1775), svobodná katolička z Krucemburku čp. 122 (dcera domkaře Martina Pátka z Krucemburku čp. 122).
    - Svědci: Vojtěch Křesťan a Václav Paufr z Krucemburku.
    - Zvláštní hodnota zápisu: upřesňuje věk obou snoubenců a potvrzuje rodinné vazby do Chlumu a Krucemburku čp. 122 pro 10. generaci (Vojtěch Pospíchal č. 752 a Martin Pátek č. 754).
    - V rodokmenu celkem evidováno **250 osob** (z toho **76 doložených primárních zápisů** v **88 svazcích**, **101 řádků deníku hledání**).

- 7. 11. 2026: V matrice Krucemburku (SOA Zámrsk – ARON, sign. 709, sn. 10, Fol. 6) ověřeno a doloženo:
  - Narození a křest **Josefy Kasalové** (* 6. 3. 1817 Krucemburk čp. 43, č. 189), manželské dcery domkaře Jana Kasala a Apoleny rozené Kasalové.
  - Zápis výslovně uvádí otce Jana Kasala jako syna Václava Kasala ('syn Waclawow domkař z Krucemberka') a matku Apolenu jako dceru Františka Kasala a Anny rozené Krupkové z Krucemburku.
  - Plně doloženi 3 noví předci v 10. generaci:
    - **Václav Kasal** (č. 756, domkař v Krucemburku, otec Jana Kasala).
    - **František Kasal** (č. 758, domkař v Krucemburku čp. 43, otec Apoleny Kasalové).
    - **Anna Krupková** (č. 759, matka Apoleny Kasalové).
  - Databáze: **248 osob**, **74 doložených zápisů**, **88 svazků**, **99 řádků deníku**.

- 21. 10. 2026: Import předků z GEDCOM (`dokumenty/export-Forest.ged` z Geni.com):

  - Načteno 43 nových předků v 8. až 11. generaci (roky 1630–1780) v liniích Holánek, Sláma, Dymáček, Žundálek, Škoda, Dobrovolný, Chlebeček (stav `mh`).

  - Odhalena nejstarší známá řemesla: mlynář Řehoř Škoda (* 1643), slévač a správce hutě Tomáš Dymáček (* 1664), šafář Jan Žundálek (* 1677), kováři a slévači.

  - V rodokmenu evidováno celkem **100 osob** (z toho 3 doložené zápisy v matrikách).

- 21. 10. 2026: Doplněno od uživatele pro větev Julie Menšík Čákiové:

  - Otec Miloslava Čákiho: **Juraj (Jiří) Čáki** (* asi 1921, č. 12).

  - Matka Miloslava Čákiho: **Marie Čákiová roz. Bubancová** (č. 13).

  - Otec Evy Čákiové: **Miroslav Krejzek** (1914–1978, č. 14).

  - Matka Evy Čákiové: **Věra Krejzková roz. Černá** (1917–2005, č. 15); její otec **Josef Černý** (č. 30) a 1 bratr.

  - Založeny rody Čákiových a Krejzkových/Černých v `LINES`. Kompletní 3. generace (všech 8 praprarodičů dětí č. 8–15).

- 21. 10. 2026: V matrikách Žlebů (SOA Praha – eBadatelna) ověřeno a doloženo:

  - Úmrtí Jana Jarolíma 1903 (Žleby 35, pag. 666, sn. 337, tuberkulóza, obuvník čp. 37, potvrzuje narození i sňatek v Dolní Krupé).

  - Narození a křest Jana Jarolíma 1863 (Žleby 10, pag. 285, sn. 290, nemanželský syn Barbory Jarolímové; nově odhaleni její rodiče obuvník Josef Jarolím a Kateřina roz. Táborská, otec Kateřiny Josef Táborský).

  - Narození a křest Emilie Jarolímové 1899 (Žleby 32, pag. 25, sn. 29, Žleby čp. 37; nově odhalen pradědeček Ignác Jeřábek, učitel v Čachotíně čp. 15).

  - Do rodokmenu přidáni 4 noví předci (Josef Jarolím č. 170, Kateřina Táborská č. 171, Ignác Jeřábek č. 174 a Josef Táborský č. 342).

- 21. 10. 2026: V matrikách Dolní Krupé (SOA Zámrsk – ARON) ověřeno a doloženo:

  - Sňatek Jana Jarolíma a Antonie Havlové 29. 5. 1888 v čp. 42 (sign. 5946, pag. 176–177, sn. 102). Jan (24 let, tovaryš obuvnický) a Antonie (31 let, svobodná v čp. 42). Potvrdil zesnulé rodiče: Jana Havla, mistra krejčovského, a Annu roz. Jeřábkovou.

  - Narození a křest Antonie Havlové 13. 1. 1857 v čp. 42 (sign. 2840, pag. 347–348, sn. 206, zápis č. 5). Dcera krejčího Jana Havla a Anny roz. Jeřábkové.

  - Na snímku 245 nalezen též křest bratra Ignáce Havla (* 9. 7. 1864 Dolní Krupá čp. 42).

  - Zápisy nově odhalily a plně doložily další 3 předky v 7. generaci:

    - **Martin Havel** (č. 172, domkař v Dolní Krupé čp. 42, † před 1857).

    - **Magdalena Dolanská** (č. 173, z Dolní Krupé čp. 22, † před 1857).

    - **Josefa Hoffmannová** (č. 175, z Frauenthalu / Pohledu čp. 5, † před 1864), manželka učitele Ignáce Jeřábka (č. 174, který žil v Jiříkově a dožil v Dolní Krupé čp. 42).

  - V rodokmenu evidováno celkem **103 osob** (z toho 5 doložených zápisů ze snímků matrik).

- 22. 10. 2026: Sjednocení datové struktury a zobrazení ve Stromu i profilech:

  - Vytvořen modul `tools/fakta.py` pro jednotné formátování let (`years`), struktury údajů (`structure`), podtitulků karet (`card_subtitle`) a extrakci všech údajů pro vyhledávání a mapu (`all_facts`).

  - Sjednocena data v `data/osoby.py`: životní události v jednotném pořadí (narození `*`, sňatek `×`, úmrtí `†`), povolání (`zam`), bydliště (`bydl`), dívčí příjmení (`roz`), původ (`puvod`) a pohřeb (`pohreb`).

  - Ve stromu (`tree_chart.py` / `tree.svg`) je zobrazení 100% jednotné: na 2. řádku vždy souhrnné roky (bez míchání celých dat narození), na 3. řádku vždy stejné pořadí `Povolání · Místo`.

  - V profilu osoby (`osoba/[slug].astro`) vytvořena přehledná strukturovaná karta životních údajů s jednotným pořadím položek a seznamem dětí.

  - Všechna původní data, místa na mapě i texty zachovány beze ztráty (ověřeno kontrolami a testovacím skriptem).

- 22. 10. 2026: Rozluštěna a plně doložena otcovská linie Menšíků pro doc. RNDr. Miroslava Menšíka (* 3. 8. 1906 Praha):

  - Policejní přihlášky Praha (NAČR, karton 388, sn. 88, Pag. 19n): nalezen originální záznam rodiny c. k. kancisty/poštovního úředníka **Franze Menschika** (* 1873 Jistebnice) a **Pauliny roz. Jirkovské** (* 1882 Praha), s dětmi Franz Paul (* 1901), Wlastimila (* 1902) a **Miroslav (* 1906)**. Uveden sňatek 8. 5. 1902 u Týna a stěhování 15. 8. 1906 do Podskalské (Nové Město čp. 355).

  - V Týnském chrámu v Praze (AHMP, TÝN O12, sn. 60, pag. 56, zápis č. 37) nalezen a přepsán sňatek 8. 5. 1902: **František Menšík** (* 8. 7. 1873 Jistebnice č. 56), c. k. strážník v Praze čp. 12-I, syn Josefa Menšíka, pekaře z Jistebnice č. 56 a Marie roz. Šmedkové; nevěsta **Pavlína Rosalie Jirkovská** (* 2. 11. 1882 Praha I čp. 12), dcera kamnáře Aloise Jirkovského a Aloisie roz. Tiché (dcery mistra krejčího Františka Tichého).

  - V matrice Jistebnice 16 (SOA Třeboň, kniha 4513, sn. 206, pag. 202, zápis č. 74) nalezen a přepsán křest Františka Xavera Menšíka (* 8. 7. 1873 Jistebnice č. 56): syn **Josefa Menšíka**, pekaře v Jistebnici č. 56 (syna Josefa Menšíka, pekaře v Jistebnici č. 156 a Barbory roz. Horychové) a **Marie** (dcery Antonína Šmedly, kostelníka v Jistebnici a Marie roz. Šobelové z Vlasenice).

  - V matrice Jistebnice 22 (SOA Třeboň, kniha 4519, sn. 60, pag. 118–119, zápis č. II) nalezen a přepsán sňatek Josefa Menšíka a Marie Šmedlové (31. 1. 1865): ženich **Josef Menšík** (* 18. 3. 1832 Jistebnice č. 156, pekař), syn pekaře **Josefa Menšíka st.** z čp. 156 (syna řezníka **Františka Menšíka** a **Anny roz. Dvořákové**) a **Barbory roz. Horychové** (dcery zedníka **Františka Horycha** a **Barbory roz. Dědové**); nevěsta **Marie Šmedlová** (* 18. 6. 1835 Jistebnice č. 48), dcera kostelníka **Antonína Šmedly** z čp. 48 (syna punčocháře **Antonína Šmedly st.** a **Anny roz. Kostkové**) a **Františky roz. Šebelové** (dcery správčího **Václava Šebeleho** z Vlasenic a **Apolonie**).

  - Tímto je linie Menšíků doložena o 6 generací zpět až k řezníku Františku Menšíkovi v Jistebnici (konec 18. století).

- 22. 10. 2026: Matrika Jistebnice 12 (SOA Třeboň, kniha 4509 – 1830–1836):

  - **Křest Josefa Menšíka** (* 18. 3. 1832, pokřtěn 20. 3. 1832 v Jistebnici čp. 156; sn. 46, fol. 46, 4. zápis). V oddací matrice 1865 bylo číslo strany chybně opsáno jako 76 namísto fol. 46 (ověřeno v dobovém indexu matriky). Otec Josef Menšík, pekař, syn Faustina [Františka] Menšíka, řezníka v Jistebnici a Anny roz. Dvořákové; matka Barbora, dcera Františka Horycha, zedníka v Jistebnici a Barbory roz. Dědové.

  - **Křest Marie Šmedlové** (* 18. 6. 1835, pokřtěna 18. 6. 1835 v Jistebnici čp. 48; sn. 122, fol. 122, 3. zápis). Přesně odpovídá citaci v oddací matrice. Otec Antonín Šmedla, punčochář v Jistebnici, syn Antonína Šmedly, punčocháře v Jistebnici a Anny roz. Kostkové; matka Františka, dcera Václava Šebeleho, správčího ve Vlasenicích a Apolonie.

- 22. 10. 2026: Matrika Týnského chrámu (AHMP, TÝN N19 – 1878–1893):

  - **Křest Pavlíny Rosalie Jirkovské** (* 2. 11. 1882, pokřtěna 12. 11. 1882 v Praze I čp. 12-I; sn. 77, fol. 67, 2. zápis). Otec Alois Jirkovský, kamnářský dělník v Praze (přiznal se k otcovství před farářem a svědky Janem Jirkovským a Karlem Jelínkem), syn Františka Jirkovského, hrnčíře z Kutné Hory, a Aloisie roz. Franzové z Prahy. Matka Aloisie Tichá, narozená v Praze (u sv. Apolináře), dcera již zemřelého krejčovského mistra v Praze Františka Tichého a zemřelé Anny roz. Svobodové z Prahy.

  - V zápisu zjištěno datum sňatku rodičů (1885 u Týna).

  - Do rodokmenu nově doplněni a doloženi další 3 předci v 6. generaci: **František Jirkovský** (č. 68), **Aloisie Franzová** (č. 69) a **Anna Svobodová** (č. 71).

- 22. 10. 2026: Kniha oddaných Týnského chrámu (AHMP, TÝN O10 – 1878–1889):

  - **Sňatek Aloise Jirkovského a Aloisie Marie Tiché** (19. 1. 1885 v Týnském chrámu; sn. 140, fol. 130, 2. zápis). Ženich Alois Jirkovský (25 let, * 7. 4. 1859, křtěn u sv. Haštala v Praze), kamnářský dělník v čp. 12-I, syn Františka Jirkovského, hrnčíře v Praze (z Kutné Hory) a Aloisie roz. Franzové z Prahy; nevěsta Aloisie Marie Tichá (26 let, * 12. 7. 1858, křtěna u sv. Apolináře v Praze), dcera Františka Tichého, mistra krejčího v Praze na Novém Městě čp. 501-II (rodilého z Březnice) a Anny roz. Svobodové z Prahy. Svědkové Eduard Zoliwetz a Jan Jirkovský.

  - V rodokmenu evidováno celkem **125 osob** (z toho **13 doložených primárních zápisů** ze snímků matrik ve 13 svazcích).

- 22. 10. 2026: Doplnění od uživatele pro rodinu Julie: babička **MUDr. Věra Krejzková roz. Černá** (č. 15, 1917–2005) byla lékařka (MUDr.) a žila v Žamberku. V Žamberku tak působili jako lékaři oba manželé MUDr. Miroslav Krejzek i MUDr. Věra Krejzková a později i jejich dcera MUDr. Iva Gajdošová.

- 22. 10. 2026: Matrika farnosti Nejsv. Trojice v Podskalí (AHMP, TRP N15 – 1905–1914):

  - **Křest doc. RNDr. Miroslava Menšíka** (* 3. 8. 1906, pokřtěn 9. 8. 1906 v Praze čp. 1717-II jako **Miroslav Vladimír**; sn. 56, pag. 49, zápis č. 89). Otec František Menšík (* 8. 7. 1873 Jistebnice čp. 56), c. k. civilní strážník, syn pekaře Josefa Menšíka a Marie roz. Šmedlové; matka Pavlína roz. Jirkovská (* 2. 11. 1882 Praha čp. 12-I), dcera kamnáře Aloise Jirkovského a Aloisie roz. Tiché. Kmotrem byl dědeček Alois Jirkovský (v zastoupení Františkem Bůžkem).

  - V policejní konskripci doloženi sourozenci doc. Miroslava Menšíka: bratr **František Pavel Menšík** (* 1901 Praha, † v dětství) a sestra **Vlastimila Menšíková** (* 1902 Praha).

  - V rodokmenu evidováno celkem **125 osob** (z toho **14 doložených primárních zápisů** ze snímků matrik ve 14 svazcích, 29 řádků deníku).

- 22. 10. 2026: Matrika farnosti sv. Haštala v Praze (AHMP, HŠ N15 – 1853–1863):

  - **Křest Aloise Jirkovského** (* 7. 4. 1859, pokřtěn 10. 4. 1859 v Praze I čp. 783; sn. 332, pag. 330, zápis č. 1). Otec František Jirkovský, tovaryš hrnčířský z Kutné Hory, manželský syn Václava Jirkovského, patentního invalidy (vysloužilého vojáka) v Čáslavi a Anny roz. Pilzové z Kutné Hory; matka Aloisie, manželská dcera Barbory Franzové, pradleny v Praze.

  - V zápisu odhalen sňatek rodičů 15. 2. 1852 u sv. Františka v Praze.

  - Do rodokmenu nově doloženi a zařazeni 3 předci v 7. generaci: **Václav Jirkovský** (č. 136), **Anna Jirkovská roz. Pilzová** (č. 137) a **Barbora Franzová** (č. 139).

  - V rodokmenu evidováno celkem **128 osob** (z toho **15 doložených primárních zápisů** ze snímků matrik v 15 svazcích, 30 řádků deníku).

- 22. 10. 2026: Matrika farnosti sv. Apolináře v Praze (AHMP, AP N30 – 1858–1859):

  - **Křest Aloisie Marie Tiché** (* 12. 7. 1858, pokřtěna 18. 7. 1858 v Praze II čp. 501; sn. 119, list 116, zápis č. 4, roční č. 1884, přijímací č. 2388). Otec František Tichý, mistr krejčovský v Praze čp. 501/2, rodilý z Březnice, manželský syn Josefa Tichého, vrchnostenského poddaného v Březnici a Anny roz. Satrové (Šatrové) z Koupě u Březnice; matka Anna, manželská dcera Václava Svobody, komisionáře od policie v Praze čp. 501/2 a Anny roz. Schneiderové z N. N.

  - Do rodokmenu nově doloženi a zařazeni 4 předci v 7. generaci: **Josef Tichý** (č. 140), **Anna Tichá roz. Satrová** (č. 141), **Václav Svoboda** (č. 142) a **Anna Svobodová roz. Schneiderová** (č. 143).

  - V rodokmenu evidováno celkem **132 osob** (z toho **16 doložených primárních zápisů** ze snímků matrik v 16 svazcích, 31 řádků deníku).

- 22. 10. 2026: Matrika oddaných farnosti Jistebnice (SOA Třeboň, Jistebnice 20 • 4517 – 1809–1831):

  - **Sňatek Josefa Menšíka st. a Barbory Horychové** (12. 2. 1828 v Jistebnici; sn. 20, fol. 19, zápis č. 8). Ženich Jozef Menssjk (26 let, svobodný, * cca 1801/1806), zdejší měšťan a pekař, bydliště čp. 165 (písařský přesmyk za rodné čp. 156 Menšíků); nevěsta Barbora (26 let, svobodná, * 3. 9. 1801 čp. 136), dcera Františka Horycha, mistra zednického a zdejšího měšťana v čp. 86 a Barbory roz. Dědové. Oddal kurát P. Jan Pavel Kaffka, svědky byli soused Vojtěch Matoušek a mlynář Václav Slavba.

  - V indexech Jistebnice (SOA Třeboň) dohledána další data:

    - Narození nevěsty Barbory Horychové: 3. 9. 1801 v Jistebnici čp. 136 (kniha 4534 sn. 23).

    - Narození ženicha Josefa Menšíka: 13. 7. 1806 v Jistebnici čp. 156 (kniha 4534 sn. 39).

    - Sňatek rodičů nevěsty Františka Horycha a Barbory Dědové: 18. 1. 1791 v Jistebnici čp. 136 (kniha 4537 sn. 11).

    - Sňatek bratra nevěsty Václava Horycha (* 1795) s Marianou Šmedlovou dne 18. 2. 1828 v Jistebnici (čp. 86) – Václav byl později v roce 1865 svědkem na svatbě synovce Josefa Menšíka ml. s Marií Šmedlovou.

  - V rodokmenu evidováno celkem **133 osob** (z toho **17 doložených primárních zápisů** ze snímků matrik v 17 svazcích, 32 řádků deníku).

- 22. 10. 2026: Rodina babičky MUDr. Ludmily Menšíkové roz. Pivničkové (* 1909 Praha – † 2007 Praha):
  - Zjištěn křestní výtah u sv. Apolináře (22. 8. 1909), promoce na LF UK v Praze (1934).
  - V policejních přihláškách a matrikách AHMP nalezen sňatek rodičů 27. 4. 1908 u sv. Jindřicha: **Jan Emanuel Pivnička** (* 1872 Praha), měšťanský učitel na Hradčanech (Pod baštami 277/4) a **Emma Marie Tomíčková** (* 1886 Warta / Stráž nad Ohří), dcera c. k. přednosty stanice Antonína Tomíčka a Anny roz. Halíkové z Lobče.
  - Odhalena rodinná vzpomínka na laskavou „paní Pivničkovou“ z Hradčan a rodinný hrob na Olšanských hřbitovech (006, 7a, 134).
  - Nalezen křest Jana Emanuela Pivničky u sv. Štěpána (1872) a sňatek prarodičů u sv. Jiljí (1869): krejčovský pomocník **Josef Pivnička** (* 1844 Čechtice) a **Antonie roz. Grubnerová** (* 1843 Dobříš).
  - Rozluštěna rodinná tradice o popraveném příbuzném Linhartovi: bratři **Bedřich Linhart** (* 1886, vrchní kriminální inspektor pražské policie, odbojář sítí ÚVOD a Sparta, popraven 20. 10. 1944 na Pankráci) a **Otto Linhart** (* 1895, hlavní radista vysílačky Sparta I) byli vlastní bratranci prababičky Pavlíny Menšíkové roz. Jirkovské (přes tetu Pavlínu Bertu Linhartovou roz. Jirkovskou, provdanou 1883 u Týna za mlynáře Jana Linharta).

- 22. 10. 2026: Průzkum rodiny manželky Julie Menšík Čákiové (dosud nejméně prozkoumaná větev):
  - **Větev MUDr. Miroslava Krejzka (1914–1978, č. 14):**
    - V matrice doktorů Karlovy univerzity (inv. č. 10, pag. 4844, sn. 448) nalezena doktorská promoce MUDr. Miroslava Krejzka dne 23. 6. 1939. Narozen 3. 9. 1914 v Bystřici nad Pernštejnem, maturoval 1933 na reálném gymnáziu v Tišnově.
    - Zjištěni a doloženi rodiče (č. 28 a 29): **Otakar Krejzek**, soukromník v Bystřici nad Pernštejnem, a **Františka Krejzková**.
    - Zrekonstruován profesní a životní příběh: chirurgie prof. Jana Bedrny v Hradci Králové, nemocnice v Nymburce (seznámení s budoucí chotí Věrou Černou z Poděbrad), nákaza TBC v dubnu 1945 od vězňů z transportů smrti z koncentračních táborů, od března 1946 primář a hrudní chirurg v léčebně Albertinum v Žamberku.
  - **Větev MUDr. Věry Krejzkové roz. Černé (1917–2005, č. 15):**
    - V matrice Poděbrady 70 (SOA Praha, sn. 140, fol. 136) nalezen a přepsán sňatek rodičů (14. 6. 1911): **Josef Černý** (25 let, * 16. 2. 1886 Poděbrady č. 15/II, mistr kovářský) a **Marie Měšťánková** (25 let, * 16. 12. 1885 Končice č. 14), dcera Josefa Měšťánka, obchodníka v Poděbradech č. 13/II a Kateřiny roz. Oucké z Končic.
    - V matrice Žiželice 17 (SOA Praha, sn. 237, fol. 246) nalezen a přepsán křest **Marie Měšťánkové** (* 13. 12. 1885 Končice čp. 14). Rodiče: rolník **Josef Měšťánek** (* 1859, syn tkalce Václava Měšťánka a Barbory roz. Kosové z Bojiště) a **Kateřina** (* 1857, dcera Kateřiny Ouzké z Končic).
    - Zápis nese unikátní přípis potvrzující úmrtí **25. 10. 1972 v léčebně TBC v Žamberku (Albertinum)**, kde působila její dcera i zeť!
    - V matrice Poděbrady 64 (SOA Praha, sn. 133, fol. 149) nalezen sňatek prarodičů (20. 7. 1885): mistr kovářský **Jan Černý** (25 let, * 13. 12. 1860 Dobšice č. 27 / Malé Zboží čp. 15, syn kováře Františka Černého a Kateřiny roz. Michlové) a **Anna Hromadová** (21 let, * 29. 6. 1864 Chvalovice č. 4, dcera rolníka Václava Hromady a Anny roz. Kovaříkové).
    - Odhalena nepřetržitá kovářská tradice rodu Černých (Josef Černý * 1886, Jan Černý * 1860, František Černý i Josef Michl z Vlkova).
  - **Prohloubení větví Měšťánek, Ouzký, Hromada a Kovářík (generace 6, 7 a 8):**
    - V matrice Žiželice 19 (SOA Praha, sn. 131, fol. 144) nalezen a přepsán sňatek (3. 4. 1883 Končice čp. 71): **Josef Měšťánek** (* cca 1859, mistr tesařský z Končic čp. 14, syn tesaře a tkalce Václava Měšťánka a Barbory roz. Kosa z Bojiště čp. 10) a **Kateřina Ouzká** (* cca 1857, nemanželská dcera Kateřiny Ouzké, dcery domkaře Jiřího Ouzkého z Končic čp. 14 a Barbory roz. Daníčkové z Končic čp. 12).
    - V matrice Kovanice 10 (SOA Praha, sn. 161, pag. 159) nalezen a přepsán křest **Anny Hromadové** (* 29. 6. 1864 Chvalovice čp. 21). Rodiče: rolník **Václav Hromada** (syn † Václava Hromady st., rolníka z Vyšehořovic čp. 22 na Českobrodsku a Alžběty roz. Jirkovské z čp. 25) a **Anna** (dcera Josefa Kováříka, výminkáře v Chvalovicích čp. 21 a Anny roz. Homolové z Chrástu na Českobrodsku).
    - Do rodokmenu nově doloženo a doplněno 16 předků Julie v 6., 7. a 8. generaci:
      - 6. generace: František Černý (č. 120), Kateřina Michlová (č. 121), Václav Hromada (č. 122), Anna Kováříková (č. 123), Václav Měšťánek (č. 124), Barbora Kosová (č. 125), Kateřina Ouzká st. (č. 127).
      - 7. generace: kovář Josef Michl (č. 242), Václav Hromada st. (č. 244), Alžběta Jirkovská (č. 245), Josef Kovářík (č. 246), Anna Homolová (č. 247), Václav Kos (č. 250), Jiří Ouzký (č. 254), Barbora Daníčková (č. 255).
      - 8. generace: Jiří Daníček (č. 510).
  - V rodokmenu celkem evidováno **165 osob** (z toho **27 doložených primárních zápisů** ze snímků matrik ve 26 svazcích, 44 řádků deníku).

- 24. 10. 2026: Zavedení lokálního modelu Ollama (qwen2.5:7b) a sepsání kroniky rodu:
  - Zprovozněno lokální generování textů přes Ollama (qwen2.5:7b při rychlosti cca 24–27 tokenů/s).
  - Vytvořen a na web zapracován soubor data/pribeh.md (5 rozsáhlých kapitol mapujících všechny hlavní rodové linie):
    1. Pekaři Menšíkovi z Jistebnice a cesta do Prahy
    2. Pražský odboj, vysílačka Sparta a hrdinové Linhartovi
    3. Tři generace mistrů kovářských z Dobšic a Poděbrad
    4. Lékařská sága v podorlickém Albertinu v Žamberku
    5. Železářská huť ve Starém Ransku a mlynáři z Čáslavska
  - Do data/zajimavosti.md přidány 3 nové kapitoly (kovářská svatba 211 dní před narozením syna, legitimace Pavlíny Jirkovské 809 dní po narození, dlouhověkost v Albertinu).
  - Do data/archivni_dotazy.md vypracovány detailní badatelské plány pro slovenskou větev (farnost Dúbrava) a moravský původ Otakara Krejzka (sčítání lidu 1921).

- 26. 10. 2026: Nálezy a ověření v matrikách SOA Praha (Kovanice a Nebovidy):
  - **Sňatek Václava Hromady a Anny Kováříkové (12. 4. 1853):** Matrika Kovanice 08 (sn. 102, pag. 100, 2. zápis). Gruntovník Václav Hromada (20 1/2 let, * 31. 8. 1832) z Chvalovic čp. 21, syn † Václava Hromady z Vyšehořovic čp. 22 a Alžběty roz. Jirkovské z čp. 25; nevěsta Anna Kováříková (21 1/2 let, * 1831), dcera Josefa Kováříka, výminkáře v Chvalovicích čp. 21 a Anny roz. Homolové z Chrástu. Povolení c. k. okresního soudu v Českém Brodě z 30. 3. 1853 č. 1967.
  - **Křest Josefa Měšťánka (16. 1. 1859):** Matrika Nebovidy 11 (sn. 32, pag. 59, 1. zápis). Narozen v Bojišti čp. 10 jako syn tovaryše tesařského Václava Měšťánka a Barbory roz. Kosové. Odhaleni noví předci v 7. generaci: † Antonín Měšťánek, nádeník ze Dvorů čp. 2, Barbora roz. Šafáříková z Peček, a Marie Kosová roz. Kollářová z Peček čp. 55.
  - **Sňatek Václava Měšťánka a Barbory Kosové (4. 10. 1858):** Matrika Nebovidy 18 (sn. 10, pag. 15, 2. zápis). Ženich Václav Měšťánek (28 let, * cca 1830), záložník c. k. 6. pluku polního dělostřelectva, nevěsta Barbora Kosová (23 let, * cca 1835) z Bojiště čp. 10. Vojenské povolení z Pešti č. 3724 po ohláškách v Uhrách v Karos-Keresztúr. Syn Josef se narodil pouhých 104 dní po svatbě.
  - Do rodokmenu nově doloženi 3 noví předci v 7. generaci: **Antonín Měšťánek** (č. 248), **Barbora Šafáříková** (č. 249), **Marie Kollářová** (č. 251).
  - V rodokmenu celkem evidováno **168 osob** (z toho **30 doložených primárních zápisů** ze snímků matrik ve 29 svazcích, 47 řádků deníku).
  - Do `data/zajimavosti.md` přidány 2 nové příběhy vytvořené a zrevidované za pomoci lokálního modelu Ollama (dělostřelecký záložník a svatba 104 dní před porodem, dvacetiletý hospodář Hromada).

- 26. 10. 2026: Nálezy a ověření kovářské dynastie Černých (Žehuň / ARON Lužec nad Cidlinou):
  - **Křest mistra kovářského Jana Nepomuka Černého (12. 3. 1860):** Matrika Žehuň 04 (SOA Praha, sn. 257, pag. 288, 2. zápis r. 1860 pro Dobšice). Narozen i pokřtěn 12. 3. 1860 v Dobšicích čp. 27 jako syn kováře Františka Černého a Kateřiny roz. Michlové. Vyřešena záhada data narození: v poděbradské oddací matrice z roku 1885 bylo chybně uvedeno 13. 12. 1860, ale v žehuňské křestní matrice je autentický přípis *„List křestní k ženění 18 3/7 85“* dokazující vydání křestního listu 3. 7. 1885 pro svatbu v Poděbradech (písař zaměnil 3. a 12. měsíc).
  - **Sňatek kováře Františka Černého a Kateřiny Michlové (21. 1. 1856):** Matrika Lužec nad Cidlinou sign. 95-10 (SOA Zámrsk / ARON, APU `334cfeb8-253f-4a93-9b98-77035ed3a3c6`, sn. 83, pag. 161–162, 1. zápis r. 1856 pro Vlkov). Oddáni 21. 1. 1856 ve Vlkově čp. 13; šestadvacetiletý kovář František Černý (* cca 1829 Dobšice čp. 27) a sedmnáctiletá Kateřina Michlová (* cca 1838 Vlkov čp. 13), dcera † mistra kovářského Josefa Michla z Vlkova čp. 13 a Anny roz. Fialové z Lužan čp. 19. Svatba doložena vrchnoporučenským povolením č. 25 ze 4. 1. 1856.
  - **Odhalena pětigenerační kovářská dynastie po meči i po přeslici:** Kovářské řemeslo provozovali Václav Černý (Dobšice čp. 27), František Černý (Dobšice čp. 27 / Malé Zboží čp. 15), Jan Černý (Malé Zboží / Poděbrady) a Josef Černý (Poděbrady na Zámostí čp. 15/II, kování lázeňských fiakrů a kočárů), podpořené kovářskými předky z mateřských linií: Jan Šiška (kovář v Žiželicích čp. 119) a Josef Michl (kovář ve Vlkově čp. 13).
  - Do rodokmenu nově doloženi 3 noví předci v 7. generaci: **Václav Černý** (č. 240), **Anna Šišková** (č. 241), **Anna Fialová** (č. 243).
  - **Křest a oprava data narození Kateřiny Ouzké ml. (11. 4. 1862):** Matrika Žiželice 07 (SOA Praha, sn. 131, pag. 161, 3. zápis r. 1862 pro Končice). Narozena 11. 4. 1862 v Končicích čp. 14 (pokřtěna 13. 4. 1862) jako nemanželská dcera svobodné matky Kateřiny Ouzké (dcery † Jiřího Ouzkého, baráčníka z Končic čp. 14 a Barbory roz. Daníčkové z čp. 12). V oddacím zápise z 3. 4. 1883 byl její věk chybně zapsán jako 26 let (* cca 1857), ve skutečnosti se však vdávala ve věku nedožitých 21 let (proto potřebovala vrchnoporučenské svolení soudu v Chlumci n. C.). Křestní matrika obsahuje nezvratný okrajový přípis: *„List křestní k oddavkám vydán dne 29. března 1883 čj. 2868“* přesně 5 dní před svatbou!
  - V rodokmenu celkem evidováno **171 osob** (z toho **33 doložených primárních zápisů** ze snímků matrik ve 32 svazcích, 50 řádků deníku).
  - Do `data/zajimavosti.md` přidány 2 nové kapitoly (Kovářská dynastie pěti generací, Záhada březnového data narození kováře Jana Černého) vytvořené a zrevidované s využitím modelu Ollama qwen2.5:7b.

- 27. 10. 2026: Prověření a rekonstrukce rodiny Krejzků z Bystřice nad Pernštejnem (předci Julie Menšík Čákiové):
  - **MUDr. Miroslav Krejzek (* 3. 9. 1914 Bystřice n. P. čp. 147 – † 27. 5. 1978 Žamberk, č. 14):**
    - Potvrzeno narození v domě čp. 147 v Bystřici nad Pernštejnem. Maturita 7. 6. 1933 na reálném gymnáziu v Tišnově, promoce 23. 6. 1939 na Karlově univerzitě v Praze (MUDr., matrika doktorů UK pag. 4844).
    - Legendární primář plicního oddělení a hrudní chirurg v léčebně Albertinum v Žamberku (od března 1946 do své smrti 1978).
  - **Otakar Krejzek st. (* asi 1880–1885, č. 28) a Františka Krejzková (* asi 1885–1890, č. 29):**
    - Otakar Krejzek st. přesně identifikován jako **mistr kolářský v Bystřici nad Pernštejnem č. p. 147**, doložený v *Adresářích Republiky Československé pro průmysl, živnosti, obchod a zemědělství* (1931–1939) v rubrice „Koláři – Krejzek, Otakar“.
    - S manželkou Františkou vychovali v domě čp. 147 šest synů:
      1. **Otakar Krejzek ml.** (* cca 1908–1910), student učitelského ústavu v Brně (1928–1929).
      2. **Bedřich Krejzek** (* cca 1909–1911), student učitelského ústavu v Brně (1928–1930).
      3. **MUDr. Emil Krejzek** (* cca 1911–1913), absolvent gymnázia v Tišnově (1925–1929), praktický lékař (MUDr.) v Bystřici nad Pernštejnem (doložen ve Zdravotnické ročence 1939–1940 a Adresáři lékařů 1942).
      4. **MUDr. Miroslav Krejzek** (* 3. 9. 1914 Bystřice čp. 147, † 27. 5. 1978 Žamberk).
      5. **Václav Krejzek** (* cca 1919–1921), student gymnázia v Tišnově (1933–1938).
      6. **Šestý bratr Krejzek**.
  - **Vyvrácení falešné hypotézy o Augustinu Korejzlovi:**
    - Původní pracovní hypotéza předpokládala možnou vazbu na bystřického nadučitele a c. k. okresního školního inspektora Augustina Korejzla.
    - Systematická archivní prověrka matrik narozených i zemřelých (MZA Brno, Bystřice n. P. sign. 15420 / Detail 4821 a sign. 15471 / Detail 5287) nezvratně prokázala, že všechny děti Augustina Korejzla zemřely v raném dětství: Adolf Josef (* 1866, † 1867), Augustin (* 1867, † 1867), Marie Františka (* 1869, † 1869), Anna Emilia (* 1869, † 1872), Václav (* 1872, † 1872), Karel Josef (* 1871, † 1873). Jediný dospělosti se doživší syn Emil Vojtěch (* 15. 1. 1874) byl vysvěcen na římskokatolického kněze (P. Emil Korejzl, farář v Pasohlávkách a Mušově, bezdětný). Tím je otcovství Augustina Korejzla definitivně vyloučeno.
  - **Původ rodu Krejzků:**
    - V indexech narozených Bystřice nad Pernštejnem (1834–1883) ani Nového Města na Moravě (1857–1899) není narození Otakara Krejzka zapsáno.
    - V sousední farnosti **Strážek** (čp. 21 a 23) byl doložen historický kmen rodu Krejzků (koláři, stolaři a rolníci: Tomáš a František Krejzek), což představuje hlavní geografické a profesní ohnisko rodu v kraji.
    - Sňatek Otakara Krejzka st. a Františky se konal mimo Bystřici (v oddacím indexu Bystřice 1895–1942 nefiguruje), nejpravděpodobněji v rodné farnosti nevěsty.
    - Matriky narozených Bystřice nad Pernštejnem po roce 1904 (včetně narození Miroslava a jeho bratrů) podléhají 100leté lhytě a jsou dosud uloženy na Městském úřadě Bystřice nad Pernštejnem.
  - V rodokmenu celkem evidováno **171 osob** (z toho **34 doložených primárních zápisů** ze snímků matrik a archiválií ve 46 svazcích, 58 řádků deníku).

- 28. 10. 2026: Objev sňatků bratří MUDr. Miroslava Krejzka v Bystřici nad Pernštejnem, rozluštění dívčího příjmení prababičky Františky Krejzkové roz. Sýsové a jejího otce Leopolda Sýse:
  - **Sňatek bratra MUDr. Emila Krejzka (12. 6. 1943):** Matrika Bystřice nad Pernštejnem sign. 15462 (MZA Brno, Detail 13024, sn. 5, pag. 4, č. 3). Praktický lékař MUDr. Emil Krejzek (* 11. 10. 1910 Bystřice n/P., bytem čp. 433) oddán s Miroslavou (Miladou) Šípkovou-Křížovou (* 20. 1. 1914 Olomouc – Nová Ulice). Zápis výslovně uvádí rodiče ženicha: **Otakar Krejzek, kolář na Nových Dvorech u Bystřice n/P.**, a **Františka, rozená Sýs Leopold, hajný z Borovníka**. Svědkem byl nejstarší (šestý) bratr **Ladislav Krejzek (* 1905), odborný učitel v Bystřici n/P. čp. 451**.
  - **Sňatek nejmladšího bratra MUC. Václava Krejzka (7. 4. 1949):** Táž matrika Bystřice nad Pernštejnem sign. 15462 (Detail 13024, sn. 30, pag. 54). Absolvent medicíny MUC. Václav Krejzek (* 25. 3. 1919 Bystřice n/P., bytem čp. 433), syn koláře Otakara Krejzka a Františky roz. Leopolda Sýse, oddán na Starém Brně s poštovní úřednicí Naděždou Smetanovou (* 3. 10. 1926 Svitavy). Za svědky šli oba bratři-lékaři: **MUDr. Emil Krejzek** (Bystřice n/P. čp. 404) a přímý předek **MUDr. Miroslav Krejzek** (lékař, Žamberk, Habrmanova čp. 627).
  - Do rodokmenu nově doložen předek v 5. generaci: **Leopold Sýs** (č. 58, hajný v Borovníku, otec Františky Krejzkové roz. Sýsové, prapradědeček Julie) a zkompletována celá šestice bratří Krejzkových (Ladislav * 1905, Otakar ml., Bedřich, MUDr. Emil * 1910, MUDr. Miroslav * 1914, MUDr. Václav * 1919).
  - Prověřeny matriky farností Březí (pro obec Borovník) a Heřmanov: hajný Leopold Sýs sloužil v Borovníku na panské hájovně dočasně a sňatek Otakara Krejzka s Františkou Sýsovou (před r. 1905) se konal mimo farnosti Bystřice, Březí a Heřmanov.
  - V rodokmenu celkem evidováno **172 osob** (z toho **36 doložených primárních zápisů** ze snímků matrik a archiválií ve 47 svazcích, 63 řádků deníku).

- 28. 10. 2026 (večer): Průlomový genealogický objev evangelické větve rodu Krejzků a svobodnických rodů Hamříků a Falských na Novoměstsku a Bystřicku:
  - **Narození a křest pradědečka Otakara Jana Krejzka (* 6. 5. 1877 Blažkov čp. 20, č. 28):**
    - V matrice Českobratrské církve evangelické (helvetského vyznání) Nové Město na Moravě (MZA Brno, sign. 16712, detail 11619, sn. 16, pag. 27, zápis č. 20) nalezen a kompletně přepsán křest Otakara Jana Krejzka. Narozen 6. května 1877 v Blažkově čp. 20, pokřtěn 10. května 1877 farářem Ferdinandem Císařem. Tím byl beze zbytku vyřešen původ bystřického mistra kolářského Otakara Krejzka a vysvětleno, proč nefiguroval v katolických matrikách Bystřice!
  - **Sňatek rodičů Václava Krejska a Marie Hamříkové (24. 11. 1867, č. 56 a 57):**
    - V matrice ČCE Nové Město na Moravě (sign. 16716, detail 7379, sn. 89, pag. 86) nalezen sňatek uzavřený 24. 11. 1867: ženich devatenáctiletý Václav Krejsek (* cca 1848 Blažkov čp. 26), rolník v Blažkově, syn Jana Krejska a Anny roz. Procházkové; nevěsta devatenáctiletá Marie Hamříková (* 1849 Blažkov čp. 14), dcera svobodníka Františka Hamříka a Anny roz. Falské.
  - **Sňatek prarodičů Františka Hamříka a Anny Falské (10. 2. 1847, č. 114 a 115):**
    - V matrice farnosti Zvole (MZA Brno, sign. 16557, detail 7348, sn. 122, pag. 241) nalezen a kompletně přepsán sňatek: dvacetiletý evangelický svobodník (Freysaß) Franz Hamrik z Blažkova čp. 14 (syn † svobodníka Franze Hamrika a Augustiny Josefy roz. Václav Valoušek, mlynářského mistra ve Zvoli čp. 65) a sedmnáctiletá katolická dcera Anna Falská (dcera Franze Falského, svobodníka v Blažkově čp. 28 a hostinského ve Zvoli čp. 10, a † Kateřiny roz. Franz Mišníček, svobodníka v Blažkově čp. 28). Vlastnoruční podpis otce Franze Falského a vrchnostenské povolení z Rožínky.
  - **Narození a křest babičky Marie (Marianny) Hamříkové (* 16. 4. 1849, č. 57):**
    - V knize narozených farnosti Zvole pro obec Blažkov (sign. 16563, detail 13256, sn. 10, pag. 16, č. 4) ověřeno přesné datum narození Marianny Hamříkové dne 16. 4. 1849 v Blažkově čp. 14.
  - **Sňatek prarodičů Jana Krejska a Anny Procházkové (8. 2. 1825, č. 112 a 113):**
    - V matrice oddaných farnosti Rožná pro obec Josefsdorf (sign. 16179, detail 7015, sn. 80, pag. 248, zápis č. 1 r. 1825) nalezen sňatek: pětadvacetiletý evangelický sedlák Jan Krejsek z Blažkova čp. 26 (syn sedláka Václava Krejska z Blažkova a Anny roz. Stehlíkové ze Zvole) a čtyřiadvacetiletá Anna Procházková z familiantského Josefsdorfu (Storfu) čp. 5 (dcera sedláka Václava Procházky a Terezie roz. Zubánkové z Domanínku). Oddávajícím byl evangelický pastor Gedeon Šlachta ze sboru ve Veselí u Dalečína.
  - Do rodokmenu nově doloženo celkem **14 nových předků** v 6., 7. a 8. generaci (Václav Krejsek & Marie Hamříková, Jan Krejsek & Anna Procházková, František Hamřík & Anna Falská, Václav Krejsek st. & Anna Stehlíková, Václav Procházka & Terezie Zubánková, František Hamřík st. & Augustina Josefa Valoušková, František Falský & Kateřina Mišníčková).
  - V rodokmenu celkem evidováno **186 osob** (z toho **40 doložených primárních zápisů** ze snímků matrik a archiválií v 55 svazcích, 63 řádků deníku).

- 29. 10. 2026: Doplnění narození Jana Krejska a úmrtí Václava Krejska st. v Blažkově:
  - **Narození a křest Jana Krejska (* 17. 5. 1796 Blažkov čp. 26, č. 112):** Matrika Zvole sign. 16560 (Detail 7349, sn. 17, pag. 32, č. 4). Pokřtěn 23. 5. 1796 pastorem Aaronem Štettinou. Rodiče: Wenzl Kreytschek Bauer a Anna roz. Stehlin (Stehlíková) ze Zvole.
  - **Úmrtí Václava Krejska st. († 1832 Blažkov čp. 26, č. 224):** Evangelická matrika zemřelých Nové Město na Moravě sign. 16719 (Detail 7380, sn. 118, pag. 233, č. 1). Zemřel 1832 na asijskou choleru.
  - Trvalé výřezy uloženy: `muj-rodokmen/vyrezy/blazkov_krest_jan_krejsek_1796.jpg`, `muj-rodokmen/vyrezy/blazkov_umrti_vaclav_krejsek_1832.jpg`.

- 29. 10. 2026 (odpoledne): Průlom v řeckokatolické větvi Čáki a Bubanec ze sčítacích operátů Sčítání lidu 1930 (Slovenský národný archív / Slovakiana):
  - **Juraj (Jíraj) Čáki / Čaky (* 13. 4. 1919 Dúbrava čp. 42, č. 12):**
    - V sčítacím operátu k 1. 12. 1930 pro obec Dúbrava (okres Snina, škatuľa 0867, hárok 0252, doid-1abfg) nalezen a jednoznačně identifikován dům čp. 42 roľníka Andreje Čakyho.
    - Přímý předek: syn **Jíraj Čaky (* 13. 4. 1919 Dúbrava)**, žák školy (škôlar, číta a píše).
    - Rodiče: otec **Andrej Čaky (* 5. 3. 1891 Dúbrava)**, roľník, a matka **Marya (* 21. 10. 1896 Strihovce)**, oddáni 15. 4. 1918.
    - Prarodiče (noví předci v 5. generaci): babička **Júlia Čakyová (* 15. 9. 1868 Strihovce)**, vdova po dědkovi Čakym, který zemřel **5. 10. 1926 v Dúbravě** (oddáni byli 30. 9. 1888 a měli 12 dětí, z nichž 9 zemřelo v dětství).
    - Sourozenci Juraje: Michal (* 27. 10. 1922), Marya (* 28. 5. 1925), Wasil (* 1. 1. 1927) a **Júlia (* 14. 6. 1930)** – po této své tetě a prababičce Júlii nese křestní jméno manželka Jana Menšíka Mgr. Julie Menšík Čákiová!
    - Bratr Miroslav Čáky se narodil později po sčítání 1930. Všichni byli slovenské národnosti a řeckokatolického vyznání.
  - **Marie Čákiová roz. Bubancová (č. 13):**
    - Ve sčítacích operátech 1930 prozkoumány všechny domy v Dúbravě (58 domů) a Šmigovci (49 domů).
    - V Šmigovci doložen silný kmen rodu Búbanec (domy čp. 4, 10, 15, 20, 28, 29, 34, 37).
    - Hlavní kandidátky podle věkové shody s Jurajem (* 1919):
      1. **Marie Búbancová (* 21. 11. 1919 Šmigovec čp. 10):** dcera Vasila Búbance (* 14. 9. 1878) a Anny (* 14. 12. 1883 Ladomírov, sobáš 8. 8. 1901). Narozená v tomtéž roce 1919 jako Juraj Čáki!
      2. **Maria Búbancová (* 8. 9. 1922 Šmigovec čp. 34):** dcera Andreje Búbance (* 26. 2. 1875) a Anny (* 25. 10. 1882).
      3. **Maria Búbancová (* 14. 4. 1919 Šmigovec čp. 29):** dcera Michala Búbance (* 18. 4. 1893).
    - Uloženy trvalé výřezy: `muj-rodokmen/vyrezy/dubrava_scitanie_1930_caki_juraj.jpg`, `smigovec_scitanie_1930_bubanec_cp_10.jpg`, `smigovec_scitanie_1930_bubanec_cp_34.jpg`.

- 4. 11. 2026: V matrikách SOA Plzeň (Porta fontium) objeven křestní zápis Emmy Marie Tomíčkové (* 1886) a odhaleni 4 noví předci v 6. generaci:
  - **Emma Maria Tomíčková (č. 19):** narozena 17. 4. 1886 (nikoli 7. 4., jak mylně uvedl pražský oddací zápis) v nádražní budově Hauenstein-Warta čp. 59 (dnes Stráž nad Ohří pod hradem Hauenštejn na Buštěhradské dráze, okres Kadaň). Matrika Stráž nad Ohří 05, sn. 169 (fol. 167v).
  - Otec **Antonín Tomíček (č. 38):** c. k. železniční přednosta stanice Hauenstein-Warta čp. 59, syn **Josefa Tomíčka (č. 76)**, c. k. kancelisty v Kouřimi († před 1886) a **Karoliny roz. Harrerové (č. 77)** z Kolína čp. 122.
  - Matka **Anna Halíková (č. 39):** dcera **Josefa Halíka (č. 78)**, úředníka cukrovaru v Lobči čp. 63 (u Kralup nad Vltavou) a **Marie roz. Roháčkové (č. 79)** z Holubic čp. 4.
  - Do rodokmenu nově doloženi 4 noví předci v 6. generaci: Josef Tomíček (č. 76), Karolina Harrerová (č. 77), Josef Halík (č. 78) a Marie Roháčková (č. 79).
  - **Dne 4. 11. 2026 nalezeno narození a křest Anny Marie Zárubové (* 30. 1. 1808 Dřevčice čp. 29)**:
    - SOA Praha, kniha Dřevčice 02 (sign. 5348 • N 1784–1825), sn. 34, Pag. 32, 3. zápis (klíč: `drevcice_krest_anna_zarubova_1808`).
    - Narozená 30. 1. 1808 v Dřevčicích čp. 29, pokřtěná téhož dne kaplanem P. Josefem Kermetsem; otec Jan Záruba sedlák v Dřevčicích čp. 29, matka Barbora dcera Matěje Šindelky (?) z Úhonic.
    - Odhaleni 2 noví předci v 8. generaci: **Jan Záruba (č. 314)** a **Barbora Zárubová (č. 315)**.

  - **Dne 5. 11. 2026 systematická analýza nejkratších větví rodokmenu**:
    - **Větev Sýs / Krejzek (Borovník / Bystřice nad Pernštejnem)**:
      - V matrikách farnosti Březí (MZA Brno, sign. 15399 / `mza_4690`) ověřeno rozdělení farních knih podle obcí (Březí, Březské, Borovník); prozkoumána všechna narození v Borovníku 1878–1887.
      - V matrice oddaných Bystřice n. P. (sign. 15461 / `mza_11311`) a evangelického sboru Veselí (sign. 16757 / `11816`) prověřeny možnosti sňatku mistra kolářského Otakara Krejzka (* 1877 Blažkov, evangelík h. v.) a Františky Sýsové (* cca 1880–1885, katolička, dcera panského hajného Leopolda Sýse).
    - **Větev Henzl / Pospíchal (Hluboká, Chlum / farnost Krucemburk)**:
      - V SOA Zámrsk (ARON) lokalizovány samostatné knihy narozených pro jednotlivé osady: pro Chlum kniha sign. 3713 (`7d0b8d06`, 1848–1891, kde je zapsána Aloisie Pospíchalová * 6. 1. 1875 Chlum čp. 35) a pro Hlubokou kniha sign. 6030 (`c66bfff0`, 1838–1908, kde je zapsán Franz Henzl * 12. 7. 1872 Hluboká čp. 15).
    - **Větev Fridrich Hůlek (Žleby / Auersperg)**:
      - Prověřena kniha Žleby 36 (Ni 1880–1909), kde rod Hůlků sídlil v Lipovci čp. 16 a Hostoulicích čp. 40; lesní inženýr Fridrich Hůlek se narodil mimo Žleby nebo přišel z jiného auersperského panství / po studiích.
  - **Dne 5. 11. 2026 nalezeno a doloženo narození a křest prababičky Aloisie Pospíchalové (* 8. 1. 1875 Chlum čp. 31)**:
    - SOA Zámrsk / ARON, Sbírka matrik Východočeského kraje, kniha Chlum sign. 3713 (poř.č. 5447 • N 1848–1891), sn. 117, pag. 114, poslední zápis (klíč: chlum_krest_aloisie_pospichalova_1875).
    - Narozená 8. 1. 1875 v Chlumu čp. 31, pokřtěná téhož dne farářem P. J. Šimkem; bába Marie Šunová z Chlumu čp. 92.
    - Zapsána jako nemanželská dcera, legitimovaná následným sňatkem rodičů dne 4. 2. 1876 (*Haec proles per subsequens matrimonium die 4. februarii 1876 celebratum [Lit. O. pag. 22] legitimata est*).
    - Otec: Jan Pospíchal (č. 94), katolík, tesař v Chlumu č. 32 (35), manželský syn Tomáše Pospíchala (č. 188), domkaře v Chlumu čp. 35 a jeho manželky Josefy roz. Kasalové (č. 189) z Krucemburku čp. 42.
    - Matka: Františka (č. 95), katolička, manželská dcera Jana Podroužka (č. 190), půlníka v Chlumu čp. 31 a jeho manželky Antonie roz. Řeháčkové (č. 191), dcery Josefa Řeháčka (č. 382) z Chlumu čp. 120.
    - Kmotra: babička Antonie Podroužková, manželka Jana Podroužka, půlníka z Chlumu čp. 31.
    - Přípisy na okraji: vystavení křestního listu k 15. 10. 1940 a sňatek s truhlářem Franzem Henzlem (* 12. 7. 1872 Hluboká čp. 15).
    - Zásadní genealogický přínos: vyvrací dosavadní neověřenou rodinnou tradici o rodičích (František Pospíchal a Anna Bencová) a doloženě odhaluje **7 nových předků v 7. až 9. generaci**:
      - **Jan Pospíchal (č. 94)**: tesař v Chlumu čp. 32 a 35 (* před 1855).
      - **Františka Pospíchalová roz. Podroužková (č. 95)**: z Chlumu čp. 31 (* před 1857).
      - **Tomáš Pospíchal (č. 188)**: domkař v Chlumu čp. 35 (* před 1835).
      - **Josefa Pospíchalová roz. Kasalová (č. 189)**: z Krucemburku čp. 42 (* před 1835).
      - **Jan Podroužek (č. 190)**: půlník v Chlumu čp. 31 (* před 1835).
      - **Antonie Podroužková roz. Řeháčková (č. 191)**: z Chlumu čp. 120 (* před 1835).
      - **Josef Řeháček (č. 382)**: obyvatel/půlník v Chlumu čp. 120 (* před 1815).
    - Dne 5. 11. 2026 nalezeno a doloženo narození a křest pradědečka Franze Henzla (* 12. 7. 1872 Hluboká čp. 15):
    - SOA Zámrsk / ARON, Sbírka matrik Východočeského kraje, kniha Hluboká sign. 6030 (poř.č. 5453 – N 1838–1908), sn. 112, pag. 109, 2. zápis (klíč: hluboka_krest_franz_henzl_1872).
    - Narozen 12. 7. 1872 v Hluboké čp. 15, pokřtěn 13. 7. 1872 farářem Augustinem Jelínkem jako František.
    - Otec: Václav Henzl (č. 92), katolík, čtvrtník v Hluboké čp. 15, syn zemřelého Jana Henzla (č. 184), půlláníka z Hluboké čp. 15 a Anny roz. Novákové (č. 185) z Chlumětína.
    - Matka: Maria (č. 93), katolická, manželská dcera zemřelého Františka Procházky (č. 186), půlláníka z Hluboké čp. 7 a Františky roz. Křesťanové (č. 187) z Hluboké čp. 26.
    - Kmotři: Jan Lepeník, půlník z Hluboké čp. 24 a Anna Lepeníková manželka jeho.
    - Přípisy na okraji: vystavení křestního listu 9. 4. 1893 k plnoletosti, křestního listu 12. 7. 1898 k sňatku do Chlumu (kde si vzal Aloisii Pospíchalovou) a úřední záznam MNV Křižanov o úmrtí 15. 2. 1954 v Havlíčkově Brodě (Dolní čp. 539) potvrzující rodinná data do posledního detailu.
    - Zásadní genealogický přínos: primárně doložen pradědeček **Franz Henzl (č. 46)** a rodiče **Václav Henzl (č. 92)** a **Marie Procházková (č. 93)**; odhaleni **4 noví předci v 8. generaci**:
      - **Jan Henzl (č. 184)**: půlláník na gruntě čp. 15 v Hluboké († před 1872).
      - **Anna Henzlová roz. Nováková (č. 185)**: z Chlumětína.
      - **František Procházka (č. 186)**: půlláník na gruntě čp. 7 v Hluboké († před 1872).
      - **Františka Procházková roz. Křesťanová (č. 187)**: z Hluboké čp. 26.
    - Dne 5. 11. 2026 nalezen a doložen sňatek Jana Pospíchala a Františky Podroužkové (4. 2. 1876):
    - SOA Zámrsk / ARON, Sbírka matrik Východočeského kraje, kniha Chlum sign. 3714 (poř.č. 5462 – O 1862–1894), sn. 25, pag. 22, 1. zápis (klíč: `chlum_oddani_jan_pospichal_1876`).
    - Oddáni 4. 2. 1876 ve farním chrámu v Krucemburku farářem Josefem Šimkem (sňatkem legitimována dcera Aloisie * 8. 1. 1875).
    - Ženich: Jan Pospíchal (č. 94), 27 let (* cca 1848–1849), svobodný tesař z Chlumu čp. 35, záložník c. k. 21. pěšího pluku barona Reischacha, syn Tomáše Pospíchala (č. 188), domkaře z Chlumu čp. 35 a Josefy roz. Kasalové (č. 189) z Krucemburku čp. 42.
    - Nevěsta: Františka Podroužková (č. 95), 20 let (* cca 1855–1856), svobodná dcera Jana Podroužka (č. 190), půlníka z Chlumu čp. 31 a Antonie roz. Řeháčkové (č. 191) z Chlumu čp. 140/120.
    - Zvláštní hodnota zápisu: otec nevěsty Jan Podroužek (č. 190) připojil do matriky vlastnoruční souhlas sňatku se svým dochovaným podpisem „Jan Podroužek Otec“; zápis odhaluje vojenskou službu Jana Pospíchala u 21. řadového pěšího pluku (K.u.k. Infanterie-Regiment Graf von Reischach Nr. 21) a zpřesňuje roky narození obou předků na cca 1848–1849 a 1855–1856.
    - V rodokmenu celkem evidováno **234 osob** (z toho **67 doložených primárních zápisů** v **84 svazcích**, **92 řádků deníku hledání**).

- 4. 11. 2026 (pokračování výzkumu – větev Tomíček / Halík v matrikách SOA Praha – eBadatelna):
  - **Sňatek Antonína Tomíčka a Anny Halíkové (29. 1. 1880 Minice, kniha 25, sn. 114, fol. 112):**
    - Ženich: Antonín Tomíček (26 let, nar. 30. 4. 1853 Kolín), úředník Buštěhradské dráhy v Chomutově čp. 608, příslušný do Kouřimi, syn již zemřelého Josefa Tomíčka, c. k. kancelisty v Kouřimi a Karolíny roz. Harrerové z Kolína čp. 122.
    - Nevěsta: Anna Halíková (22 let, nar. 7. 3. 1857 Lobeč čp. 63), dcera Josefa Halíka, úředníka cukrovaru v Lobči čp. 63 a Marie roz. Procházkové z Holubic čp. 4.
    - Zápis přinesl přesná data narození obou snoubenců a potvrdil jejich původ.
  - **Narození a křest Anny Marie Halíkové (7. 3. 1857 Lobeč čp. 63, matrika Minice 13, sn. 149, pag. 148):**
    - Otec: Josef Halík, gruntovník v Holubicích čp. 63 (nar. v Holubicích čp. 3), syn Josefa Halíka st. a Anny roz. Zárubové z Třebusic.
    - Matka: Marie, dcera Václava Procházky (gruntovníka v Holubicích čp. 4) a Barbory roz. Sárové z Holubic.
    - Zápis odhalil a doložil **4 nové předky v 7. generaci**:
      - **Josef Halík st. (č. 156)**: gruntovník v Holubicích čp. 3.
      - **Anna Halíková roz. Zárubová (č. 157)**: z Třebusic († před 1857).
      - **Václav Procházka (č. 158)**: gruntovník v Holubicích čp. 4.
      - **Barbora Procházková roz. Sárová (č. 159)**: z Holubic.
    - Zároveň definitivně objasnil rodné příjmení Marie č. 79 jako **Procházková** (v německém zápise z r. 1886 zkomolené na Roháčková).
  - **Narození a křest Antonína Jaroslava Tomíčka (30. 4. 1853 Kolín čp. 29, matrika Kolín 18, sn. 115, fol. 89):**
    - Otec: Josef Tomíček, diurnista (úřední písař) podkrajského úřadu v Kolíně (později c. k. kancelista v Kouřimi), rodem z Podmokel čp. 117, manželský syn již zemřelého pekaře Michala Tomíčka z Podmokel a Anny roz. Skalské.
    - Matka: Karolína, manželská dcera městského radního Josefa Harrera z Kolína čp. 122 a Johany roz. Schreberové.
    - Zápis odhalil a doložil dalších **4 nové předky v 7. generaci**:
      - **Michal Tomíček (č. 152)**: pekařský mistr v Podmoklech čp. 117 († před 1853).
      - **Anna Tomíčková roz. Skalská (č. 153)**: z Podmokel.
      - **Josef Harrer (č. 154)**: kolínský městský radní z Kolína čp. 122.
      - **Johana Harrerová roz. Schreberová (č. 155)**: z Kolína.
  - **Dne 4. 11. 2026 nalezen sňatek pradědečka Josefa Tomíčka a Karolíny Harrerové (19. 8. 1850 Kolín)**:
    - SOA Praha, kniha Kolín 35, sn. 219, pag. 215, 2. zápis (klíč: kolin_oddani_josef_tomicek_1850).
    - Ženich: Josef Tomíček (28 let, * cca 1822), diurnista při podkrajském úřadě v Kolíně, rodem z **Poniklé čp. 117** (v Podkrkonoší, okr. Semily), manželský syn již zemřelého Michala Tomíčka, pekaře z Poniklé a Anny roz. Skalské. Tímto zápisem byl definitivně rozluštěn a potvrzen skutečný rodový původ rodiny Tomíčků v Poniklé.
    - Nevěsta: Karolína (21 let, * 1823), dcera po zemřelém Josefu Harrerovi, radním pánu z Kolína čp. 122 a Johany roz. Schreberové.
    - Svědkové: Josef Doubek, c. k. podkrajský komisař a Antonín Neubäuer, c. k. podkrajský lékař.
  - **Dne 4. 11. 2026 nalezeno narození a křest prababičky Karolíny Harrerové (16. 5. 1823 Kolín čp. 122)**:
    - SOA Praha, kniha Kolín 11, sn. 61, pag. 58, 3. zápis (klíč: kolin_krest_karolina_harrerova_1823).
    - Pokřtěna jako Carolina Josepha Johanna děkanem Wenzelem Tuoringerem.
    - Otec: pan Josef Harrer (č. 154), městský radní v Kolíně (Rath zdejší).
    - Matka: paní Johanna (č. 155), manželská dcera po panu Josefu Schreberovi (č. 310), knížecím/vrchnostenském úředníkovi (hejtmanovi), a paní Kláry (č. 311) z alpského města **Feldkirch ve Vorarlbergu** (Rakousko)!
    - Zápis odhalil a doložil **2 nové předky v 8. generaci**:
      - **Josef Schreber (č. 310)**: vrchnostenský hejtman a správce († před 1823).
      - **Klára Schreberová (č. 311)**: z Feldkirchu ve Vorarlbergu (Rakousko).
  - **Dne 4. 11. 2026 nalezen sňatek pradědečka Josefa Halíka a Marie Procházkové (12. 6. 1855 Holubice čp. 4 / Minice)**:
    - SOA Praha, kniha Minice 16 (sign. 8590 • 1854–1865), sn. 7, pag. 5, 3. zápis (klíč: `minice_oddani_josef_halik_1855`).
    - Ženich: Josef Halík (29 let, vdovec, * cca 1826), sedlák z Holubic čp. 3, syn Josefa Halíka sedláka z Holubic čp. 3 a matky Anny rodilé Zárubové z Třebusic.
    - Nevěsta: Maria Procházková (22 let, svobodná panna, * cca 1833), dcera Václava Procházky sedláka z Holubic čp. 4 a matky Barbory rodilé Šárové z Holubic.
    - Svolení ke sňatku: písemný souhlas otce neplnoleté nevěsty s vlastnoručním podpisem "Wácslaw Procházka".
    - Svědkové: František Šára a Jan Žalud, sousedé z Holubic.
    - Zápis fixuje přesná data a věk: Josef Halík (* cca 1826) se ženil jako 29letý vdovec; Marie Procházková (* cca 1833) se vdávala jako 22letá panna.
  - **Dne 4. 11. 2026 nalezen sňatek prapradědečka Františka Horycha a Barbory Dědové (18. 1. 1791 Jistebnice čp. 136)**:
    - SOA Třeboň, kniha Jistebnice 18 (4515 • 1784–1799), sn. 9, pag. 15, 1. zápis (klíč: `jistebnice_oddani_frantisek_horych_1791`).
    - Ženich: František Horych (22 let, * 1. 8. 1768 Jistebnice), měšťan v Jistebnici, manželský syn Jana Horycha, měšťana a mistra zednického v Jistebnici.
    - Nevěsta: Barbora Dědová (24 let, * 2. 12. 1766 Jistebnice čp. 136), pozůstalá manželská dcera po zemřelém měšťanu Janu Dědovi z Jistebnice.
    - Svědkové: Ferdinand Strnad, městský radní (senátor) a Matyáš Klejzar.
    - Oddal kurát P. Jan Brzva po trojích ohláškách.
    - Zápis odhalil a doložil **2 nové předky v 8. generaci**:
      - **Jan Horych (č. 260)**: jistebnický měšťan a mistr zednický.
      - **Jan Děd (č. 262)**: jistebnický měšťan z čp. 136 († před 1791).
    - Zápis zároveň přinesl přesná data narození Františka Horycha (* 1. 8. 1768) a Barbory Dědové (* 2. 12. 1766) zapsaná formou přípisu přímo u věku snoubenců.
  - **Dne 4. 11. 2026 nalezeno narození a křest prababičky Marie Procházkové (23. 9. 1833 Holubice čp. 4)**:
    - SOA Praha, kniha Minice 12 (sign. 8586 • 1825–1846), sn. 73, Fol. 72, 2. zápis (klíč: `minice_krest_marie_prochazkova_1833`).
    - Narozená 23. 9. 1833 v 5 hodin ráno v Holubicích čp. 4, pokřtěná téhož dne kaplanem P. Janem Němcem; bába Magdalena Müllerová z Holubic.
    - Dítě: Marya Procházka. V záhlaví je přípis: *„Dne 15. října 1853 vydán křestní list k oddavkám“* (pro sňatek s Josefem Halíkem 1855!).
    - Otec: Václav Procházka sedlák, syn **Martina Procházky** mistra zednického z **Lenešic** (u Loun) a matky **Anny roz. Novákové** z **Velkých Stránčic** augsburského evangelického vyznání (*Augsburgicae Confessionis*).
    - Matka: Barbora dcera **Jana Šáry** výminkáře z Holubic čp. 4 a matky **Anny roz. Růžkové** z Minic čp. 23 (katolického vyznání).
    - Kmotři: Alžběta Hillebrandová dcera po zemřelém Antonínu Hillebrandovi, panském šafáři z Červeného Újezdce; Václav Douša učitel minický.
    - Zápis odhalil a doložil **4 nové předky v 8. generaci**:
      - **Martin Procházka (č. 316)**: mistr zednický z Lenešic u Loun.
      - **Anna Procházková roz. Nováková (č. 317)**: z Velkých Stránčic (evangelického augsburského vyznání).
      - **Jan Šára (č. 318)**: výminkář a sedlák v Holubicích čp. 4.
      - **Anna Šárová roz. Růžková (č. 319)**: z Minic čp. 23.
  - **Dne 4. 11. 2026 nalezen 1. sňatek pradědečka Josefa Halíka ml. s Alžbětou Bencovou (13. 1. 1852 Kozinec čp. 5 / Minice)**:
    - SOA Praha, kniha Minice 15 (sign. 8589 • 1826–1853), sn. 131, Fol. 133, 2. zápis (klíč: `minice_oddani_josef_halik_1852`).
    - Ženich: Josef Halík (20 let, svobodný, * cca 1831), sedlák z Holubic čp. 3, syn Josefa Halíka gruntovníka z Holubic čp. 3 a matky Anny rodilé Zárubové z Dřevčic [Třebusic].
    - Nevěsta: Alžběta Bencová (19 let, svobodná, * cca 1832) z Kozince čp. 5, dcera Tomáše Bence, gruntovníka z Kozince čp. 5 a matky Anny rodilé Poláčkové z Radlic.
    - Vlastnoruční podpisy otců: *„Jozef Halik otec ženicha“* (vlastnoruční autograf předka č. 156!) a *„Tomáš Benc otec nevěsty“*.
    - Svědkové: Jan Wálek, gruntovník z Holubic; Josef Pavlíček, gruntovník z Kozince. Oddal farář Josef Schoválek.
    - Zásadní genealogický přínos: vysvětluje status Josefa Halíka jako vdovce při 2. sňatku 1855 a opravuje rok narození Josefa Halíka z původně odhadovaných 1826 na cca **1831**.
  - **Dne 4. 11. 2026 nalezeno úmrtí 1. manželky Alžběty Halíkové roz. Bencové (5. 4. 1854 Holubice čp. 3)**:
    - SOA Praha, kniha Minice 18 (sign. 8592 • 1825–1870), sn. 182, Fol. 359, 2. zápis (klíč: minice_umrti_alzbeta_halikova_1854).
    - Zemřela 5. 4. 1854 v Holubicích čp. 3 ve věku 20 let a 9 měsíců na souchotiny/příjicní oubytě; pohřbena 8. 4. 1854 farářem Josefem Schovánkem.
    - Zápis fixuje dobu jejího skonu a vysvětluje ovdovění 24letého Josefa Halíka ml. po dvou letech a 3 měsících manželství.

  - **Dne 4. 11. 2026 nalezeno úmrtí praprababičky Anny Halíkové roz. Zárubové (13. 8. 1856 Holubice čp. 3)**:
    - SOA Praha, kniha Minice 18 (sign. 8592 • 1825–1870), sn. 185, Fol. 365, 1. zápis (klíč: minice_umrti_anna_halikova_1856).
    - Manželka sedláka Josefa Halíka st. z Holubic čp. 3 a matka Josefa Halíka ml. Zemřela 13. 8. 1856 v Holubicích čp. 3 ve věku 49 let na souchotiny (tuberkulózu plic); pohřbena 15. 8. 1856 farářem Josefem Schovánkem na minickém hřbitově.
    - Zásadní genealogický přínos: určuje přesné datum úmrtí předkyně v 7. generaci (č. 157) a potvrzuje její narození kolem roku 1807 v Třebusicích.

  - **Dne 4. 11. 2026 nalezeno narození a křest Anny Marie Zárubové (* 30. 1. 1808 Dřevčice čp. 29)**:
    - SOA Praha, kniha Dřevčice 02 (sign. 5348 • N 1784–1825), sn. 34, Pag. 32, 3. zápis (klíč: `drevcice_krest_anna_zarubova_1808`).
    - Narozená 30. 1. 1808 v Dřevčicích čp. 29, pokřtěná téhož dne kaplanem P. Josefem Kermetsem; otec Jan Záruba sedlák v Dřevčicích čp. 29, matka Barbora dcera Matěje Šindelky (?) z Úhonic.
    - Odhaleni 2 noví předci v 8. generaci: **Jan Záruba (č. 314)** a **Barbora Zárubová (č. 315)**.

  - **Dne 5. 11. 2026 systematická analýza nejkratších větví rodokmenu**:
    - **Větev Sýs / Krejzek (Borovník / Bystřice nad Pernštejnem)**:
      - V matrikách farnosti Březí (MZA Brno, sign. 15399 / `mza_4690`) ověřeno rozdělení farních knih podle obcí (Březí, Březské, Borovník); prozkoumána všechna narození v Borovníku 1878–1887.
      - V matrice oddaných Bystřice n. P. (sign. 15461 / `mza_11311`) a evangelického sboru Veselí (sign. 16757 / `11816`) prověřeny možnosti sňatku mistra kolářského Otakara Krejzka (* 1877 Blažkov, evangelík h. v.) a Františky Sýsové (* cca 1880–1885, katolička, dcera panského hajného Leopolda Sýse).
    - **Větev Henzl / Pospíchal (Hluboká, Chlum / farnost Krucemburk)**:
      - V SOA Zámrsk (ARON) lokalizovány samostatné knihy narozených pro jednotlivé osady: pro Chlum kniha sign. 3713 (`7d0b8d06`, 1848–1891, kde je zapsána Aloisie Pospíchalová * 6. 1. 1875 Chlum čp. 35) a pro Hlubokou kniha sign. 6030 (`c66bfff0`, 1838–1908, kde je zapsán Franz Henzl * 12. 7. 1872 Hluboká čp. 15).
    - **Větev Fridrich Hůlek (Žleby / Auersperg)**:
      - Prověřena kniha Žleby 36 (Ni 1880–1909), kde rod Hůlků sídlil v Lipovci čp. 16 a Hostoulicích čp. 40; lesní inženýr Fridrich Hůlek se narodil mimo Žleby nebo přišel z jiného auersperského panství / po studiích.
  - **Dne 5. 11. 2026 nalezeno a doloženo narození a křest prababičky Aloisie Pospíchalové (* 8. 1. 1875 Chlum čp. 31)**:
    - SOA Zámrsk / ARON, Sbírka matrik Východočeského kraje, kniha Chlum sign. 3713 (poř.č. 5447 • N 1848–1891), sn. 117, pag. 114, poslední zápis (klíč: chlum_krest_aloisie_pospichalova_1875).
    - Narozená 8. 1. 1875 v Chlumu čp. 31, pokřtěná téhož dne farářem P. J. Šimkem; bába Marie Šunová z Chlumu čp. 92.
    - Zapsána jako nemanželská dcera, legitimovaná následným sňatkem rodičů dne 4. 2. 1876 (*Haec proles per subsequens matrimonium die 4. februarii 1876 celebratum [Lit. O. pag. 22] legitimata est*).
    - Otec: Jan Pospíchal (č. 94), katolík, tesař v Chlumu č. 32 (35), manželský syn Tomáše Pospíchala (č. 188), domkaře v Chlumu čp. 35 a jeho manželky Josefy roz. Kasalové (č. 189) z Krucemburku čp. 42.
    - Matka: Františka (č. 95), katolička, manželská dcera Jana Podroužka (č. 190), půlníka v Chlumu čp. 31 a jeho manželky Antonie roz. Řeháčkové (č. 191), dcery Josefa Řeháčka (č. 382) z Chlumu čp. 120.
    - Kmotra: babička Antonie Podroužková, manželka Jana Podroužka, půlníka z Chlumu čp. 31.
    - Přípisy na okraji: vystavení křestního listu k 15. 10. 1940 a sňatek s truhlářem Franzem Henzlem (* 12. 7. 1872 Hluboká čp. 15).
    - Zásadní genealogický přínos: vyvrací dosavadní neověřenou rodinnou tradici o rodičích (František Pospíchal a Anna Bencová) a doloženě odhaluje **7 nových předků v 7. až 9. generaci**:
      - **Jan Pospíchal (č. 94)**: tesař v Chlumu čp. 32 a 35 (* před 1855).
      - **Františka Pospíchalová roz. Podroužková (č. 95)**: z Chlumu čp. 31 (* před 1857).
      - **Tomáš Pospíchal (č. 188)**: domkař v Chlumu čp. 35 (* před 1835).
      - **Josefa Pospíchalová roz. Kasalová (č. 189)**: z Krucemburku čp. 42 (* před 1835).
      - **Jan Podroužek (č. 190)**: půlník v Chlumu čp. 31 (* před 1835).
      - **Antonie Podroužková roz. Řeháčková (č. 191)**: z Chlumu čp. 120 (* před 1835).
      - **Josef Řeháček (č. 382)**: obyvatel/půlník v Chlumu čp. 120 (* před 1815).
    - Dne 5. 11. 2026 nalezeno a doloženo narození a křest pradědečka Franze Henzla (* 12. 7. 1872 Hluboká čp. 15):
    - SOA Zámrsk / ARON, Sbírka matrik Východočeského kraje, kniha Hluboká sign. 6030 (poř.č. 5453 – N 1838–1908), sn. 112, pag. 109, 2. zápis (klíč: hluboka_krest_franz_henzl_1872).
    - Narozen 12. 7. 1872 v Hluboké čp. 15, pokřtěn 13. 7. 1872 farářem Augustinem Jelínkem jako František.
    - Otec: Václav Henzl (č. 92), katolík, čtvrtník v Hluboké čp. 15, syn zemřelého Jana Henzla (č. 184), půlláníka z Hluboké čp. 15 a Anny roz. Novákové (č. 185) z Chlumětína.
    - Matka: Maria (č. 93), katolická, manželská dcera zemřelého Františka Procházky (č. 186), půlláníka z Hluboké čp. 7 a Františky roz. Křesťanové (č. 187) z Hluboké čp. 26.
    - Kmotři: Jan Lepeník, půlník z Hluboké čp. 24 a Anna Lepeníková manželka jeho.
    - Přípisy na okraji: vystavení křestního listu 9. 4. 1893 k plnoletosti, křestního listu 12. 7. 1898 k sňatku do Chlumu (kde si vzal Aloisii Pospíchalovou) a úřední záznam MNV Křižanov o úmrtí 15. 2. 1954 v Havlíčkově Brodě (Dolní čp. 539) potvrzující rodinná data do posledního detailu.
    - Zásadní genealogický přínos: primárně doložen pradědeček **Franz Henzl (č. 46)** a rodiče **Václav Henzl (č. 92)** a **Marie Procházková (č. 93)**; odhaleni **4 noví předci v 8. generaci**:
      - **Jan Henzl (č. 184)**: půlláník na gruntě čp. 15 v Hluboké († před 1872).
      - **Anna Henzlová roz. Nováková (č. 185)**: z Chlumětína.
      - **František Procházka (č. 186)**: půlláník na gruntě čp. 7 v Hluboké († před 1872).
      - **Františka Procházková roz. Křesťanová (č. 187)**: z Hluboké čp. 26.
    - Dne 5. 11. 2026 nalezen a doložen sňatek Jana Pospíchala a Františky Podroužkové (4. 2. 1876):
    - SOA Zámrsk / ARON, Sbírka matrik Východočeského kraje, kniha Chlum sign. 3714 (poř.č. 5462 – O 1862–1894), sn. 25, pag. 22, 1. zápis (klíč: `chlum_oddani_jan_pospichal_1876`).
    - Oddáni 4. 2. 1876 ve farním chrámu v Krucemburku farářem Josefem Šimkem (sňatkem legitimována dcera Aloisie * 8. 1. 1875).
    - Ženich: Jan Pospíchal (č. 94), 27 let (* cca 1848–1849), svobodný tesař z Chlumu čp. 35, záložník c. k. 21. pěšího pluku barona Reischacha, syn Tomáše Pospíchala (č. 188), domkaře z Chlumu čp. 35 a Josefy roz. Kasalové (č. 189) z Krucemburku čp. 42.
    - Nevěsta: Františka Podroužková (č. 95), 20 let (* cca 1855–1856), svobodná dcera Jana Podroužka (č. 190), půlníka z Chlumu čp. 31 a Antonie roz. Řeháčkové (č. 191) z Chlumu čp. 140/120.
    - Zvláštní hodnota zápisu: otec nevěsty Jan Podroužek (č. 190) připojil do matriky vlastnoruční souhlas sňatku se svým dochovaným podpisem „Jan Podroužek Otec“; zápis odhaluje vojenskou službu Jana Pospíchala u 21. řadového pěšího pluku (K.u.k. Infanterie-Regiment Graf von Reischach Nr. 21) a zpřesňuje roky narození obou předků na cca 1848–1849 a 1855–1856.
    - V rodokmenu celkem evidováno **234 osob** (z toho **67 doložených primárních zápisů** v **84 svazcích**, **92 řádků deníku hledání**).

- 6. 11. 2026: V matrice narozených farnosti Krucemburk / obec Hluboká (SOA Zámrsk / ARON, sign. 6030, sn. 28, Fol. 26, 1. zápis) nalezen a primárně doložen křest prapradědečka **Václava Henzla** (* 6. 8. 1844 Hluboká čp. 15):
    - Pokřtěn 7. 8. 1844 kaplanem Janem Jouklem jako manželský syn půlláníka Jana Henzla z Hluboké čp. 15 a Anny roz. Novákové z Chlumětína čp. 55.
    - Zápis odhaluje novou generaci předků – **4 nové přímé předky v 9. generaci**:
      - Josef Henzl (č. 368), sedlák na usedlosti čp. 15 v Hluboké (panství Polná).
      - Terezie roz. Danielová (č. 369) z Březin (panství Polná).
      - František Novák (č. 370), mistr kovářský na kovárně v Chlumětíně čp. 55 (panství Rychmburk).
      - Josefa roz. Teplá (č. 371) ze Svratkoucha (panství Rychmburk, v matrice též čteno Deyly).
    - V rodokmenu celkem evidováno **238 osob** (z toho **68 doložených primárních zápisů** v **85 svazcích**, **93 řádků deníku hledání**).

- 6. 11. 2026: V matrice narozených farnosti Krucemburk / obec Chlum (SOA Zámrsk / ARON, sign. 3713, sn. 34, Fol. 31, 4. zápis) s pomocí souhrnného farního indexu sign. 2985 (sn. 53) nalezena a primárně doložena praprababička **Františka Podroužková** (* 20. 4. 1854 Chlum čp. 120/31):
    - Narozena 20. 4. 1854 v domku matky čp. 120, legitimizována sňatkem rodičů 16. ledna 1855 a přepsána na rodový půllán čp. 31.
    - Zápis odhaluje datum sňatku rodičů (16. 1. 1855) a **3 nové přímé předky v 9. generaci**:
      - Jan Podroužek st. (č. 380, † před 1854), půlláník v Chlumu čp. 31.
      - Anna roz. Rejnová (č. 381) z Kohoutova čp. 5.
      - Anna roz. Bártová (č. 383) ze Slouče čp. 2.
    - V rodokmenu celkem evidováno **241 osob** (z toho **69 doložených primárních zápisů** v **85 svazcích**, **94 řádků deníku hledání**).

- 7. 11. 2026: V matrice narozených farnosti Krucemburk / obec Chlum (SOA Zámrsk / ARON, sign. 707, sn. 98, Fol. 191, 5. zápis) s pomocí farního indexu sign. 2985 (sn. 52, litera R, fol. 191) nalezen a primárně doložen prapradědeček **Jan Pospíchal** (* 23. 6. 1847 Chlum čp. 35):
    - Narozen 23. 6. 1847 v Chlumu čp. 35, pokřtěn 24. 6. 1847 kaplanem P. Josefem Ryllem jako Jan, manželský syn domkaře Tomáše Pospíchala a Josefy rozené Kasalové z Krucemburku čp. 43.
    - Zpřesňuje dosud odhadované datum narození (z cca 1848–1849 na přesné 23. 6. 1847).
    - Zápis odhaluje novou generaci předků – **4 nové přímé předky v 9. generaci**:
      - Tomáš Pospíchal st. (č. 376), domkař v Chlumu čp. 35 (panství Polná).
      - Kateřina roz. Kasalová (č. 377) z Krucemburku čp. 122 (panství Polná).
      - Jan Kasal (č. 378), domkař v Krucemburku čp. 43 (panství Polnické).
      - Apolena roz. Kasalová (č. 379) z Krucemburku čp. 42 (panství Polnické).
    - V rodokmenu celkem evidováno **245 osob** (z toho **70 doložených primárních zápisů** v **86 svazcích**, **95 řádků deníku hledání**).

- 7. 11. 2026: V matrice oddaných farnosti Krucemburk / obec Chlum (SOA Zámrsk / ARON, sign. 707, sn. 142, Fol. 279, 2. zápis) nalezen a primárně doložen sňatek pra-pra-prarodičů **Jana Podroužka** (* cca 1828–1829 Chlum čp. 31) a **Antonie Řehákové** (* cca 1828 Chlum čp. 120):
    - Oddáni 16. 1. 1855 ve farním chrámu v Krucemburku kurátem Josefem Němcem po trojím ohlášení (sňatkem legitimizována dcera Františka * 20. 4. 1854).
    - Ženich: Jan Podroužek (č. 190), 26 let (* cca 1828–1829), svobodný půlláník z Chlumu čp. 31, syn zemřelého půlláníka Jana Podroužka st. (č. 380) a Anny roz. Rejnové (č. 381) z Kohoutova čp. 5.
    - Nevěsta: Antonie Řeháková (č. 191), 26 1/2 roku (* cca 1828), svobodná legitimovaná dcera domkaře Josefa Řeháka (č. 382) z Chlumu čp. 120 a Anny roz. Bartošové (č. 383), dcery mlynáře ze Slouče čp. 2.
    - Zvláštní hodnota zápisu: upřesňuje věk obou manželů a odhaluje mlynářské povolání v rodině matky nevěsty Anny Bartošové (Slouč čp. 2).
    - V rodokmenu celkem evidováno **245 osob** (z toho **71 doložených primárních zápisů** v **86 svazcích**, **96 řádků deníku hledání**).

- 7. 11. 2026: V matrice narozených farnosti Krucemburk / obec Hluboká (SOA Zámrsk / ARON, sign. 6030, sn. 192, Fol. 187, 3. zápis r. 1904, poř. č. 29) nalezena a primárně doložena prababička **Žofie Anna Henzlová** (* 8. 5. 1904 Hluboká čp. 38):
    - Narozena 8. 5. 1904 v Hluboké čp. 38, pokřtěna 12. 5. 1904 krucemburským farářem Antonínem Rohlíkem jako Žofie Anna.
    - Otec: František Henzl (č. 46), katolík, truhlář a hostinský, nar. 25. 12. 1872 v Hluboké čp. 15, manželský syn rolníka Václava Henzla z čp. 56 a Marie roz. Františka Procházky z Hluboké čp. 35.
    - Matka: Aloisie roz. Pospíchalová (č. 47), katolička, nar. 5. 7. 1875 v Chlumu čp. 35, manželská dcera domkáře z Chlumu čp. 35 a Františky roz. Jana Podroužka ze Chlumu.
    - Kmotra: Marie Jirková, manželka Filipa Jirky, hostinského v Radostíně čp. 27.
    - Zvláštní hodnota zápisu: obsahuje dva klíčové autentické přípisy:
      1. Přesné datum sňatku rodičů Franze Henzla a Aloisie Pospíchalové: 'cop. 18 16/8 98' (16. 8. 1898 v Chlumu).
      2. Přípis o sňatku samotné Žofie: 'Oddána dne 20. V. 1926 s Juliem Holánkem' (zámečník ze Starého Ranska, pradědeček č. 22).
    - Prababička č. 23 povýšena ze stavu `fam` na `doc`!
    - V rodokmenu celkem evidováno **245 osob** (z toho **72 doložených primárních zápisů** v **86 svazcích**, **97 řádků deníku hledání**).

- 7. 11. 2026: V matrice oddaných farnosti Krucemburk (SOA Zámrsk / ARON, sign. 2975, sn. 62, Pag. 110, 2. zápis r. 1836) nalezen a primárně doložen sňatek pra-pra-prarodičů **Tomáše Pospíchala** (* cca 1811 Chlum čp. 35) a **Josefy Kasalové** (* cca 1817 Krucemburk čp. 43):
    - Oddáni 10. 11. 1836 v chrámu sv. Mikuláše v Krucemburku farářem Františkem Dúbravským (vyhledáno pomocí generálního farního indexu sign. 714 sn. 88 pod zkratkou `I: 110`).
    - Ženich: Tomáš Pospíchal (č. 188), 25 let (* cca 1811), svobodný mistr krejčovský a domkař v Chlumu čp. 35, syn Tomáše Pospíchala (č. 376), domkaře v Chlumu čp. 35 a Kateřiny roz. Pátkové (č. 377) z Krucemburku čp. 122 (panství Polná).
    - Nevěsta: Josefa Kasalová (č. 189), 19 let (* cca 1817), svobodná dcera Jana Kasala (č. 378), domkaře v Krucemburku čp. 43 a Apoleny roz. Kasalové (č. 379), dcery Františka Kasala, domkaře v Krucemburku čp. 43.
    - Zvláštní hodnota zápisu: otec nevěsty Jan Kasal byl přítomen a připojil vlastnoruční podpis *„Jan Kasal Otec“*. Zápis upřesňuje věk obou snoubenců a odhaluje mateřské linie v 10. generaci (Martin Pátek v Krucemburku čp. 122 a František Kasal v Krucemburku čp. 43).
    - V rodokmenu celkem evidováno **245 osob** (z toho **73 doložených primárních zápisů** v **86 svazcích**, **98 řádků deníku hledání**).

- 6. 12. 2026: Komplexní kontrola a sjednocení všech textových dat po dokončení 18 badatelských kol:
  - V rodokmenu celkem evidováno **366 osob** (12 generací, 200 rodin), **278 doložených primárních zápisů** v **200 svazcích**, **319 řádků deníku hledání**.
  - Sjednoceny zápisy sňatků (`∞` / `I. ×` / `II. ×` → `×`), opraveno formátování let v `fakta.py` a `fan_chart.py`, normalizovány všechny přepisy v `prepisy.json`, opraveny generace v poznámkách, doplněna chybějící místa na mapu, opraveny odkazy v článcích a vylepšeno rozvržení SVG stromu.

- Další kroky k prozkoumání:
  1. Původ hajného Leopolda Sýse (č. 58), narození jeho dcery Františky Sýsové (* cca 1880–1885) a její sňatek s mistrem kolářským Otakarem Janem Krejzkem (* 6. 5. 1877 Blažkov čp. 20) před r. 1905 – např. prostřednictvím sčítacích operátů 1921 pro Bystřici n. P. – Nové Dvory čp. 147 (SOkA Žďár nad Sázavou).
  2. Slovenská řeckokatolická větev Čáki a Bubanec v matrikách farností Dúbrava, Ruský Hrabovec a Strihovce (Štátny archív v Prešove / FamilySearch): křestní jméno dědečka Čákiho († 5. 10. 1926 Dúbrava čp. 42), rodná příjmení Maryi Čákiové (* 21. 10. 1896 Strihovce) a Júlie Čákiové (* 15. 9. 1868 Strihovce) a potvrzení rodiny Marie Bubancové v Šmigovci (čp. 10 vs. čp. 34).
  3. Původ lesního inženýra Fridricha Hůlka (č. 20, otec Richarda Jarolíma * 26. 3. 1927 Žleby čp. 17).
  4. Starší generace kovářů Černých v Dobšicích čp. 27 a Šišků v Žiželicích čp. 119 (farnost Žehuň).
