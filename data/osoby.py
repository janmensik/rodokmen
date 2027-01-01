# Přímí předci podle Kekulého čísel: 1 = výchozí osoby (děti Kryštof a Tea Menšíkovi),

# otec osoby n má číslo 2n (2 = Jan Menšík), matka 2n+1 (3 = Julie Menšík Čákiová),

# 4–7 prarodiče dětí (rodiče Jana a Julie), 8–15 praprarodiče dětí (prarodiče Jana a Julie)…

#

# JEDNOTNÁ STRUKTURA OSOBY (stejná u předků v P i u bočních příbuzných ve SIDE → "vetev"; popis v tools/fakta.py):

#   n      jméno (tituly patří sem, ne do faktů)

#   y      jen roky: "* 1895", "1890–1944", "asi 1720–1785", "1857 – po 1914", "† před 1888"; plná data patří do f

#   f      události v pořadí  "* datum místo"  →  "× datum místo manžel/ka"  →  "† datum místo",

#          pak ostatní volné údaje (čí syn/dcera, poznámky)

#   roz    rodné příjmení      zam    povolání / postavení      bydl   bydliště

#   puvod  odkud pochází       pohreb místo pohřbu              vztah  (boční příbuzní) vztah k linii

#   st, r, note  stav, klíče zápisů, poznámka



P = {

    # 0. generace – děti Jana a Julie

    1: dict(n="Kryštof, Tea, Hynek a Jonáš Menšíkovi", y="* 2010–2017", st="fam", sex="M",
            f=["Kryštof Adam Menšík (* 20. 3. 2010 Praha)",
               "Tea Apolena Menšíková (* 14. 2. 2013 Praha)",
               "Hynek Albert Menšík (* 10. 7. 2015 Praha)",
               "Jonáš Alex Menšík (* 5. 12. 2017 Praha)",
               "domov v Libčicích nad Vltavou"],
            bydl="Libčice nad Vltavou", puvod="Praha",
            deti=[
                dict(n="Kryštof Adam Menšík", y="* 2010", sex="M",
                     f=["* 20. 3. 2010 Praha", "domov v Libčicích nad Vltavou"],
                     bydl="Libčice nad Vltavou", puvod="Praha", r=[],
                     note="Nejstarší syn Mgr. Jana Menšíka a Mgr. Julie Menšík Čákiové. Narozen 20. 3. 2010 v Praze, žije v Libčicích nad Vltavou."),
                dict(n="Tea Apolena Menšíková", y="* 2013", sex="F",
                     f=["* 14. 2. 2013 Praha", "domov v Libčicích nad Vltavou"],
                     bydl="Libčice nad Vltavou", puvod="Praha", r=[],
                     note="Dcera Mgr. Jana Menšíka a Mgr. Julie Menšík Čákiové. Narozena 14. 2. 2013 v Praze, žije v Libčicích nad Vltavou."),
                dict(n="Hynek Albert Menšík", y="* 2015", sex="M",
                     f=["* 10. 7. 2015 Praha", "domov v Libčicích nad Vltavou"],
                     bydl="Libčice nad Vltavou", puvod="Praha", r=[],
                     note="Syn Mgr. Jana Menšíka a Mgr. Julie Menšík Čákiové. Narozen 10. 7. 2015 v Praze, žije v Libčicích nad Vltavou."),
                dict(n="Jonáš Alex Menšík", y="* 2017", sex="M",
                     f=["* 5. 12. 2017 Praha", "domov v Libčicích nad Vltavou"],
                     bydl="Libčice nad Vltavou", puvod="Praha", r=[],
                     note="Nejmladší syn Mgr. Jana Menšíka a Mgr. Julie Menšík Čákiové. Narozen 5. 12. 2017 v Praze, žije v Libčicích nad Vltavou.")
            ],
            r=[],
            note="Čtyři děti Mgr. Jana Menšíka a Mgr. Julie Menšík Čákiové, narozené v Praze, žijící v Libčicích nad Vltavou."),

    # 1. generace – rodiče (Jan a manželka Julie)

    2: dict(n="Mgr. Jan Menšík", y="* 1980", st="fam",

            f=["* 7. 1. 1980 Praha", "× 12. 9. 2009 Zvíkov Mgr. Julie Menšík Čákiová"],

            zam="právník", bydl="Libčice nad Vltavou (od roku 2009)", r=[],

            note="Výchozí osoba rodokmenu, manžel Mgr. Julie Menšík Čákiové (sňatek 12. 9. 2009 Zvíkov). Vystudoval Právnickou fakultu Univerzity Karlovy v Praze (Mgr.), dříve Gymnázium Buďánka a SŠ Nad Štolou. Od roku 2009 žije v Libčicích nad Vltavou."),

    3: dict(n="Mgr. Julie Menšík Čákiová", y="* 1979", st="fam",

            f=["* 22. 5. 1979 Praha", "× 12. 9. 2009 Zvíkov Mgr. Jan Menšík"],

            roz="Čákiová", bydl="Libčice nad Vltavou (od roku 2009)", r=[],

            note="Mgr., roz. Čákiová, manželka Mgr. Jana Menšíka (sňatek 12. 9. 2009 Zvíkov). Narozena v Praze, od roku 2009 žije v Libčicích nad Vltavou."),



    # 2. generace – prarodiče dětí (rodiče Jana a rodiče Julie)

    4: dict(n="Ing. Radim Menšík", y="1946–2021", st="fam",

            f=["* 13. 9. 1946 Praha", "× asi 1972 Praha Ing. Zdeňka Jarolímová", "† 15. 1. 2021 Praha", "pohřben 27. 1. 2021 Praha"],

            zam="inženýr", r=[], note="Ing. Radim Menšík, otec Jana a Jakuba Menšíkových. Syn doc. RNDr. Miroslava Menšíka a MUDr. Ludmily Menšíkové. Narozen v Praze, sňatek s Ing. Zdeňkou Jarolímovou kolem roku 1972 v Praze."),

    5: dict(n="Ing. Zdeňka Menšíková", y="* 1949", st="fam",

            f=["* 6. 5. 1949", "× asi 1972 Praha Ing. Radim Menšík"],

            roz="Jarolímová", zam="inženýrka dopravy (GŘ ČD, MDČR)", bydl="Praha 6 (Pod Beránkou)", r=[],

            note="Ing., roz. Jarolímová, matka Jana a Jakuba Menšíkových. Dcera Richarda Jarolíma (1927–2012) a Zdenky roz. Holánkové (* 1928). Působila na Ministerstvu dopravy a na Českých drahách. Žijící v Praze 6."),

    6: dict(n="JUDr. Miloslav Čáki", y="* 1947", st="fam",

            f=["* 1. 6. 1947 Vlčice (u Trutnova)", "× PhDr. Eva Krejzková"],

            zam="právník (JUDr., Ministerstvo financí ČR)", bydl="Praha 4 - Háje (Hviezdoslavova); v dětství Červeněves čp. 88", r=[],

            note="Právník (JUDr.), působil na Ministerstvu financí ČR, manžel PhDr. Evy Čákiové. Narozen ve Vlčicích u Trutnova, dětství prožil v Červeněvsi čp. 88 (syn Juraje Čákiho a Marie roz. Bubancové ze Slovenska)."),

    7: dict(n="PhDr. Eva Čákiová", y="* 1946", st="fam",

            f=["* 1. 11. 1946 Rychnov nad Kněžnou", "× JUDr. Miloslav Čáki"],

            roz="Krejzková", bydl="Praha 4 - Háje (Hviezdoslavova), Vrabsko; v dětství Žamberk", r=[],

            note="PhDr., roz. Krejzková, manželka JUDr. Miloslava Čákiho, dcera MUDr. Miroslava Krejzka a MUDr. Věry roz. Černé. Narozena v Rychnově nad Kněžnou, dětství prožila v Žamberku."),



    # 3. generace – praprarodiče dětí / prarodiče Jana a Julie (8–13)

    8: dict(n="doc. RNDr. Miroslav Vladimír Menšík", y="1906–1968", st="doc",

            f=["* 3. 8. 1906 Praha (křest u Nejsv. Trojice v Podskalí)", "× 1940–1942 MUDr. Ludmila Pivničková", "† 12. 1. 1968 Praha"],

            zam="docent deskriptivní geometrie a fotogrammetrie na Stavební fakultě ČVUT; vedoucí redaktor Rozhledů matematicko-fyzikálních (1956–1968)",

            r=["podskali_krest_miroslav_mensik_1906"], note="Matematik, vysokoškolský docent deskriptivní geometrie a fotogrammetrie na Stavební fakultě ČVUT, autor učebnic a vědeckých prací. Narozen 3. 8. 1906 v Praze na Novém Městě čp. 1717 (pokřtěn 9. 8. 1906 u Nejsv. Trojice v Podskalí jako Miroslav Vladimír). Syn Františka Menšíka (* 1873 Jistebnice) a Pavlíny roz. Jirkovské (* 1882 Praha). Z matčiny strany byli jeho bratranci z druhého kolena slavní bratři Linhartové – hrdinové protinacistického odboje v čele s Bedřichem Linhartem (popraveným 1944 na Pankráci) a radiotelegrafistou vysílačky Sparta I Otto Linhartem."),

    9: dict(n="MUDr. Ludmila Menšíková", y="1909–2007", st="doc",
            f=["* 22. 8. 1909 Praha (křest u sv. Apolináře)",
               "× 1940–1942 doc. RNDr. Miroslav Menšík (2. sňatek)",
               "× asi 1935 MUDr. Pech (1. sňatek)",
               "† 2007 Praha", "pohřbena Olšanské hřbitovy (část 006, odd. 7a, hrob 134)"],
            roz="Pivničková", zam="dětská lékařka (pediatr)",
            bydl="Praha 6 - Hradčany (Pod baštami 277/4), dříve Dejvice (Vítězné nám. 1)",
            r=["jindrich_oddani_jan_pivnicka_1908"],
            note="MUDr. Ludmila Menšíková, roz. Pivničková, poprvé provdaná Pechová. Dětská lékařka v Praze, manželka doc. RNDr. Miroslava Menšíka, matka Radima a Ivana Menšíkových. Narozena 22. 8. 1909 v Praze (dle křestního výtahu u sv. Apolináře), dcera učitele měšťanské školy na Hradčanech Jana Emanuela Pivničky a Emmy Marie roz. Tomíčkové. V roce 1928 maturovala na reálném gymnáziu v Bubenči, v roce 1934 promovala na Lékařské fakultě UK v Praze (MUDr.). Působila v Krči, Nemocnici Německý Brod, Plzni a v Dejvicích. Zemřela v roce 2007 a je pohřbena v rodinném hrobě na Olšanech spolu se svou matkou Emmou Pivničkovou. V rodinné paměti se uchoval tragický odkaz příbuzného jménem Linhart, popraveného za války v Praze – jednalo se o Bedřicha Linharta (* 1886, popraven 20. 10. 1944 na Pankráci), bratrance její tchyně Pavlíny Menšíkové roz. Jirkovské."),

    10: dict(n="Richard Jarolím", y="1927–2012", st="fam",

             f=["* 26. 3. 1927 Žleby čp. 17", "× 30. 10. 1948 Rumburk Zdenka Holánková", "† 24. 3. 2012 Hradec Králové"],

             bydl="Hradec Králové",

             r=[], note="Narozen ve Žlebech čp. 17 jako syn Emilie Jarolímové (* 1899 Žleby čp. 37) a Fridricha Hůlka. Nesl rodné příjmení své matky Jarolím, navazující na obuvnické kořeny dědečka Jana Jarolíma (1863–1903) a pradědečka Josefa Jarolíma ve Žlebech. S manželkou Zdenkou roz. Holánkovou prožil život v Hradci Králové, kde zemřel 24. 3. 2012 ve věku 84 let; dědeček Jana z matčiny strany."),

    11: dict(n="Zdenka Jarolímová", y="* 1928", st="fam",

             f=["* 20. 11. 1928 Hluboká čp. 36", "× 30. 10. 1948 Rumburk Richard Jarolím"],

             roz="Holánková", bydl="Hradec Králové",

             r=[], note="Narozena v Hluboké čp. 36 u Krucemburku jako dcera zámečníka Julia Holánka (* 1889 Staré Ransko) a Sofie roz. Henzlové (* 1904 Hluboká). Propojila tradiční železářský a hamernický rod Holánků z Ranska se selským rodem Henzlů z Hluboké. S manželem Richardem Jarolímem žili v Hradci Králové; babička Jana z matčiny strany."),

    12: dict(n="Juraj (Jiří) Čáki", y="* 1919", st="doc",
             f=["* 13. 4. 1919 Dúbrava čp. 42 (okres Snina)", "× Marie Bubancová",
                "syn roľníka Andreje Čakyho (* 5. 3. 1891 Dúbrava) a Maryi (* 21. 10. 1896 Strihovce, sobáš 15. 4. 1918)",
                "vnuk Júlie Čakyové (* 15. 9. 1868 Strihovce, ovdověla 5. 10. 1926 v Dúbravě po dědkovi Čakym)",
                "sourozenci v Dúbravě: Michal (* 1922), Marya (* 1925), Wasil (* 1927), Júlia (* 1930)",
                "bratr Miroslav Čáky se narodil později po r. 1930",
                "příjmení v matrikách a sčítání: Čaky / Čáki / Csáky"],
             puvod="Dúbrava čp. 42 (okres Snina, Zemplín)", bydl="Červeněves čp. 88 (dříve Dúbrava čp. 42)",
             r=["dubrava_scitanie_1930_caki_juraj"],
             note="Dědeček Julie Čákiové z otcovy strany (otec JUDr. Miloslava Čákiho, uváděn též jako Jiří Čáki / Čaky). Narozen 13. 4. 1919 v Dúbravě čp. 42 v okrese Snina na Zemplíně jako nejstarší syn řeckokatolického roľníka Andreje Čakyho (* 5. 3. 1891) a Maryi roz. ze Strihoviec (* 21. 10. 1896). Rodina byla řeckokatolického vyznání a slovenské národnosti. Podle sčítání lidu 1930 žil v Dúbravě čp. 42 s rodiči, babičkou Júlií (* 1868) a sourozenci Michalem, Maryou, Wasilem a sestrou Júlií (* 14. 6. 1930, po níž nese křestní jméno jeho vnučka Mgr. Julie Menšík Čákiová!). Později přesídlil do Čech a žil v Červeněvsi čp. 88 u Smidar."),

    13: dict(n="Marie Čákiová", y="* 1919 / 1922", st="doc",
             f=["* cca 1919–1924 (Šmigovec / Dúbrava, okres Snina)", "× Juraj (Jiří) Čáki"],
             roz="Bubancová", puvod="Šmigovec (příp. Dúbrava, okres Snina)", bydl="Červeněves čp. 88",
             r=["smigovec_scitanie_1930_bubanec_cp_10", "smigovec_scitanie_1930_bubanec_cp_34"],
             note="Babička Julie Čákiové z otcovy strany (matka JUDr. Miloslava Čákiho). Rozená Bubancová (v úředních sčítacích operátech 1930 psáno Búbanec / Búbancová), původem ze Šmigovce v okrese Snina (kde rod Búbanec vlastnil řadu usedlostí, mj. čp. 10 a čp. 34). Nejpravděpodobnější kandidátky ze sčítání lidu 1930 podle věkové shody s manželem Jurajem (* 1919): Marie Búbancová * 21. 11. 1919 v Šmigovci čp. 10 (dcera Vasila Búbance * 1878 a Anny roz. z Ladomírova * 1883), nebo Maria Búbancová * 8. 9. 1922 v Šmigovci čp. 34 (dcera Andreje Búbance * 1875 a Anny * 1882)."),

    14: dict(n="MUDr. Miroslav Krejzek", y="1914–1978", st="doc",
             f=["* 3. 9. 1914 Bystřice nad Pernštejnem č. p. 147", "× MUDr. Věra Černá", "† 27. 5. 1978 Žamberk",
                "maturita 7. 6. 1933 Tišnov (reálné gymnázium)",
                "promoce 23. 6. 1939 Praha (Lékařská fakulta UK, MUDr.)",
                "syn mistra kolářského Otakara Krejzka a Františky roz. Sýsové z Bystřice n. P. č. p. 147 / 433",
                "měl 5 bratrů (Ladislav * 1905, Otakar ml., Bedřich, MUDr. Emil * 1910, MUDr. Václav * 1919)"],
             zam="lékař (MUDr.), primář plicního oddělení a hrudní chirurg v léčebně Albertinum v Žamberku",
             bydl="Žamberk (Habrmanova čp. 627); dříve Bystřice nad Pernštejnem č. p. 147, Hradec Králové, Nymburk",
             puvod="Bystřice nad Pernštejnem",
             r=["cuni_doktori_miroslav_krejzek_1939", "bystrice_oddani_vaclav_krejzek_1949"],
             note="Lékař (MUDr.), významný český ftiseolog a hrudní chirurg, dlouholetý primář plicního oddělení v léčebně Albertinum v Žamberku. Narozen 3. 9. 1914 v Bystřici nad Pernštejnem č. p. 147 (předměstí Nové Dvory, po přečíslování čp. 433) jako čtvrtý ze šesti synů mistra kolářského Otakara Krejzka a Františky roz. Sýsové (dcery hajného Leopolda Sýse z Borovníka). Po maturitě na reálném gymnáziu v Tišnově (1933) vystudoval Lékařskou fakultu Karlovy univerzity v Praze (promoce 23. 6. 1939). Za války pracoval na chirurgické klinice prof. Jana Bedrny v Hradci Králové a na chirurgii v nemocnici v Nymburce (kde poznal svou manželku MUDr. Věru Černou z Poděbrad). V dubnu 1945 se při noční službě v Nymburce nakazil těžkou formou tuberkulózy od vězňů z koncentračních táborů transportovaných vlaky. Po zotavení nastoupil v březnu 1946 do Albertina v Žamberku, kde vybudoval moderní hrudní chirurgii a provedl tisíce plicních operací. Dne 7. 4. 1949 byl spolu s bratrem MUDr. Emilem Krejzkem svědkem na svatbě nejmladšího bratra Václava na Starém Brně (tehdy bydlel v Žamberku v Habrmanově ulici čp. 627). Zemřel 27. 5. 1978 v Žamberku."),

    15: dict(n="MUDr. Věra Krejzková", y="1917–2005", st="doc",
             f=["* 8. 2. 1917 Poděbrady", "× MUDr. Miroslav Krejzek", "† 7. 11. 2005 Žamberk",
                "dcera Josefa Černého a Marie roz. Měšťánkové z Poděbrad"],
             zam="lékařka (MUDr.), primářka v léčebném ústavu Albertinum v Žamberku",
             bydl="Žamberk; dříve Poděbrady",
             roz="Černá", puvod="Poděbrady",
             r=["podebrady_oddani_josef_cerny_1911", "koncice_krest_marie_mestankova_1885"],
             note="Lékařka (MUDr.), ftiseoložka a primářka v odborném léčebném ústavu Albertinum v Žamberku, manželka MUDr. Miroslava Krejzka, matka PhDr. Evy Čákiové a MUDr. Ivy Gajdošové (babička Julie). Narozena 8. 2. 1917 v Poděbradech jako dcera mistra kovářského Josefa Černého a Marie roz. Měšťánkové. Po boku manžela MUDr. Miroslava Krejzka působila po desetiletí v Žamberku."),



    # 4. generace – pradědečci a prababičky (16–23, 30)

    16: dict(n="František Xaver Menšík", y="* 1873", st="doc",

             f=["* 8. 7. 1873 Jistebnice čp. 56", "× 8. 5. 1902 Praha (Týnský chrám) Pavlína Rosalie Jirkovská"],

             zam="c. k. policejní strážník v Praze, poštovní úředník / kancista",

             bydl="Praha I čp. 12 (1902), Staré Město čp. 78, Nové Město čp. 355",

             puvod="Jistebnice č. 56",

             r=["tyn_oddani_frantisek_mensik_1902", "jistebnice_krest_frantisek_mensik_1873"],

             note="Narozen 8. 7. 1873 v Jistebnici čp. 56 jako manželský syn pekaře Josefa Menšíka a Marie roz. Šmedlové. Dne 8. 5. 1902 oddán u Týna s Pavlínou Jirkovskou."),

    17: dict(n="Pavlína Rosalie Menšíková", y="* 1882", st="doc",

             f=["* 2. 11. 1882 Praha I čp. 12", "× 8. 5. 1902 Praha (Týnský chrám) František Menšík"],

             roz="Jirkovská", bydl="Praha I čp. 12", puvod="Praha",

             r=["tyn_krest_pavlina_jirkovska_1882", "tyn_oddani_frantisek_mensik_1902"],

             note="Narozena 2. 11. 1882 v Praze I čp. 12 (pokřtěna 12. 11. 1882 v Týnském chrámu). Dcera kamnáře Aloise Jirkovského a Aloisie roz. Tiché. Dne 8. 5. 1902 oddána u Týna s Františkem Menšíkem. Její kmotrou při křtu byla teta Pavlína Berta Linhartová roz. Jirkovská (* 1854), jejíž synové (vlastní bratranci Pavlíny) Bedřich, Zdeněk, Václav a Otto Linhartovi vytvořili jednu z nejstatečnějších rodin protinacistického odboje (vysílačka Sparta I, Obrana národa, Tři králové); Bedřich Linhart byl v říjnu 1944 popraven v pražské sekyrárně na Pankráci."),
    18: dict(n="Jan Emanuel Pivnička", y="1872 – po 1921", st="doc",
             f=["* 14. 1. 1872 Praha Nové Město čp. 1356 (křest u sv. Štěpána)",
                "× 27. 4. 1908 Praha (kostel sv. Jindřicha) Emma Marie Tomíčková",
                "vystoupil z církve 15. 2. 1921 (Magistrát čj. 3738 C)"],
             zam="definitivní učitel měšťanské chlapecké školy na Hradčanech (dříve u Panny Marie Sněžné)",
             bydl="Praha IV - Hradčany čp. 277 (Pod baštami 4), dříve Malá Strana čp. 196 a 623",
             puvod="Praha Nové Město",
             r=["stepan_krest_jan_pivnicka_1872", "jindrich_oddani_jan_pivnicka_1908"],
             note="Definitivní učitel měšťanské chlapecké školy na Hradčanech. Narozen 14. 1. 1872 v Praze na Novém Městě čp. 1356 (pokřtěn 21. 1. 1872 u sv. Štěpána). Syn mistra krejčovského Josefa Pivničky (rodem z Čechtic) a Antonie roz. Grubnerové z Dobříše. Dne 27. 4. 1908 oddán u sv. Jindřicha s Emmou Marií Tomíčkovou. V roce 1921 vystoupil z církve římskokatolické."),
    19: dict(n="Emma Marie Pivničková", y="1886–?", st="doc",
             f=["* 17. 4. 1886 Warta čp. 59 (Stráž nad Ohří)",
                "× 27. 4. 1908 Praha (kostel sv. Jindřicha) Jan Emanuel Pivnička",
                "pohřbena Olšanské hřbitovy (část 006, odd. 7a, hrob 134)"],
             roz="Tomíčková", bydl="Praha IV - Hradčany čp. 277, dříve Kamenné Žehrovice čp. 164",
             puvod="Warta (Stráž nad Ohří u Hauenštejnu, okres Kadaň)",
             r=["warta_krest_emma_tomickova_1886", "jindrich_oddani_jan_pivnicka_1908"],
             note="Manželka Jana Emanuela Pivničky a matka MUDr. Ludmily Menšíkové. Narozena 17. 4. 1886 v budově železniční stanice Hauenstein-Warta čp. 59 (dnes Stráž nad Ohří pod hradem Hauenštejn, okres Kadaň; v pražském oddacím zápise 1908 chybně zapsáno 7. 4. 1886). Dcera c. k. železničního přednosty stanice Hauenstein-Warta Antonína Tomíčka a Anny roz. Halíkové z Lobče čp. 63. Pohřbena v rodinném hrobě na Olšanech spolu s dcerou Ludmilou. V rodině Jana Menšíka je pamatována jako „paní Pivničková“ (babička otce Ing. Radima Menšíka), u níž rodina na Hradčanech (Pod baštami 277/4) pobývala."),



    # Pokračování 4. generace (20–23, 30)

    20: dict(n="Fridrich Hůlek", y="asi 1885–1898 – ?", st="fam",

             f=["* asi 1885–1898", "působil ve Žlebech (panství Auerspergů / lesní správa)"], zam="lesní inženýr", r=[],

             note="Pradědeček Jana z matčiny strany, vysokoškolsky vzdělaný lesní inženýr (Ing.). V dochovaném rodinném portrétu je zachycen ve slavnostním lesnickém stejnokroji vyššího úředníka s vyšívanou dubovou ratolestí se žaludy na nárameníku a rozetou na klopě. Otec Richarda Jarolíma (* 26. 3. 1927 Žleby čp. 17). Matkou byla dělnice Emilie Jarolímová (* 1899 Žleby čp. 37); vzhledem k nemanželskému svazku nesl syn příjmení matky Jarolím. V rodinném stromu byl zapsán jako Fridrich Hůlek (v českých matrikách zpravidla Bedřich Hůlek, v německých Friedrich Hulek). Původ a předky lze spolehlivě dohledat v matrice narozených pro Žleby 1927 na matrice v Čáslavi, v personálním fondu velkostatku Žleby v SOA Praha nebo ve fondu VŠZLI v Archivu ČVUT."),

    21: dict(n="Emilie Jarolímová", y="1899 – po 1927", st="doc",

             f=["* 15. 4. 1899 Žleby čp. 37", "† po 1927"],

             zam="dělnice",

             r=["zleby_krest_emilie_jarolimova_1899"],

             note="Narozena 15. 4. 1899 ve Žlebech čp. 37 v podzámčí jako dcera obuvnického tovaryše Jana Jarolíma (1863–1903) a Antonie roz. Havlové (* 1857). Pravnučka učitele Ignáce Jeřábka z Čachotína. Matka Richarda Jarolíma (* 1927 Žleby čp. 17). Později provdána za Rudolfa Kačoura; prababička Jana Menšíka."),

    22: dict(n="Julius Holánek", y="1889–1952", st="doc",

             f=["* 20. 7. 1889 Staré Ransko čp. 55", "× 20. 5. 1926 Sofia Henzlová", "† 1952"],

             zam="zámečník", r=["ransko_krest_julius_holanek_1889_index"],

             note="Narozen ve Starém Ransku čp. 55 jako syn zámečníka Františka Holánka a Julie roz. Šímové. Datum narození 20. 7. 1889 i rodič a čp. 55 doloženy úředním zápisem ve farním indexu narozených Krucemburk (sign. 2985, sn. 24, odkaz na knihu TI, fol. 124). V duchu rodové tradice raneckých hutníků se vyučil zámečníkem a kovářem. V květnu 1926 se oženil se Sofií Henzlovou (* 1904), dcerou truhláře a hostinského Franze Henzla z Hluboké. Žil v Hluboké čp. 36; pradědeček Jana Menšíka."),

    23: dict(n="Sofia Henzlová", y="1904–1985", st="doc",

             f=["* 8. 5. 1904 Hluboká čp. 38", "křest 12. 5. 1904 Hluboká (P. Antonín Rohlík)",
                "× 20. 5. 1926 Julius Holánek", "† 1985"],
             bydl="Hluboká čp. 38, později Hluboká čp. 36", puvod="Hluboká čp. 38",
             r=["hluboka_krest_zofie_henzlova_1904"],

             note="Prababička Jana Menšíka. V matrice zapsána jako Žofie Anna. Narozena 8. 5. 1904 v Hluboké čp. 38 a pokřtěna 12. 5. farářem Antonínem Rohlíkem jako manželská dcera truhláře a hostinského Františka Henzla (narozeného 25. 12. 1872 v Hluboké čp. 15) a Aloisie roz. Pospíchalové (narozené 5. 7. 1875 v Chlumu čp. 35). Kmotrou byla Marie Jirková, choť hostinského z Radostína čp. 27. Matriční zápis obsahuje přípisy o sňatku rodičů (16. 8. 1898) i o jejím vlastním sňatku dne 20. 5. 1926 se zámečníkem Juliem Holánkem ze Starého Ranska. Žili v Hluboké čp. 36; maminka Zdenky Jarolímové roz. Holánkové (* 1928)."),

    24: dict(n="Andrej Čáki", y="* 1891", st="doc",
             f=["* 5. 3. 1891 Dúbrava čp. 42 (okres Snina)", "× 15. 4. 1918 Marya ...",
                "otec Juraje (Jiřího) Čákiho (* 1919)",
                "syn ... Čákiho († 1926) a Júlie (* 1868)",
                "příjmení v záznamech: Čaky / Čáki"],
             zam="roľník v Dúbravě čp. 42",
             bydl="Dúbrava čp. 42 (okres Snina, Zemplín)", puvod="Dúbrava čp. 42",
             r=["dubrava_scitanie_1930_caki_juraj"],
             note="Řeckokatolický roľník v Dúbravě čp. 42 v okrese Snina na Zemplíně, otec Juraje (Jiřího) Čákiho a dědeček JUDr. Miloslava Čákiho (pradědeček Julie). Narozen 5. 3. 1891 v Dúbravě čp. 42. Dne 15. 4. 1918 se oženil s Maryou pocházející ze sousedních Strihoviec (* 1896). Spolu hospodařili na rodové usedlosti čp. 42 a v roce 1930 měli děti: Juraj (* 1919, dědeček Julie), Michal (* 1922), Marya (* 1925), Wasil (* 1927) a novorozenou Júlii (* 1930). V domácnosti s nimi žila i jeho ovdovělá matka Júlie (* 1868)."),

    25: dict(n="Marya Čákiová", y="* 1896", st="doc",
             f=["* 21. 10. 1896 Strihovce (okres Snina)", "× 15. 4. 1918 Andrej Čáki (Čaky)",
                "matka Juraje (Jiřího) Čákiho (* 1919)",
                "přistahována do Dúbravy čp. 42 po sňatku 15. 4. 1918"],
             roz="", bydl="Dúbrava čp. 42 (dříve Strihovce)", puvod="Strihovce (okres Snina, Zemplín)",
             r=["dubrava_scitanie_1930_caki_juraj"],
             note="Řeckokatolická hospodyně v Dúbravě čp. 42, matka Juraje (Jiřího) Čákiho a babička JUDr. Miloslava Čákiho (prababička Julie). Narozena 21. 10. 1896 ve Strihovcích v okrese Snina na Zemplíně. Dne 15. 4. 1918 se provdala za roľníka Andreje Čákiho (Čakyho) a přistahovala se do Dúbravy čp. 42. Ve sčítání lidu 1930 doložena s manželem, pěti dětmi a tchýní Júlií."),

    28: dict(n="Otakar Jan Krejzek", y="1877 – po 1949", st="doc",
             f=["* 6. 5. 1877 Blažkov čp. 20 (pokřtěn 10. 5. 1877 farářem Ferd. Císařem)",
                "× před 1905 Františka Sýsová", "† po 7. 4. 1949",
                "otec primáře MUDr. Miroslava Krejzka a jeho 5 bratrů (Ladislav, Otakar ml., Bedřich, MUDr. Emil, MUDr. Václav)"],
             zam="mistr kolářský na Nových Dvorech u Bystřice nad Pernštejnem č. p. 147 (později č. p. 433)",
             bydl="Bystřice nad Pernštejnem č. p. 147 / č. p. 433 (Nové Dvory)", puvod="Blažkov čp. 20",
             r=["cuni_doktori_miroslav_krejzek_1939", "bystrice_oddani_emil_krejzek_1943", "bystrice_oddani_vaclav_krejzek_1949", "blazkov_krest_otakar_krejzek_1877"],
             note="Mistr kolářský v Bystřici nad Pernštejnem na předměstí Nové Dvory č. p. 147, po přečíslování č. p. 433 (doložen v Adresářích Republiky Československé 1931–1939 i v oddacích zápisech synů z let 1943 a 1949). Narozen 6. května 1877 v Blažkově čp. 20 v rodině evangelického rolníka Václava Krejska (pozdějšího starosty Blažkova) a Marie rozené Hamříkové. S manželkou Františkou rozenou Sýsovou (dcerou hajného Leopolda Sýse z Borovníka) vychovali šest synů, z nichž všichni dosáhli vysokoškolského či vyššího vzdělání (tři lékaři a tři pedagogové): Ladislava (* 1905, odborný učitel měšťanské chlapecké školy v Bystřici n/P. čp. 451), Otakara ml. (* 1907, učitel ve Velkých Janovicích u Jimramova, poručík pěšího pluku 31 v Jihlavě), MUDr. Emila (* 11. 10. 1910 Bystřice n/P., praktický lékař v Bystřici n/P.), Bedřicha (* 1912, učitel v Cikháji u Žďáru), MUDr. Miroslava (* 3. 9. 1914 Bystřice n/P., primář Albertina v Žamberku) a MUDr. Václava (* 25. 3. 1919 Bystřice n/P., lékař)."),

    29: dict(n="Františka Krejzková", y="asi 1880 – po 1949", st="doc",
             f=["* asi 1880–1885", "× před 1905 Otakar Krejzek", "† po 7. 4. 1949",
                "dcera hajného Leopolda Sýse z Borovníka",
                "matka primáře MUDr. Miroslava Krejzka a jeho 5 bratrů"],
             roz="Sýsová",
             bydl="Bystřice nad Pernštejnem č. p. 147 / č. p. 433 (Nové Dvory)", puvod="Borovník",
             r=["cuni_doktori_miroslav_krejzek_1939", "bystrice_oddani_emil_krejzek_1943", "bystrice_oddani_vaclav_krejzek_1949"],
             note="Rozená Sýsová, dcera hajného Leopolda Sýse z Borovníka. Manželka mistra kolářského Otakara Krejzka v Bystřici nad Pernštejnem na Nových Dvorech č. p. 147 / 433, matka šesti synů včetně primáře MUDr. Miroslava Krejzka a praktického lékaře MUDr. Emila Krejzka (prababička Julie). Doložena v univerzitní matrice doktorů Karlovy univerzity (1939) a v oddacích zápisech synů Emila (1943) a Václava (1949), které odhalily její rodné příjmení Sýsová a otce Leopolda Sýse, hajného z Borovníka. V dubnu 1949 byla římskokatolického vyznání a naživu."),

    30: dict(n="Josef Černý", y="* 1886", st="doc",
             f=["* 16. 2. 1886 Poděbrady č. 15/II", "× 14. 6. 1911 Poděbrady Marie Měšťánková"],
             zam="mistr kovářský v Poděbradech na Zámostí čp. 15/II",
             bydl="Poděbrady č. 15/II", puvod="Poděbrady",
             r=["podebrady_oddani_josef_cerny_1911", "podebrady_oddani_jan_cerny_1885"],
             note="Mistr kovářský v Poděbradech na Zámostí (čp. 15/II). Narozen 16. 2. 1886 v Poděbradech jako syn kováře Jana Černého a Anny roz. Hromadové z Chvalovic. Dne 14. 6. 1911 byl v Poděbradech oddán s Marií Měšťánkovou z Končic. Otec lékařky MUDr. Věry Krejzkové roz. Černé (pradědeček Julie)."),

    31: dict(n="Marie Černá", y="1885–1972", st="doc",
             f=["* 13. 12. 1885 Končice čp. 14", "× 14. 6. 1911 Poděbrady Josef Černý", "† 25. 10. 1972 Žamberk (léčebna Albertinum)"],
             roz="Měšťánková", zam="v domácnosti, dříve obchodnice",
             bydl="Poděbrady č. 13/II a 15/II, v závěru života Žamberk",
             puvod="Končice čp. 14 (farnost Žiželice)",
             r=["koncice_krest_marie_mestankova_1885", "podebrady_oddani_josef_cerny_1911"],
             note="Narozena 13. 12. 1885 v Končicích čp. 14 (pokřtěna 20. 12. 1885 v kostele sv. Prokopa v Žiželicích) jako dcera rolníka Josefa Měšťánka a Kateřiny roz. Ouzké. Dne 14. 6. 1911 se v Poděbradech provdala za mistra kovářského Josefa Černého. Matka lékařky MUDr. Věry Krejzkové roz. Černé (prababička Julie). V říjnu 1921 vystoupila z římskokatolické církve a přestoupila k Církvi československé. V závěru života žila v Žamberku u rodiny své dcery a zetě primáře Miroslava Krejzka; zemřela 25. 10. 1972 v Albertinu v Žamberku ve věku nedožitých 87 let."),



    # 5. generace – praprarodiče (32–35, 42–47)

    32: dict(n="Josef Menšík", y="* 1832", st="doc",

             f=["* 18. 3. 1832 Jistebnice čp. 156", "× 31. 1. 1865 Jistebnice Marie Šmedlová"],

             zam="pekař v Jistebnici čp. 156 a 56", puvod="Jistebnice",

             r=["jistebnice_krest_josef_mensik_1832", "jistebnice_krest_frantisek_mensik_1873", "jistebnice_oddani_josef_mensik_1865"],

             note="Mistr pekařský v Jistebnici čp. 156 a 56. Narozen 18. 3. 1832 v Jistebnici čp. 156 (pokřtěn 20. 3. 1832 kaplanem P. Fabriciem Dvořákem). Syn pekaře Josefa Menšíka a Barbory roz. Horychové. Oddán 31. 1. 1865 v Jistebnici s Marií Šmedlovou."),

    33: dict(n="Marie Menšíková", y="* 1835", st="doc",

             f=["* 18. 6. 1835 Jistebnice čp. 48", "× 31. 1. 1865 Jistebnice Josef Menšík"],

             roz="Šmedlová", puvod="Jistebnice",

             r=["jistebnice_krest_marie_smedlova_1835", "jistebnice_krest_frantisek_mensik_1873", "jistebnice_oddani_josef_mensik_1865"],

             note="Narozena i pokřtěna 18. 6. 1835 v Jistebnici čp. 48. Dcera Antonína Šmedly, punčocháře a pozdějšího kostelníka v Jistebnici čp. 48, a Františky roz. Šebelové z Vlasenic."),

    34: dict(n="Alois Jirkovský", y="1859–1925", st="doc",

             f=["* 7. 4. 1859 Praha (křest u sv. Haštala)", "× 19. 1. 1885 Praha (Týnský chrám) Aloisie Marie Tichá", "† 27. 11. 1925 Praha"],

             zam="kamnář v Praze", bydl="Praha I čp. 12",

             r=["hastal_krest_alois_jirkovsky_1859", "praha_prihlaska_frantisek_jirkovsky_1860", "tyn_oddani_alois_jirkovsky_1885", "tyn_krest_pavlina_jirkovska_1882", "tyn_oddani_frantisek_mensik_1902"],

             note="Kamnářský dělník a kamnář v Praze na Starém Městě čp. 12. Narozen 7. 4. 1859 v Praze (pokřtěn ve farnosti sv. Haštala), zemřel 27. 11. 1925 (připsáno na pražské policejní přihlášce). Syn Františka Jirkovského, hrnčířského tovaryše v Praze (rodilého z Kutné Hory) a Aloisie roz. Franzové z Prahy. Oddán 19. 1. 1885 u Týna s Aloisií Marií Tichou. Jeho sestra Pavlína Berta Jirkovská (* 1854/1855) se v roce 1883 provdala za mlynářského Jana Linharta a stala se matkou odbojářů bratří Linhartových."),

    35: dict(n="Aloisie Marie Jirkovská", y="* 1858", st="doc",

             f=["* 12. 7. 1858 Praha Nové Město čp. 501 (křest u sv. Apolináře)", "× 19. 1. 1885 Praha (Týnský chrám) Alois Jirkovský"],

             roz="Tichá", bydl="Praha I čp. 12", puvod="Březnice",

             r=["apolinar_krest_aloisie_ticha_1858", "tyn_oddani_alois_jirkovsky_1885", "tyn_krest_pavlina_jirkovska_1882", "tyn_oddani_frantisek_mensik_1902"],

             note="Narozena 12. 7. 1858 v Praze na Novém Městě čp. 501, pokřtěna 18. 7. 1858 u sv. Apolináře, příslušná do Březnice. Dcera mistra krejčího Františka Tichého v Praze (rodilého z Březnice) a Anny roz. Svobodové z Prahy. Manželka kamnáře Aloise Jirkovského a matka Pavlíny Rosalie Menšíkové."),
    36: dict(n="Josef Pivnička", y="* 1844", st="doc",
             f=["* 8. 3. 1844 Čechtice čp. 39",
                "× 3. 10. 1869 Praha (kostel sv. Jiljí) Antonie Grubnerová"],
             zam="mistr krejčovský v Praze na Novém Městě čp. 1356-II",
             bydl="Praha Nové Město čp. 1356, dříve Staré Město čp. 326",
             puvod="Čechtice čp. 39 (okres Dolní Kralovice / Ledeč nad Sázavou)",
             r=["cechtice_krest_josef_pivnicka_1844", "jilji_oddani_josef_pivnicka_1869", "stepan_krest_jan_pivnicka_1872"],
             note="Mistr krejčí v Praze. Narozen 8. 3. 1844 v Čechticích čp. 39, pokřtěn 10. 3. 1844. Syn souseda a mistra provaznického v Čechticích Josefa Pivničky a Josefy roz. Boháčkové. Dne 3. 10. 1869 oddán u sv. Jiljí na Starém Městě s Antonií Grubnerovou z Dobříše."),
    37: dict(n="Antonie Pivničková", y="* 1843", st="doc",
             f=["* 6. 2. 1843 Dobříš čp. 68",
                "× 3. 10. 1869 Praha (kostel sv. Jiljí) Josef Pivnička"],
             roz="Grubnerová", bydl="Praha Nové Město čp. 1356", puvod="Dobříš čp. 68 (okres Příbram)",
             r=["dobris_krest_antonie_grubnerova_1843", "jilji_oddani_josef_pivnicka_1869", "stepan_krest_jan_pivnicka_1872"],
             note="Manželka mistra krejčího Josefa Pivničky. Narozena 6. 2. 1843 v Dobříši čp. 68, pokřtěna 7. 2. 1843 jako Antonia Apolena. Dcera dobříšského mistra krejčovského Antonína Grubnera a Barbory roz. Klaudyové (v pražské matrice r. 1869 zkomoleno na Filoridová)."),
    38: dict(n="Antonín Tomíček", y="1853–před 1908", st="doc",
             f=["* 30. 4. 1853 Kolín", "× 29. 1. 1880 Minice Anna Halíková", "† před dubnem 1908"],
             zam="c. k. železniční úředník a přednosta stanice (Buštěhradská dráha)",
             bydl="Warta čp. 59 (Stráž nad Ohří), dříve Chomutov čp. 608", puvod="Kolín",
             r=["kolin_krest_antonin_tomicek_1853", "minice_oddani_antonin_tomicek_1880", "warta_krest_emma_tomickova_1886", "jindrich_oddani_jan_pivnicka_1908"],
             note="Pradědeček Jana z otcovy strany (dědeček MUDr. Ludmily Menšíkové). Narozen 30. 4. 1853 v Kolíně jako syn Josefa Tomíčka, c. k. kancelisty v Kouřimi a Karolíny roz. Harrerové z Kolína čp. 122. Železniční úředník Buštěhradské dráhy – při sňatku 29. 1. 1880 v Minicích působil v Chomutově čp. 608, později se stal přednostou železniční stanice Hauenstein-Warta čp. 59 (dnes Stráž nad Ohří pod hradem Hauenštejn). Manžel Anny roz. Halíkové a otec Emmy Marie Pivničkové roz. Tomíčkové. Zemřel před dubnem 1908."),
    39: dict(n="Anna Tomíčková", y="1857–před 1908", st="doc",
             f=["* 7. 3. 1857 Lobeč čp. 63 (u Kralup nad Vltavou)", "× 29. 1. 1880 Minice Antonín Tomíček", "† před dubnem 1908"],
             roz="Halíková", bydl="Warta čp. 59, dříve Lobeč čp. 63", puvod="Lobeč (Kralupy nad Vltavou)",
             r=["minice_krest_anna_halikova_1857", "minice_oddani_antonin_tomicek_1880", "warta_krest_emma_tomickova_1886", "jindrich_oddani_jan_pivnicka_1908"],
             note="Prababička Jana z otcovy strany (babička MUDr. Ludmily Menšíkové). Narozena 7. 3. 1857 v Lobči čp. 63 (farnost Minice u Kralup nad Vltavou) jako dcera Josefa Halíka, gruntovníka v Holubicích a posléze úředníka kralupského cukrovaru v Lobči čp. 63, a Marie roz. Procházkové z Holubic čp. 4. Dne 29. 1. 1880 byla v chrámu Páně v Minicích oddána s úředníkem Buštěhradské dráhy Antonínem Tomíčkem. Zemřela před dubnem 1908."),

    42: dict(n="Jan Jarolím", y="1863–1903", st="doc",

             f=["* 4. 6. 1863 Žleby čp. 126", "× 29. 5. 1888 Dolní Krupá Antonie Havlová", "† 31. 7. 1903 Žleby čp. 37"],

             zam="obuvník", bydl="Žleby čp. 37",

             r=["krupa_oddani_jan_jarolim_1888", "zleby_umrti_jan_jarolim_1903", "zleby_krest_jan_jarolim_1863", "zleby_krest_emilie_jarolimova_1899"],

             note="Křest (Žleby 10, pag. 285, sn. 290), sňatek (Dolní Krupá 5946, sn. 102) i úmrtí na tuberkulózu (Žleby 35, pag. 666, sn. 337) doloženy přímo ze snímků matrik."),

    43: dict(n="Antonie Havlová", y="1857 – po 1914", st="doc",

             f=["* 13. 1. 1857 Dolní Krupá čp. 42", "× 29. 5. 1888 Dolní Krupá Jan Jarolím", "† po 1914"],

             r=["krupa_krest_antonie_havlova_1857", "krupa_oddani_jan_jarolim_1888", "zleby_krest_emilie_jarolimova_1899", "zleby_umrti_jan_jarolim_1903"],

             note="Narození v Dolní Krupé čp. 42 (sign. 2840, sn. 206) i sňatek 29. 5. 1888 (sign. 5946, sn. 102) doloženy ze snímků matrik SOA Zámrsk. Dcera mistra krejčovského Jana Havla a Anny roz. Jeřábkové."),

    44: dict(n="František Holánek", y="1854–1935", st="doc",

             f=["* 4. 8. 1854 Staré Ransko čp. 53", "× Julie Šímová", "† 3. 4. 1935 Staré Ransko čp. 13 (80 let)"],

             zam="zámečník a strojnický mistr", bydl="Staré Ransko čp. 53, čp. 55 a čp. 13", puvod="Staré Ransko čp. 53",

             r=["ransko_krest_frantisek_holanek_1854", "ransko_umrti_julie_holankova_1928", "ransko_umrti_frantisek_holanek_1935"],

             note="Narození ve Starém Ransku čp. 53 doloženo z matriky SOA Zámrsk / ARON (sign. 711, sn. 188, pag. 185, pokřtěn 4. 8. 1854). Strojnický mistr v raneckých železárnách, bytem ve Starém Ransku čp. 55 a na odpočinku v čp. 13. Zemřel náhle jako vdovec 3. 4. 1935 ve Starém Ransku čp. 13 (sign. 8327, sn. 184, pag. 355–356; v úmrtním zápise uvedeno mylné datum narození 4. 10. 1854) a 6. 4. 1935 byl pohřben u sv. Mikuláše v Krucemburku."),

    45: dict(n="Julie Šímová", y="1854–1928", st="doc",

             f=["* 16. 3. 1854 Staré Ransko čp. 46", "křest 18. 3. 1854 Krucemburk (P. Ferdinand Rimeš)", "× František Holánek", "† 7. 2. 1928 Staré Ransko čp. 13 (73 let)"],
             bydl="Staré Ransko čp. 46, čp. 55 a čp. 13", puvod="Staré Ransko čp. 46",
             r=["ransko_krest_julie_simova_1854", "ransko_umrti_julie_holankova_1928"],

             note="Narození ve Starém Ransku čp. 46 doloženo z matriky SOA Zámrsk / ARON (sign. 711, sn. 183, fol. 180, pokřtěna 18. 3. 1854). Dcera havíře a kovolijce Matěje Šímy a Františky roz. Benové. Manželka strojnického mistra Františka Holánka. Zemřela 7. 2. 1928 ve Starém Ransku čp. 13 (sign. 8327, sn. 180, pag. 347–348; v úmrtním zápise uvedeno mylné datum narození 22. 5. 1854) a 9. 2. 1928 byla pohřbena u sv. Mikuláše v Krucemburku." ),

    46: dict(n="Franz Henzl", y="1872–1954", st="doc",
             f=["* 12. 7. 1872 Hluboká čp. 15", "křest 13. 7. 1872 Hluboká (P. Augustin Jelínek)",
                "kř. list 1898 k sňatku do Chlumu", "× 16. 8. 1898 Chlum Aloisie Pospíchalová", "† 15. 2. 1954 Havlíčkův Brod čp. 539"],
             zam="truhlář a hostinský", bydl="Hluboká čp. 15", puvod="Hluboká čp. 15",
             r=["hluboka_krest_franz_henzl_1872", "hluboka_krest_zofie_henzlova_1904"],
             note="Pradědeček Jana Menšíka. Narozen 12. 7. 1872 v Hluboké čp. 15 a pokřtěn 13. 7. farářem Augustinem Jelínkem. Truhlář a hostinský na rodové usedlosti čp. 15 v Hluboké u Krucemburku. Manželský syn čtvrtníka Václava Henzla a Marie roz. Procházkové z čp. 7; vnuk Jana Henzla a Františka Procházky. Křestní zápis nese přípisy o vystavení křestního listu 9. 4. 1893 k plnoletosti, 12. 7. 1898 k sňatku do Chlumu s Aloisií Pospíchalovou a úřední záznam MNV Křižanov o úmrtí 15. 2. 1954 v Havlíčkově Brodě (Dolní čp. 539). Otec Sofie Holánkové roz. Henzlové."),

    47: dict(n="Aloisie Pospíchalová", y="1875–1957", st="doc",
             f=["* 8. 1. 1875 Chlum čp. 31", "křest 8. 1. 1875 Chlum (P. J. Šimek)",
                "legitimována sňatkem rodičů 4. 2. 1876", "× 16. 8. 1898 Chlum Franz Henzl", "† 1957"],
             r=["chlum_krest_aloisie_pospichalova_1875", "hluboka_krest_zofie_henzlova_1904"],
             bydl="Chlum čp. 31, později Hluboká čp. 15", puvod="Chlum čp. 31",
             note="Prababička Jana Menšíka. Narozena 8. 1. 1875 v Chlumu čp. 31 a téhož dne pokřtěna farářem J. Šimkem. Dcera tesaře Jana Pospíchala a Františky roz. Podroužkové; legitimována následným sňatkem rodičů dne 4. 2. 1876 (oddací kniha farnosti, Lit. O. pag. 22). Matriční záznam vyvrací starší rodinnou tradici o rodičích (František Pospíchal a Anna Bencová). Manželka truhláře a hostinského Franze Henzla na rodovém gruntě čp. 15 v Hluboké a maminka Sofie Holánkové roz. Henzlové (* 1904)."),



    48: dict(n="... Čáki", y="† 1926", st="doc",
             f=["× 30. 9. 1888 Júlia ...", "† 5. 10. 1926 Dúbrava čp. 42",
                "otec roľníka Andreje Čákiho (* 1891) a dědeček Juraje (* 1919)",
                "příjmení v záznamech: Čaky / Čáki"],
             zam="roľník v Dúbravě čp. 42",
             bydl="Dúbrava čp. 42", puvod="Dúbrava čp. 42 (okres Snina, Zemplín)",
             r=["dubrava_scitanie_1930_caki_juraj"],
             note="Řeckokatolický roľník v Dúbravě čp. 42, otec Andreje Čákiho a dědeček Juraje Čákiho (prapradědeček Julie). Dne 30. 9. 1888 se oženil s Júlií ze Strihoviec (* 1868). Hospodařili na usedlosti čp. 42 v Dúbravě. Měli celkem 12 dětí (do roku 1930 jich 9 zemřelo a 3 zůstaly naživu). Zemřel 5. 10. 1926 v Dúbravě čp. 42 (datum sňatku i úmrtí zapsáno v operátu sčítání 1930 u jeho ovdovělé manželky). Křestní jméno bude ověřeno v řeckokatolické matrice farnosti Ruský Hrabovec."),

    49: dict(n="Júlia Čákiová", y="1868 – po 1930", st="doc",
             f=["* 15. 9. 1868 Strihovce (okres Snina)", "× 30. 9. 1888 ... Čáki (Čaky)",
                "† po 1930 (ovdověla 5. 10. 1926)",
                "matka 12 dětí (mj. roľníka Andreje Čákiho * 1891)"],
             roz="", bydl="Dúbrava čp. 42 (dříve Strihovce)", puvod="Strihovce (okres Snina, Zemplín)",
             r=["dubrava_scitanie_1930_caki_juraj"],
             note="Řeckokatolická hospodyně a výminkářka v Dúbravě čp. 42, matka Andreje Čákiho a babička Juraje Čákiho (praprababička Julie). Narozena 15. 9. 1868 ve Strihovcích v okrese Snina na Zemplíně. Dne 30. 9. 1888 se provdala za roľníka Čákiho do Dúbravy čp. 42. Byla matkou 12 dětí, z nichž 9 zemřelo a 3 žily v roce 1930. Dne 5. 10. 1926 ovdověla. Při sčítání lidu 1930 žila na výminku u svého syna Andreje (* 1891) a vnoučat včetně Juraje (* 1919) a novorozené vnučky Júlie (* 14. 6. 1930)."),

    56: dict(n="Václav Krejsek", y="* cca 1848 – po 1923", st="doc",
             f=["* cca 1848 Blažkov čp. 26", "× 24. 11. 1867 Zvole / Blažkov Marie Hamříková", "† po 1923",
                "otec mistra kolářského Otakara Jana Krejzka (* 1877)"],
             zam="rolník v Blažkově čp. 20 a starosta obce Blažkov (1923)",
             bydl="Blažkov čp. 20 (dříve čp. 26)", puvod="Blažkov čp. 26",
             r=["blazkov_oddani_vaclav_krejsek_1867", "blazkov_krest_otakar_krejzek_1877"],
             note="Evangelický rolník a starosta obce Blažkov na Novoměstsku. Narodil se kolem roku 1848 v Blažkově čp. 26 jako syn sedláka Jana Krejska a Anny rozené Procházkové z Josefsdorfu (Storfu). Dne 24. listopadu 1867 byl ve věku 19 let oddán s Marií Hamříkovou z Blažkova čp. 14. Hospodařili na usedlosti čp. 20 v Blažkově, kde se jim v květnu 1877 narodil syn Otakar Jan Krejzek, budoucí bystřický mistr kolářský a pradědeček Julie. V říjnu 1923 byl zvolen starostou obce Blažkov (doložen v Chytilově adresáři 1924)."),

    57: dict(n="Marie Krejsková", y="* 1849 – po 1885", st="doc",
             f=["* 16. 4. 1849 Blažkov čp. 14 (pokřtěna 17. 4. 1849 ve Zvoli)", "× 24. 11. 1867 Václav Krejsek", "† po 1885",
                "matka mistra kolářského Otakara Jana Krejzka (* 1877)"],
             roz="Hamříková", zam="v domácnosti / hospodyně",
             bydl="Blažkov čp. 20 (rodný dům čp. 14)", puvod="Blažkov čp. 14",
             r=["blazkov_krest_marianna_hamrikova_1849", "blazkov_oddani_vaclav_krejsek_1867", "blazkov_krest_otakar_krejzek_1877"],
             note="Narozena 16. dubna 1849 v Blažkově čp. 14 jako dcera svobodníka Františka Hamříka a Anny rozené Falské ze Zvole. Pokřtěna následujícího dne ve Zvoli jménem Marianna. Dne 24. listopadu 1867 se provdala za rolníka Václava Krejska a byla matkou šesti dětí včetně mistra kolářského Otakara Krejska (prababička Julie)."),

    58: dict(n="Leopold Sýs", y="", st="doc",
             f=["otec Františky Krejzkové roz. Sýsové"],
             zam="hajný v Borovníku", bydl="Borovník", puvod="Borovník",
             r=["bystrice_oddani_emil_krejzek_1943", "bystrice_oddani_vaclav_krejzek_1949"],
             note="Hajný v Borovníku (u Březí a Osové Bítýšky na Tišnovsku / Velkobítešsku), otec Františky Krejzkové roz. Sýsové a dědeček šesti bratří Krejzkových včetně primáře MUDr. Miroslava Krejzka (prapradědeček Julie). Doložen v oddacích zápisech vnuků MUDr. Emila Krejzka (12. 6. 1943 v Bystřici nad Pernštejnem) a MUC. Václava Krejzka (7. 4. 1949 na Starém Brně)."),

    60: dict(n="Jan Černý", y="* 1860 – † 1946", st="doc",
             f=["* 12. 3. 1860 Dobšice čp. 27", "× 20. 7. 1885 Poděbrady Anna Hromadová", "× 17. 9. 1901 Poděbrady Marie Bedrnová (2. sňatek)", "† 3. 1. 1946 Poděbrady čp. 27/II"],
             zam="mistr kovářský v Malém Zboží čp. 15 a Poděbradech čp. 27/II",
             bydl="Poděbrady čp. 27/II, dříve Malé Zboží čp. 15", puvod="Dobšice čp. 27 (fara Žehuň)",
             r=["dobsice_krest_jan_cerny_1860", "podebrady_oddani_jan_cerny_1885", "podebrady_oddani_jan_cerny_1901", "podebrady_oddani_josef_cerny_1911", "podebrady_umrti_jan_cerny_1946"],
             note="Mistr kovářský v Malém Zboží čp. 15 a v Poděbradech čp. 15/II (později čp. 27/II). Narozen 12. 3. 1860 v Dobšicích čp. 27 (v oddacím zápise z roku 1885 byl chybně zapsán měsíc prosinec místo března, což spolehlivě vyvrací křestní matrika s úředním přípisem o vydání křestního listu k sňatku z 3. 7. 1885) jako manželský syn kováře Františka Černého a Kateřiny roz. Michlové. Dne 20. 7. 1885 byl v Poděbradech oddán s Annou Hromadovou z Chvalovic; po jejím úmrtí v březnu 1901 se dne 17. 9. 1901 v Poděbradech podruhé oženil s 28letou Marií roz. Bedrnovou z Přední Lhoty čp. 58 (narozenou 25. 5. 1873 ve Velkých Chvalovicích čp. 47; v pozdějším úmrtním zápise z r. 1946 zkomoleně zapsána jako Bednářová). Zemřel 3. 1. 1946 v Poděbradech čp. 27/II ve věku 85 let na arteriosklerózu a byl zpopelněn v Městském krematoriu v Nymburce (5. 1. 1946). Otec poděbradského mistra kovářského Josefa Černého (* 1886)."),

    61: dict(n="Anna Černá", y="* 1864 – † 1901", st="doc",
             f=["* 29. 6. 1864 Chvalovice čp. 21", "× 20. 7. 1885 Poděbrady Jan Černý", "† 10. 3. 1901 Malé Zboží čp. 15"],
             roz="Hromadová", bydl="Poděbrady / Malé Zboží čp. 15", puvod="Chvalovice čp. 21",
             r=["chvalovice_krest_anna_hromadova_1864", "podebrady_oddani_jan_cerny_1885", "podebrady_oddani_josef_cerny_1911", "podebrady_umrti_anna_cerna_1901"],
             note="Narozena 29. 6. 1864 v Chvalovicích čp. 21 jako manželská dcera rolníka Václava Hromady a Anny roz. Kovaříkové z Chvalovic čp. 21. Dne 20. 7. 1885 se v Poděbradech provdala za mistra kovářského Jana Černého. Zemřela 10. 3. 1901 v Malém Zboží čp. 15 ve věku 37 let na tuberkulózu (pohřbena 12. 3. 1901). Matka poděbradského mistra kovářského Josefa Černého (* 1886) a prababička Julie."),

    62: dict(n="Josef Měšťánek", y="* 1859", st="doc",
             f=["* 16. 1. 1859 Bojiště čp. 10 (okres Kolín)", "× 3. 4. 1883 Končice čp. 71 Kateřina Ouzká"],
             zam="mistr tesařský, rolník v Končicích čp. 14, později obchodník v Poděbradech čp. 13/II",
             bydl="Poděbrady čp. 13/II, dříve Končice čp. 14", puvod="Bojiště čp. 10 (okres Kolín)",
             r=["bojiste_krest_josef_mestanek_1859", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885", "podebrady_oddani_josef_cerny_1911"],
             note="Mistr tesařský a rolník v Končicích čp. 14, později obchodník a hostinský v Poděbradech čp. 13/II (resp. 13-IV). Narozen 16. 1. 1859 v Bojišti čp. 10 jako syn tesaře Václava Měšťánka a Barbory roz. Kosové. Pokřtěn 17. 1. 1859 kaplanem Ferdinandem Cvejnem. Dne 3. 4. 1883 oddán v Končicích s Kateřinou Ouzkou; v době jejího úmrtí dne 2. 10. 1925 ještě žil jako hostinský v Poděbradech. Otec Marie Černé roz. Měšťánkové (pradědeček Julie)."),

    63: dict(n="Kateřina Měšťánková", y="* 1862 – † 1925", st="doc",
             f=["* 11. 4. 1862 Končice čp. 14", "× 3. 4. 1883 Končice čp. 71 Josef Měšťánek", "† 2. 10. 1925 Poděbrady čp. 13/IV"],
             roz="Ouzká", bydl="Poděbrady čp. 13/IV, dříve Končice čp. 14", puvod="Končice čp. 14",
             r=["koncice_krest_katerina_ouzka_1862", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885", "podebrady_oddani_josef_cerny_1911", "podebrady_umrti_katerina_mestankova_1925"],
             note="Narozena 11. 4. 1862 v Končicích čp. 14 (pokřtěna 13. 4. 1862) jako nemanželská dcera svobodné matky Kateřiny Ouzké a vnučka baráčníka Jiřího Ouzkého z čp. 14 a Barbory roz. Daníčkové z čp. 12. V oddacím zápise z roku 1883 byl její věk chybně zapsán jako 26 let (tedy narození cca 1857), ve skutečnosti se však vdávala necelé dva týdny před svými 21. narozeninami a jako nezletilá musela mít vrchnoporučenské svolení soudu v Chlumci n. C. Na okraji křestního zápisu je autentický přípis: 'List křestní k oddavkám vydán dne 29. března 1883 čj. 2868'. Zemřela 2. 10. 1925 v Poděbradech čp. 13-IV ve věku 63 let na rakovinu žaludku (pohřbena 4. 10. 1925). Matka Marie Černé roz. Měšťánkové (prababička Julie)."),



    # 6. generace (64–70, 84–93)

    64: dict(n="Josef Menšík st.", y="* 1800", st="doc",

             f=["* 23. 3. 1800 Jistebnice čp. 119", "× 12. 2. 1828 Jistebnice Barbora Horychová"],

             zam="měšťan a pekař v Jistebnici čp. 156", puvod="Jistebnice",

             r=["jistebnice_krest_josef_mensik_1800", "jistebnice_krest_josef_mensik_1832", "jistebnice_oddani_josef_mensik_1828", "jistebnice_oddani_josef_mensik_1865"],

             note="Měšťan a mistr pekařský v Jistebnici čp. 156, syn řezníka Františka Menšíka (v matrice 1832 zapsán Faustin) a Anny roz. Dvořákové. Narozen 23. 3. 1800 v čp. 119. Oddán 12. 2. 1828 v Jistebnici s Barborou Horychovou (v oddací matrice zapsán ve věku 26 let, bydliště čp. 165)."),

    65: dict(n="Barbora Menšíková", y="* 1801", st="doc",

             f=["* 3. 9. 1801 Jistebnice čp. 136", "× 12. 2. 1828 Jistebnice Josef Menšík"],

             roz="Horychová", puvod="Jistebnice",

             r=["jistebnice_krest_josef_mensik_1832", "jistebnice_oddani_josef_mensik_1828", "jistebnice_oddani_josef_mensik_1865"],

             note="Narozena 3. 9. 1801 v Jistebnici čp. 136. Dcera Františka Horycha, mistra zednického a měšťana v Jistebnici (čp. 136 a 86), a Barbory roz. Dědové. Oddána 12. 2. 1828 v Jistebnici (z čp. 86, věk 26 let) s pekařem Josefem Menšíkem."),

    66: dict(n="Antonín Šmedla", y="", st="doc",

             f=["× Františka Šebelová"],

             zam="punčochář, později kostelník v Jistebnici čp. 48 / 73", puvod="Jistebnice",

             r=["jistebnice_krest_marie_smedlova_1835", "jistebnice_oddani_josef_mensik_1865"],

             note="Punčochář a později kostelník v Jistebnici, syn Antonína Šmedly, punčocháře z Jistebnice, a Anny roz. Kostkové."),

    67: dict(n="Františka Šmedlová", y="", st="doc",

             f=["× Antonín Šmedla"],

             roz="Šebelová", puvod="Vlasenice",

             r=["jistebnice_krest_marie_smedlova_1835", "jistebnice_oddani_josef_mensik_1865"],

             note="Dcera Václava Šebeleho, správčího ve Vlasenicích, a jeho choti Apolonie."),

    68: dict(n="František Jirkovský", y="1826–1881", st="doc",

             f=["* 17. 2. 1826 Kutná Hora (Čech čp. 43)", "× 15. 2. 1852 Praha (sv. František) Aloisie Franzová", "† 29. 4. 1881 Praha"],

             zam="hrnčířský tovaryš a kamnář v Praze", puvod="Kutná Hora (předměstí Čech čp. 43); domovská obec Zichov", bydl="Praha I čp. 783 / čp. 12",

             r=["kutna_hora_krest_frantisek_jirkovsky_1826", "praha_prihlaska_vaclav_jirkovsky_1850", "sv_frantisek_oddani_frantisek_jirkovsky_1852", "hastal_krest_alois_jirkovsky_1859", "praha_prihlaska_frantisek_jirkovsky_1860", "tyn_oddani_alois_jirkovsky_1885", "tyn_krest_pavlina_jirkovska_1882"],

             note="Hrnčířský tovaryš v Praze, narozený 17. 2. 1826 v Kutné Hoře (předměstí Čech čp. 43), domovskou příslušností do Zichova (Žichova u Kdyně, okres Domažlice). Syn Václava Jirkovského (* 20. 11. 1787 Zichov) a Anny roz. Tomašíkové. Oddán 15. 2. 1852 u sv. Františka v Praze s Aloisií Franzovou. Zemřel 29. 4. 1881 (připsáno na pražské policejní přihlášce)."),

    69: dict(n="Aloisie Jirkovská", y="* 28. 12. 1825", st="doc",

             f=["* 28. 12. 1825 Praha", "× 15. 2. 1852 Praha (sv. František) František Jirkovský"],

             roz="Franzová", puvod="Praha", bydl="Praha I čp. 783 / čp. 12",

             r=["sv_frantisek_oddani_frantisek_jirkovsky_1852", "hastal_krest_alois_jirkovsky_1859", "praha_prihlaska_frantisek_jirkovsky_1860", "tyn_oddani_alois_jirkovsky_1885", "tyn_krest_pavlina_jirkovska_1882"],

             note="Manželka hrnčířského tovaryše Františka Jirkovského v Praze, narozená 28. 12. 1825 v Praze jako nemanželská dcera Barbory Franzové, pradleny a ošetřovatelky původem ze Smíchova (na pražské policejní přihlášce z r. 1860 zapsána příjmením Kaukal). Oddána 15. 2. 1852 u sv. Františka. Matka kamnáře Aloise Jirkovského."),

    70: dict(n="František Tichý", y="1819–před 1882", st="doc",

             f=["* 19. 11. 1819 Březnice (Předměstí čp. 8)", "× 7. 5. 1849 Praha (sv. Haštal) Anna Svobodová", "† před 2. 11. 1882"],

             zam="mistr krejčovský v Praze čp. 501-II", puvod="Březnice (Předměstí čp. 8)", bydl="Praha Nové Město čp. 501-II / 556-II / 382-II",

             r=["breznice_krest_frantisek_tichy_1819", "apolinar_krest_aloisie_ticha_1858", "praha_prihlaska_frantisek_tichy_1860", "tyn_oddani_alois_jirkovsky_1885", "tyn_krest_pavlina_jirkovska_1882", "tyn_oddani_frantisek_mensik_1902"],

             note="Mistr krejčovský v Praze na Novém Městě (čp. 501-II, 556-II, 351-II, 391-II, 379-II, 382-II), narozený 19. 11. 1819 v Březnici (Předměstí čp. 8). Syn Josefa Tichého a Anny roz. Šatrové (Šatavové) z Koupě. Dne 7. 5. 1849 se v Praze u sv. Haštala oženil s Annou roz. Svobodovou (* 1830 Praha); otec šesti dětí (Anna 1850, Václav 1853, Josef 1854, František 1857, Aloisie 1858, Antonín 1860). K listopadu 1882 již zemřelý."),

    71: dict(n="Anna Tichá", y="1830–před 1882", st="doc",

             f=["* 1830 Praha", "× 7. 5. 1849 Praha (sv. Haštal) František Tichý", "† před 2. 11. 1882"],

             roz="Svobodová", puvod="Praha", bydl="Praha Nové Město čp. 501-II / 556-II",

             r=["apolinar_krest_aloisie_ticha_1858", "praha_prihlaska_frantisek_tichy_1860", "tyn_oddani_alois_jirkovsky_1885", "tyn_krest_pavlina_jirkovska_1882"],

             note="Manželka mistra krejčího Františka Tichého v Praze, rozená Svobodová (* 1830 Praha). Dcera Václava Svobody, policejního komisionáře v Praze čp. 501-II, a Anny roz. Schneiderové. Dne 7. 5. 1849 se v Praze u sv. Haštala provdala za Františka Tichého. K listopadu 1882 již zemřelá."),
    72: dict(n="Josef Pivnička", y="* 17. 3. 1790 – † 14. 12. 1864", st="doc",
             otec=144, matka=145,
             f=["* 17. 3. 1790 Čechtice čp. 57 (dvojče Josefy)", "soused a mistr provaznický v Čechticích čp. 39", "× 18. 2. 1829 Čechtice (Josefa Boháčková)", "† 14. 12. 1864 Čechtice čp. 39"],
             zam="soused a provazník v Čechticích", puvod="Čechtice čp. 57", bydl="Čechtice čp. 39",
             r=["cechtice_krest_josef_pivnicka_1790", "cechtice_oddani_josef_pivnicka_1829", "cechtice_krest_josef_pivnicka_1844", "cechtice_umrti_josef_pivnicka_1864", "jilji_oddani_josef_pivnicka_1869", "stepan_krest_jan_pivnicka_1872"],
             note="Soused a mistr provaznický v Čechticích čp. 39. Pokřtěn 17. 3. 1790 v Čechticích čp. 57 jako dvojče (sestra Josefa), syn mistra provaznického Václava Pivničky a Terezie roz. Boháčkové. Dne 18. 2. 1829 se v Čechticích oženil s Josefou roz. Boháčkovou z čp. 10. Otec pražského mistra krejčího Josefa Pivničky (* 1844). Zemřel 14. 12. 1864 v Čechticích čp. 39 (v matrice udaný věk 76 let)."),
    73: dict(n="Josefa Pivničková", y="* 23. 3. 1805", st="doc",
             otec=146, matka=147,
             f=["* 23. 3. 1805 Čechtice čp. 10", "× 18. 2. 1829 Čechtice (Josef Pivnička)"],
             roz="Boháčková", puvod="Čechtice čp. 10", bydl="Čechtice čp. 39",
             r=["cechtice_krest_josefa_bohackova_1805", "cechtice_oddani_josef_pivnicka_1829", "cechtice_krest_josef_pivnicka_1844", "jilji_oddani_josef_pivnicka_1869", "stepan_krest_jan_pivnicka_1872"],
             note="Manželka čechtického souseda a provazníka Josefa Pivničky (sňatek 18. 2. 1829 v Čechticích) a matka pražského krejčího Josefa Pivničky (* 1844). Narozena 23. 3. 1805 v Čechticích čp. 10 jako dcera měšťana Jakuba Boháčka a Kateřiny roz. Žebráčkové z Křivsoudova. V matrice oddaných z r. 1869 i v křestním zápisu syna 1844 psána Josefa roz. Boháčková; v pražské matrice narozených z r. 1872 omylem zapsána jako Barbora roz. Boháčková."),
    74: dict(n="Antonín Grubner", y="28. 6. 1810 – 23. 2. 1861", st="doc",
             otec=148, matka=149,
             f=["* 28. 6. 1810 Vižina čp. 77", "× 6. 2. 1837 Dobříš (Barbora Klaudyová)", "† 23. 2. 1861 Dobříš čp. 65 (51 let, zápal plic)"],
             zam="mistr krejčovský v Dobříši", puvod="Vižina čp. 77 (panství Osov)", bydl="Dobříš čp. 68, 53 a 65",
             r=["osov_krest_antonin_grubner_1810", "dobris_oddani_antonin_grubner_barbora_floridova_1837", "dobris_krest_antonie_grubnerova_1843", "jilji_oddani_josef_pivnicka_1869", "stepan_krest_jan_pivnicka_1872", "dobris_umrti_antonin_grubner_1861"],
             note="Mistr krejčovský v Dobříši. Narozen a pokřtěn 28. 6. 1810 ve Vižině čp. 77 na osovském panství jako syn šenkýře Františka Grubnera a Anny roz. Bergerové (křestní list si vyzvedl 10. 1. 1837 před svatbou). Dne 6. 2. 1837 oddán v Dobříši s Barborou Klaudyovou. Otec Antonie Pivničkové roz. Grubnerové (* 1843). Zemřel náhle 23. 2. 1861 v Dobříši čp. 65 ve věku 51 let na zápal plic."),
    75: dict(n="Barbora Grubnerová", y="6. 9. 1815 – 23. 11. 1893", st="doc",
             otec=150, matka=151,
             f=["* 6. 9. 1815 Dobříš čp. 53", "× 6. 2. 1837 Dobříš (Antonín Grubner)", "† 23. 11. 1893 Dobříš čp. 60 (79 let, tuberkulóza plic)"],
             roz="Klaudyová", puvod="Dobříš čp. 53", bydl="Dobříš čp. 53, 68 a 60",
             r=["dobris_krest_barbora_klaudyova_1815", "dobris_oddani_antonin_grubner_barbora_floridova_1837", "dobris_krest_antonie_grubnerova_1843", "jilji_oddani_josef_pivnicka_1869", "stepan_krest_jan_pivnicka_1872", "dobris_umrti_barbora_grubnerova_1893"],
             note="Manželka dobříšského mistra krejčovského Antonína Grubnera a matka Antonie Pivničkové roz. Grubnerové (* 1843). Narozena a pokřtěna 6. 9. 1815 v Dobříši čp. 53 jako dcera měšťana Antonína Klaudy a Evy roz. Patraškové z Druhlic čp. 50. Dne 6. 2. 1837 oddána v Dobříši. V pražských matrikách bylo její rodné příjmení Klaudy zkomoleno na Filoridová. Zemřela jako vdova 23. 11. 1893 v Dobříši čp. 60 ve věku 79 let na chronickou tuberkulózu a zánět plic."),
    76: dict(n="Josef Tomíček", y="* 14. 7. 1824 – † 8. 11. 1868", st="doc",
             otec=152, matka=153,
             f=["* 14. 7. 1824 Poniklá čp. 117", "diurnista v Kolíně, c. k. kancelista v Kouřimi", "× 19. 8. 1850 Kolín (Karolina Harrerová)", "† 8. 11. 1868 Kouřim čp. 117"],
             zam="diurnista podkrajského úřadu v Kolíně, posléze c. k. kancelista v Kouřimi", bydl="Kouřim čp. 117, dříve Kolín a Poniklá", puvod="Poniklá čp. 117",
             r=["ponikla_krest_josef_tomicek_1824", "kolin_oddani_josef_tomicek_1850", "kolin_krest_antonin_tomicek_1853", "kourim_umrti_josef_tomicek_1868", "minice_oddani_antonin_tomicek_1880", "warta_krest_emma_tomickova_1886"],
             note="Pradědeček MUDr. Ludmily Menšíkové. Narozen a pokřtěn 14. 7. 1824 v Poniklé čp. 117 v Krkonoších jako manželský syn pekaře Michala Tomíčka a Anny roz. Skalské (dříve uváděn cca 1822; křestní list mu byl vydán 22. 8. 1849 před sňatkem). Působil jako diurnista při c. k. podkrajském úřadě v Kolíně a posléze jako c. k. kancelista při okresním soudu v Kouřimi čp. 117. Dne 19. 8. 1850 se v Kolíně oženil s Karolínou roz. Harrerovou z Kolína čp. 122. Otec železničního přednosty Antonína Tomíčka (* 1853 Kolín). Zemřel 8. 11. 1868 v Kouřimi čp. 117 na ochromení plic (v úmrtní matrice udáno 47 let, skutečný věk 44 let)."),
    77: dict(n="Karolina Tomíčková", y="* 16. 5. 1823 – ?", st="doc",
             f=["* 16. 5. 1823 Kolín čp. 122", "dcera městského radního Josefa Harrera a Johany roz. Schreberové", "× 19. 8. 1850 Kolín (Josef Tomíček)"],
             roz="Harrerová", bydl="Kouřim, dříve Kolín čp. 122", puvod="Kolín čp. 122",
             r=["kolin_krest_karolina_harrerova_1823", "kolin_oddani_josef_tomicek_1850", "kolin_krest_antonin_tomicek_1853", "minice_oddani_antonin_tomicek_1880", "warta_krest_emma_tomickova_1886"],
             note="Prababička MUDr. Ludmily Menšíkové. Narozena 16. 5. 1823 v Kolíně čp. 122 jako manželská dcera městského radního Josefa Harrera a Johany roz. Schreberové (jejíž matka Klára pocházela z Feldkirchu ve Vorarlbergu). Dne 19. 8. 1850 se v Kolíně provdala za c. k. úředníka Josefa Tomíčka z Poniklé. Matka železničního přednosty Antonína Tomíčka (* 1853 Kolín)."),
    78: dict(n="Josef Halík", y="17. 5. 1832 – 30. 4. 1899", st="doc",
             otec=156, matka=157,
             f=["* 17. 5. 1832 (dle úmrt. matriky)", "gruntovník v Holubicích, posléze pokladník cukrovaru v Kralupech / Lobči čp. 63 a 60", "× 12. 6. 1855 Minice (Marie Procházková, 2. sňatek)", "× 13. 1. 1852 Kozinec čp. 5 (Alžběta Bencová, † 5. 4. 1854, 1. sňatek)", "† 30. 4. 1899 Lobeč čp. 60 (67 let, marasmus)"],
             zam="gruntovník v Holubicích, pokladník cukrovaru v Kralupech", bydl="Lobeč čp. 63 a 60, dříve Holubice čp. 3 a 63", puvod="Holubice čp. 3",
             r=["minice_oddani_josef_halik_1852", "minice_umrti_alzbeta_halikova_1854", "minice_oddani_josef_halik_1855", "minice_krest_anna_halikova_1857", "minice_oddani_antonin_tomicek_1880", "warta_krest_emma_tomickova_1886", "kralupy_umrti_josef_halik_1899"],
             note="Pradědeček MUDr. Ludmily Menšíkové. Narozen 17. 5. 1832 (dle úmrtní matriky; manželský syn gruntovníka Josefa Halíka st. z Holubic čp. 3 a Anny roz. Zárubové z Dřevčic/Třebusic). Dne 13. 1. 1852 se jako 20letý v Kozinci čp. 5 oženil s 19letou Alžbětou Bencovou, dcerou gruntovníka Tomáše Bence; ke sňatku připojil vlastnoruční souhlas jeho otec Josef Halík st. Po předčasné smrti první manželky (zemřela 5. 4. 1854 v Holubicích čp. 3 ve věku 20 let na souchotiny) se dne 12. 6. 1855 v chrámu Páně v Minicích oženil podruhé s Marií roz. Procházkovou z Holubic čp. 4. Později působil jako úředník a pokladník parního cukrovaru v Kralupech / Lobči čp. 63. Otec Anny Tomíčkové roz. Halíkové. Dne 29. 1. 1880 v Minicích osobně podepsal svolení ke sňatku své dcery Anny s Antonínem Tomíčkem. Zemřel jako vdovec 30. 4. 1899 v Lobči čp. 60 ve věku 67 let na sešlost věkem (marasmus) a byl pohřben 2. 5. 1899 do hrobky č. 2 v Kralupech nad Vltavou."),
    79: dict(n="Marie Halíková", y="23. 9. 1833 – před 30. 4. 1899", st="doc",
             otec=158, matka=159,
             f=["* 23. 9. 1833 Holubice čp. 4", "× 12. 6. 1855 Minice (Josef Halík)", "† před 30. 4. 1899"],
             roz="Procházková", bydl="Lobeč čp. 63, dříve Holubice čp. 4", puvod="Holubice čp. 4 (u Kralup nad Vltavou)",
             r=["minice_krest_marie_prochazkova_1833", "minice_oddani_josef_halik_1855", "minice_krest_anna_halikova_1857", "minice_oddani_antonin_tomicek_1880", "warta_krest_emma_tomickova_1886", "kralupy_umrti_josef_halik_1899"],
             note="Prababička MUDr. Ludmily Menšíkové. Narozena 23. 9. 1833 v 5 hodin ráno v Holubicích čp. 4 (pokřtěna téhož dne kaplanem P. Janem Němcem, bába Magdalena Müllerová z Holubic) jako manželská dcera sedláka Václava Procházky z Holubic čp. 4 a Barbory roz. Šárové. V záhlaví křestní matriky je přípis 'Dne 15. října 1853 vydán křestní list k oddavkám'. Dne 12. 6. 1855 byla v Minicích oddána s Josefem Halíkem z Holubic čp. 3; ke sňatku tehdy 22leté nevěsty připojil vlastnoruční souhlas její otec Václav Procházka. Matka Anny Tomíčkové roz. Halíkové. Zemřela před 30. 4. 1899 (v úmrtním zápise manžela Josefa Halíka uveden jako vdovec po † Marii roz. Procházkové)."),

    84: dict(n="otec neuveden", y="", st="unk",

             f=[], r=["zleby_krest_jan_jarolim_1863"], note="Jan Jarolím (* 1863) byl nemanželským synem Barbory Jarolímové; otec v křestní matrice Žlebů neuveden (kolonka otce prázdná)."),

    85: dict(n="Barbora Jarolímová", y="† před 1888", st="doc",

             f=["† před 29. 5. 1888", "dcera obuvníka Josefa Jarolíma a Kateřiny Táborské"],

             bydl="Žleby čp. 126",

             r=["krupa_oddani_jan_jarolim_1888", "zleby_krest_jan_jarolim_1863", "zleby_krest_emilie_jarolimova_1899"],

             note="Doložena v křestních zápisech syna Jana i vnučky Emilie ve Žlebech; v oddacím zápise syna Jana (1888) uvedena jako již zesnulá."),

    86: dict(n="Jan Havel", y="21. 5. 1814 – 20. 6. 1887", st="doc",
             f=["* 21. 5. 1814 Dolní Krupá čp. 42", "× cca 1854 Anna Jeřábková", "† 20. 6. 1887 Dolní Krupá čp. 42 (vdovec, sešlost věkem)", "syn Martina Havla a Magdaleny Dolanské"],
             zam="mistr krejčovský, muzikant a půldomkář", bydl="Dolní Krupá čp. 42", puvod="Dolní Krupá čp. 42",
             r=["krupa_krest_jan_havel_1814", "krupa_krest_antonie_havlova_1857", "krupa_umrti_jan_havel_1887", "krupa_oddani_jan_jarolim_1888", "zleby_krest_emilie_jarolimova_1899"],
             note="Pokřtěn 21. 5. 1814 v Dolní Krupé čp. 42 (21. 1. 1837 si vyžádal křestní list ke sňatku). Mistr krejčovský, muzikant a půldomkář v Dolní Krupé čp. 42. Syn krejčího Martina Havla z Dolní Krupé čp. 42 a Magdaleny roz. Dolanské z čp. 22. Zemřel jako vdovec 20. 6. 1887 v Dolní Krupé čp. 42 (v matrice udáno 76 let, skutečný věk 73 let) na sešlost věkem."),

    87: dict(n="Anna Jeřábková", y="* cca 1821 – † 9. 3. 1886", st="doc",
             otec=174, matka=175,
             f=["* cca 1821 Čachotín", "× Jan Havel (cca 1854)", "† 9. 3. 1886 Dolní Krupá čp. 42 (65 let, sešlost věkem)", "dcera učitele Ignáce Jeřábka a Josefy Hoffmannové"],
             bydl="Dolní Krupá čp. 42, dříve Čachotín čp. 15", puvod="Čachotín",
             r=["krupa_krest_antonie_havlova_1857", "krupa_umrti_anna_havlova_1886", "krupa_oddani_jan_jarolim_1888", "zleby_krest_emilie_jarolimova_1899"],
             note="Dcera učitele Ignáce Jeřábka a Josefy roz. Hoffmannové z Frauenthalu (Pohledu) čp. 5. Narodila se kolem roku 1821 v Čachotíně; kolem roku 1854 se provdala za krejčího Jana Havla z Dolní Krupé čp. 42. Zemřela 9. 3. 1886 v Dolní Krupé čp. 42 ve věku 65 let (v manželství 32 let) na sešlost věkem."),

    88: dict(n="Jan Holánek", y="1820–1885", st="doc",
             f=["* 18. 6. 1820 Staré Ransko čp. 45", "× 27. 6. 1845 Staré Ransko čp. 53 (Johanna Hlaváčková)",
                "syn mistra kovářského Josefa Holánka a Barbory Slámové", "† 2. 3. 1885 Staré Ransko čp. 43 (65 let)"],
             zam="zámečník a domkař", bydl="Staré Ransko čp. 53 a čp. 43",
             r=["ransko_krest_jan_holanek_1820", "ransko_oddani_jan_holanek_1845", "ransko_krest_frantisek_holanek_1854", "ransko_umrti_jan_holanek_1885"],
             note="Zámečník a domkař ve Starém Ransku čp. 53 a čp. 43. Narození doloženo v matrice SOA Zámrsk sign. 8327, sn. 47 (* 18. 6. 1820 Staré Ransko čp. 45, syn kovářského mistra Josefa Holánka a Barbory dcery tesařského mistra Jana Slámy z čp. 33 a Alžběty roz. Dymáčkové). Dne 27. 6. 1845 se jako 25letý tovaryš zámečnický oženil s Johannou Hlaváčkovou z čp. 49 (sign. 8327, pag. 166–167, sn. 87). Zemřel 2. 3. 1885 ve Starém Ransku čp. 43 ve věku 65 let na souchotě (sign. 8327, sn. 160, pag. 312)."),

    89: dict(n="Johanna Hlaváčková", y="* cca 1821 – ?", st="doc",
             f=["* cca 1821 (dle přípisu u sňatku 8. 5. 1821 Krucemburk)", "× 27. 6. 1845 Staré Ransko čp. 53 (Jan Holánek)", "dcera zámečníka/uhlíře Vojtěcha Hlaváčka a Barbory Heislerové"],
             bydl="Staré Ransko čp. 49 a čp. 53",
             r=["ransko_oddani_jan_holanek_1845", "ransko_krest_frantisek_holanek_1854", "ransko_krest_vojtech_hlavacek_1837"],
             note="Doložena sňatkem s Janem Holánkem (27. 6. 1845, 24 let, tužkou přípis nar. 8. 5. 1821 v Krucemburku; sign. 8327, pag. 166–167, sn. 87) i v křestní matrice syna Františka (* 1854, sign. 711, sn. 188). Manželská dcera zámečnického mistra a uhlíře Vojtěcha Hlaváčka ze Starého Ranska čp. 49 a Barbory, dcery Josefa Heislera (Haislera), šafáře v Kamýku na panství bystřickém."),

    90: dict(n="Matěj Šíma", y="cca 1814 – 21. 4. 1892", st="doc",
             f=["× 31. 1. 1837 Staré Ransko Františka Benová (22 let)", "† 21. 4. 1892 Staré Ransko čp. 13 (78 let, vdovec)"],
             zam="havíř a kovolijec", bydl="Staré Ransko čp. 20, čp. 41, čp. 46 a čp. 13",
             r=["ransko_oddani_matej_sima_1837", "ransko_krest_jan_sima_1837", "ransko_krest_julie_simova_1854", "ransko_umrti_matej_sima_1892"],
             note="Havíř a kovolijec v raneckých hutích a železárnách (v jeho úmrtním zápise zapsán jako 'bývalý horolezec' – dobový výraz pro rudokopa/havíře, odkud pochází i rodinná tradice). Dne 31. 1. 1837 se ve svých 22 letech (* cca 1815) oženil na Ransku čp. 20 s Františkou Benovou. Manželský syn panského drába † Tomáše Šímy z Ranska čp. 1 a Marie Anny rozené Halíkové z Volešné čp. 25. Zemřel jako vdovec 21. 4. 1892 ve Starém Ransku čp. 13 ve věku 78 let na sešlost věkem (sign. 8327, sn. 164, pag. 319)."),

    91: dict(n="Františka Benová", y="cca 1810 – 14. 5. 1875", st="doc",
             f=["× 31. 1. 1837 Staré Ransko Matěj Šíma (26 let)", "† 14. 5. 1875 Staré Ransko čp. 55 (65 let)"], bydl="Staré Ransko čp. 41 a čp. 55",
             r=["ransko_oddani_matej_sima_1837", "ransko_krest_jan_sima_1837", "ransko_krest_julie_simova_1854", "ransko_umrti_frantiska_simova_1875"],
             note="Doložena v oddacím zápisu (31. 1. 1837, 26 let, * cca 1811), v křestní matrice dětí Jana (* 1837) a Julie (* 1854) i v úmrtní matrice Starého Ranska (14. 5. 1875 čp. 55, 65 let, na vodnatelnost, sign. 8327, sn. 156, pag. 303). Manželská dcera Františka Bena, mistra hamernického ze Starého Ranska čp. 41, a Karoliny rozené Králíčkové z Jindřichova Hradce."),

    92: dict(n="Václav Henzl", y="6. 8. 1844 – před 3. 5. 1907", st="doc",
             f=["* 6. 8. 1844 Hluboká čp. 15 (pokřtěn 7. 8. 1844)", "× Marie Procházková", "† před 3. 5. 1907 (manželka zemřela jako vdova)"],
             zam="čtvrtník v Hluboké čp. 15", bydl="Hluboká čp. 15", puvod="Hluboká čp. 15",
             r=["hluboka_krest_vaclav_henzl_1844", "hluboka_krest_franz_henzl_1872", "hluboka_umrti_marie_henzlova_1907"],
             note="Prapradědeček Jana Menšíka, čtvrtník na usedlosti čp. 15 v Hluboké. Narodil se 6. 8. 1844 v Hluboké čp. 15 jako manželský syn půlláníka Jana Henzla z Hluboké čp. 15 a Anny roz. Novákové z Chlumětína. Křest doložen primárním zápisem v matrice Hluboká sign. 6030. Zemřel před 3. 5. 1907 (v úmrtním zápisu manželky Marie je uveden již jako zemřelý)."),

    93: dict(n="Marie Procházková", y="4. 12. 1846 – 3. 5. 1907", st="doc",
             otec=186, matka=187,
             f=["* 4. 12. 1846 Hluboká čp. 7", "× Václav Henzl",
                "dcera Františka Procházky a Františky roz. Křesťanové",
                "† 3. 5. 1907 Hluboká čp. 38 (zánět plic, 60 let)"],
             roz="Procházková", bydl="Hluboká čp. 15 a čp. 38", puvod="Hluboká čp. 7",
             r=["hluboka_krest_marie_prochazkova_1846", "hluboka_krest_franz_henzl_1872", "hluboka_umrti_marie_henzlova_1907"],
             note="Praprababička Jana Menšíka. Narodila se 4. 12. 1846 v Hluboké čp. 7 (pokřtěna téhož dne kaplanem Josefem Ryllem; v matrice původně zapsán listopad a pod tím opraveno na prosinec) jako manželská dcera sedláka Františka Procházky a Františky roz. Křesťanové. Manželka čtvrtníka Václava Henzla z čp. 15 a matka hostinského Franze Henzla (* 1872), u něhož v čp. 38 zemřela jako vdova 3. 5. 1907 na zánět plic (pohřbena 5. 5. 1907)."),

    94: dict(n="Jan Pospíchal", y="* 23. 6. 1847 – ?", st="doc",
             otec=188, matka=189,
             f=["* 23. 6. 1847 Chlum čp. 35", "tesař v Chlumu čp. 35",
                "záložník c. k. 21. pěšího pluku barona Reischacha",
                "× 4. 2. 1876 Krucemburk / Chlum (Františka Podroužková)",
                "syn Tomáše Pospíchala, domkaře v Chlumu čp. 35 a Josefy Kasalové z Krucemburku čp. 43"],
             zam="tesař v Chlumu čp. 35, záložník c. k. 21. pěšího pluku", bydl="Chlum čp. 32 a 35", puvod="Chlum čp. 35",
             r=["chlum_krest_jan_pospichal_1847", "chlum_krest_aloisie_pospichalova_1875", "chlum_oddani_jan_pospichal_1876"],
             note="Prapradědeček Jana Menšíka. Narozen 23. 6. 1847 v Chlumu čp. 35 a pokřtěn 24. 6. kaplanem Josefem Ryllem. Tesař v Chlumu čp. 35 a vojenský záložník c. k. 21. pěšího pluku (K.u.k. Infanterie-Regiment Graf von Reischach Nr. 21). Manželský syn Tomáše Pospíchala, domkaře v Chlumu čp. 35 a Josefy roz. Kasalové z Krucemburku čp. 43. Dne 4. 2. 1876 uzavřel ve věku 28 let v Krucemburku sňatek s dvacetiletou Františkou Podroužkovou z Chlumu čp. 31, čímž legitimoval dceru Aloisii (* 8. 1. 1875)."),
    95: dict(n="Františka Pospíchalová", y="* 1854 – ?", st="doc",
             f=["* 20. 4. 1854 Chlum čp. 120 (po sňatku rodičů čp. 31)", "× 4. 2. 1876 Krucemburk / Chlum (Jan Pospíchal)"],
             roz="Podroužková", bydl="Chlum čp. 31", puvod="Chlum čp. 31",
             r=["chlum_krest_frantiska_podrouzkova_1854", "chlum_oddani_jan_pospichal_1876", "chlum_krest_aloisie_pospichalova_1875"],
             note="Praprababička Jana Menšíka. Narozena 20. 4. 1854 v Chlumu (pokřtěna 21. 4. 1854), dcera půlláníka Jana Podroužka z Chlumu čp. 31 a Antonie roz. Řehákové z Chlumu čp. 120. Legitimizována následným sňatkem rodičů 16. 1. 1855. Dne 4. 2. 1876 se jako dvacetiletá se souhlasem svého otce provdala za tesaře a záložníka 21. pěšího pluku Jana Pospíchala z Chlumu čp. 35."),



    112: dict(n="Jan Krejsek", y="1796 – po 1867", st="doc",
              f=["* 17. 5. 1796 Blažkov čp. 26", "× 8. 2. 1825 Josefsdorf Anna Procházková", "† po 1867",
                 "křest 23. 5. 1796 pastorem Aaronem Štettinou (evangelický sbor Nové Město na Moravě)",
                 "syn sedláka Václava Krejska st. († 1832 na choleru) a Anny rozené Stehlíkové ze Zvole"],
              zam="sedlák a rolník v Blažkově čp. 26",
              bydl="Blažkov čp. 26", puvod="Blažkov čp. 26",
              r=["blazkov_krest_jan_krejsek_1796", "josefsdorf_oddani_jan_krejsek_1825", "blazkov_oddani_vaclav_krejsek_1867"],
              note="Evangelický sedlák v Blažkově na gruntu čp. 26. Narozen 17. 5. 1796 v Blažkově čp. 26 jako syn sedláka Václava Krejska a Anny roz. Stehlíkové ze Zvole (pokřtěn 23. 5. 1796 pastorem Aaronem Štettinou). Dne 8. února 1825 byl evangelickým pastorem Gedeonem Šlachtou ze sboru ve Veselí oddán s Annou Procházkovou z familiantského Josefsdorfu (Storfu) čp. 5. Otec Václava Krejska a dědeček bystřického mistra kolářského Otakara Krejska."),

    113: dict(n="Anna Krejsková", y="* cca 1800 – po 1867", st="doc",
              f=["* cca 1800–1801 Josefsdorf (Storf) čp. 5", "× 8. 2. 1825 Jan Krejsek", "† po 1867",
                 "dcera Václava Procházky, sedláka v Josefsdorfu a Terezie rozené Zubánkové z Domanínku"],
              roz="Procházková", bydl="Blažkov čp. 26", puvod="Josefsdorf (Storf) čp. 5 (fara Rožná)",
              r=["josefsdorf_oddani_jan_krejsek_1825", "blazkov_oddani_vaclav_krejsek_1867"],
              note="Narozena kolem roku 1800 v Josefsdorfu (Storfu) čp. 5 v rodině sedláka Václava Procházky a Terezie rozené Zubánkové z Domanínku. Dne 8. února 1825 se provdala za Jana Krejska z Blažkova čp. 26."),

    114: dict(n="František Hamřík", y="14. 10. 1827 – po 1877", st="doc",
              f=["* 14. 10. 1827 Blažkov čp. 14", "× 10. 2. 1847 Zvole Anna Falská", "† po 1877",
                 "syn svobodníka Františka Hamříka st. a Terezie rozené Maučkové, dcery mlynáře Václava Maučky ze Zvole čp. 65"],
              zam="svobodník a rolník v Blažkově čp. 14",
              bydl="Blažkov čp. 14", puvod="Blažkov čp. 14",
              r=["blazkov_krest_frantisek_hamrik_1827", "zvole_oddani_frantisek_hamrik_1847", "blazkov_krest_marianna_hamrikova_1849"],
              note="Evangelický svobodník (Freysaß) v Blažkově na rodovém dvoře čp. 14. Narozen 14. 10. 1827 (pokřtěn 15. 10. 1827). Dne 10. února 1847 byl ve Zvoli oddán se sedmnáctiletou Annou Falskou z Blažkova čp. 28 / Zvole čp. 10. Otec Marie Krejskové roz. Hamříkové a dědeček bystřického mistra kolářského Otakara Krejska."),

    115: dict(n="Anna Hamříková", y="* cca 1829 – po 1867", st="doc",
              f=["* cca 1829–1830 Blažkov čp. 28 / Zvole čp. 10", "× 10. 2. 1847 František Hamřík", "† po 1867",
                 "dcera Františka Falského, svobodníka v Blažkově čp. 28 a hostinského ve Zvoli čp. 10, a Kateřiny rozené Mišníčkové"],
              roz="Falská", bydl="Blažkov čp. 14", puvod="Blažkov čp. 28 / Zvole čp. 10",
              r=["zvole_oddani_frantisek_hamrik_1847", "blazkov_krest_marianna_hamrikova_1849"],
              note="Dcera ze starého svobodnického rodu Falských z Blažkova čp. 28 a hostinského ve Zvoli čp. 10 Františka Falského a Kateřiny rozené Mišníčkové. V únoru 1847 se provdala za svobodníka Františka Hamříka do Blažkova čp. 14."),

    120: dict(n="František Černý", y="asi 1829–1. 4. 1884", st="doc",
              f=["* asi 1829", "× 21. 1. 1856 Vlkov čp. 13 Kateřina Michlová", "† 1. 4. 1884 Malé Zboží čp. 15"],
              zam="mistr kovářský v Dobšicích čp. 27 a Malém Zboží čp. 15",
              bydl="Dobšice čp. 27, později Malé Zboží čp. 15", puvod="Dobšice čp. 27",
              r=["vlkov_oddani_frantisek_cerny_1856", "dobsice_krest_jan_cerny_1860", "male_zbozi_umrti_frantisek_cerny_1884", "podebrady_oddani_jan_cerny_1885"],
              note="Mistr kovářský v Dobšicích čp. 27 a v Malém Zboží čp. 15, manželský syn kováře Václava Černého z Dobšic čp. 27 a Anny roz. Šiškové z kovářské usedlosti v Žiželicích čp. 119. Dne 21. 1. 1856 se ve Vlkově čp. 13 oženil se sedmnáctiletou dcerou místního kováře Kateřinou Michlovou. Otec mistra kovářského Jana Černého (* 1860). Zemřel 1. 4. 1884 v Malém Zboží čp. 15 ve věku 54 let na vodnatelnost (27 let v manželství)."),

    121: dict(n="Kateřina Černá", y="21. 3. 1839–29. 9. 1914", st="doc",
              f=["* 21. 3. 1839 Vlkov nad Lesy čp. 11", "× 21. 1. 1856 Vlkov čp. 13 František Černý", "† 29. 9. 1914 Poděbrady čp. 254-III"],
              roz="Michlová", bydl="Vlkov čp. 11 a 13, Dobšice čp. 27, Malé Zboží čp. 15, Poděbrady čp. 254-III", puvod="Vlkov nad Lesy čp. 11",
              r=["vlkov_krest_katerina_michlova_1839", "vlkov_oddani_frantisek_cerny_1856", "dobsice_krest_jan_cerny_1860", "podebrady_oddani_jan_cerny_1885", "podebrady_umrti_katerina_cerna_1914"],
              note="Narodila se 21. 3. 1839 ve Vlkově nad Lesy čp. 11 (pokřtěna 22. 3.; v poděbradském úmrtním zápise z r. 1914 chybně opsáno 29. 4. 1839) jako manželská dcera kováře Josefa Michla a Anny roz. Václava Fialy z Lužce nad Cidlinou čp. 12. Dne 21. 1. 1856 se po vrchnoporučenském svolení provdala za kováře Františka Černého z Dobšic. Matka mistra kovářského Jana Černého (* 1860). Zemřela náhle na mrtvici v Poděbradech čp. 254-III ve věku 75 let a byla pohřbena ve Velkém Zboží."),

    122: dict(n="Václav Hromada", y="31. 8. 1832–3. 9. 1866", st="doc",
              f=["* 31. 8. 1832 Vyšehořovice čp. 22", "× 12. 4. 1853 Chvalovice čp. 21 Anna Kováříková", "† 3. 9. 1866 Chvalovice čp. 21 / Kovanice čp. 10"],
              zam="gruntovník a rolník v Chvalovicích čp. 21 a 4",
              bydl="Chvalovice čp. 21 a 4", puvod="Vyšehořovice čp. 22",
              r=["vysehorovice_krest_vaclav_hromada_1832", "kovanice_oddani_vaclav_hromada_1853", "chvalovice_krest_anna_hromadova_1864", "chvalovice_umrti_vaclav_hromada_1866", "podebrady_oddani_jan_cerny_1885"],
              note="Gruntovník v Chvalovicích čp. 21 a rolník v čp. 4. Narozen 31. 8. 1832 ve Vyšehořovicích čp. 22 (pokřtěn 1. 9. farářem Janem Kinským) jako manželský syn gruntovníka Václava Hromady st. a Alžběty roz. Jirkovské z čp. 25. Dne 12. 4. 1853 se ještě jako nezletilý (20 1/2 let) po vrchnoporučenském svolení soudu v Českém Brodě oženil v Chvalovicích s Annou Kováříkovou a převzal zdejší grunt čp. 21. Otec Anny Černé roz. Hromadové (* 1864). Zemřel na choleru 3. 9. 1866 v Kovanicích čp. 10 (příslušný do Chvalovic čp. 21) ve věku 34 let (v matrice udáno 35 let)."),

    123: dict(n="Anna Hromadová", y="* 1831", st="doc",
              otec=246, matka=247,
              f=["* 1831 Chvalovice čp. 21", "× 12. 4. 1853 Chvalovice čp. 21 Václav Hromada"],
              roz="Kováříková", bydl="Chvalovice čp. 21 a 4", puvod="Chvalovice čp. 21",
              r=["kovanice_oddani_vaclav_hromada_1853", "chvalovice_krest_anna_hromadova_1864", "podebrady_oddani_jan_cerny_1885"],
              note="Manželka gruntovníka Václava Hromady, narozená roku 1831 v Chvalovicích čp. 21 jako dcera hospodáře Josefa Kováříka a Anny roz. Homolové z Chrástu na Českobrodsku. Dne 12. 4. 1853 se provdala za Václava Hromadu za písemného souhlasu otce Josefa Kováříka, který odešel na výminek. Matka Anny Černé roz. Hromadové (* 1864)."),

    124: dict(n="Václav Měšťánek", y="15. 9. 1830 – ?", st="doc",
              f=["* 15. 9. 1830 Pučery čp. 2 (pokřtěn 16. 9. 1830)", "× 4. 10. 1858 Pečky (farnost Nebovidy) Barbora Kosová"],
              zam="tovaryš tesařský v Bojišti čp. 10, záložník c. k. 6. pluku polního dělostřelectva, tkalec",
              bydl="Bojiště čp. 10 (okres Kolín)", puvod="Pučery čp. 2",
              r=["pucery_krest_vaclav_mestanek_1830", "bojiste_oddani_vaclav_mestanek_1858", "bojiste_krest_josef_mestanek_1859", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885"],
              note="Tovaryš tesařský v Bojišti čp. 10 a tkalec. Sloužil u c. k. 6. pluku polního dělostřelectva (Artillerie-Regiment Nr. 6, majitel generálmajor rytíř von Fitz). Narozen 15. 9. 1830 v Pučerech čp. 2 (pokřtěn 16. 9. 1830) jako manželský syn baráčníka/nádeníka Antonína Měšťánka a Barbory roz. Šafáříkové z Pučer (dcery Matěje Šafáříka a Doroty roz. Mašínové). Dne 4. 10. 1858 se v Pečkách po doručení vojenského povolení z Pešti a ohláškách u dělostřelecké jednotky v Uhrách oženil s Barborou Kosovou z Bojiště čp. 10. Otec mistra tesařského Josefa Měšťánka (* 1859)."),

    125: dict(n="Barbora Měšťánková", y="* 1835", st="doc",
              f=["* 27. 11. 1835 Bojiště čp. 10", "× 4. 10. 1858 Pečky (farnost Nebovidy) Václav Měšťánek"],
              roz="Kosová", bydl="Bojiště čp. 10", puvod="Bojiště čp. 10",
              r=["bojiste_krest_barbora_kosova_1835", "bojiste_oddani_vaclav_mestanek_1858", "bojiste_krest_josef_mestanek_1859", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885"],
              note="Narozena 27. 11. 1835 v Bojišti čp. 10 (pokřtěna 28. 11. 1835) jako manželská dcera tovaryše tesařského Václava Kosa a Marie roz. Kollářové z Peček čp. 55. Dne 4. 10. 1858 se v Pečkách provdala za tesaře a dělostřeleckého záložníka Václava Měšťánka. Matka Josefa Měšťánka (* 1859)."),

    127: dict(n="Kateřina Ouzká", y="* 9. 9. 1839 – ?", st="doc",
              otec=254, matka=255,
              f=["* 9. 9. 1839 Končice čp. 12 (legit. 22. 11. 1841)"], bydl="Končice čp. 12 a 14", puvod="Končice čp. 12",
              r=["koncice_krest_katerina_ouzka_1839", "koncice_krest_katerina_ouzka_1862", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885"],
              note="Narozena 9. 9. 1839 v Končicích čp. 12 jako původně nemanželská dcera Jiřího Ouzkého a Barbory roz. Daníčkové z Končic čp. 12, legitimizována jejich následným sňatkem dne 22. 11. 1841. Svobodná matka Kateřiny provdané Měšťánkové (* 1862)."),



    # 7. generace (128–143, 170–175, 242–255)

    128: dict(n="František Menšík", y="* ~1758/1760 – † 6. 4. 1822", st="doc",

              f=["~ 21. 2. 1758 (?) Jistebnice", "× 14. 11. 1785 Jistebnice čp. 119 (Anna Dvořáková)", "† 6. 4. 1822 Jistebnice čp. 165 (62 let, zapálení koliky)"],

              zam="měšťan a řezník v Jistebnici", bydl="Jistebnice čp. 119 a 165", puvod="Jistebnice",

              r=["jistebnice_krest_frantisek_mensik_1758", "jistebnice_oddani_frantisek_mensik_1785", "jistebnice_krest_josef_mensik_1800", "jistebnice_umrti_frantisek_mensik_1822", "jistebnice_krest_josef_mensik_1832", "jistebnice_oddani_josef_mensik_1865"],

              note="Měšťan a řezník v Jistebnici (čp. 119, později čp. 165), otec pekaře Josefa Menšíka. Dne 14. 11. 1785 se v Jistebnici čp. 119 (uveden věk 24 let) oženil s 18letou Annou Dvořákovou; zemřel náhle 6. 4. 1822 v čp. 165 ve věku 62 let na zapálení koliky (pohřben 8. 4. u sv. Michala). Jediným Františkem Menšíkem v jistebnickém indexu narozených 1754–1770 je Franciscus Ferdinandus (~ 21. 2. 1758, syn Josefa Menšíka a Alžběty; rozdíl 2–3 let oproti sňatku a úmrtí). V křtu syna Josefa 1800 zapsán František Menšík (Franz Menssjk), v křtu vnuka Josefa 1832 Faustin, v oddací matrice vnuka 1865 František."),

    129: dict(n="Anna Menšíková", y="* cca 1767 – † 3. 5. 1827", st="doc",

              f=["* cca 1767", "× 14. 11. 1785 Jistebnice čp. 119 (František Menšík)", "† 3. 5. 1827 Jistebnice čp. 165 (vdova, 60 let)"],

              roz="Dvořáková", bydl="Jistebnice čp. 119 a 165", puvod="Jistebnice",

              r=["jistebnice_oddani_frantisek_mensik_1785", "jistebnice_krest_josef_mensik_1800", "jistebnice_umrti_anna_mensikova_1827", "jistebnice_krest_josef_mensik_1832", "jistebnice_oddani_josef_mensik_1865"],

              note="Manželka řezníka Františka Menšíka z Jistebnice (oddáni 14. 11. 1785 v čp. 119, nevěsta 18 let), matka pekaře Josefa Menšíka. Zemřela jako vdova a zdejší sousedka dne 3. 5. 1827 v Jistebnici čp. 165 ve věku 60 let (* cca 1767; v matrice narozených dvě kandidátky: Anna Ludmila * 26. 9. 1765 město Jistebnice a Anna * 7. 12. 1767 Modlíkov)."),

    130: dict(n="František Horych", y="* 31. 7. 1769", st="doc",
              otec=260, matka=261,
              f=["* 31. 7. 1769, ~ 1. 8. 1769 Jistebnice", "× 18. 1. 1791 Jistebnice (Barbora Dědová)"],
              zam="mistr zednický a měšťan v Jistebnici", puvod="Jistebnice",
              r=["jistebnice_krest_frantisek_horych_1769", "jistebnice_oddani_frantisek_horych_1791", "jistebnice_krest_josef_mensik_1800", "jistebnice_oddani_josef_mensik_1828", "jistebnice_krest_josef_mensik_1832", "jistebnice_oddani_josef_mensik_1865"],
              note="Měšťan a mistr zednický v Jistebnici (čp. 136 a čp. 86), syn zednického mistra Jana Horycha a Anny. Narozen 31. 7. 1769 (pokřtěn 1. 8. 1769 jako František Jan v chrámu sv. Michala v Jistebnici). Dne 18. 1. 1791 byl v Jistebnici oddán s Barborou Dědovou. V roce 1800 byl kmotrem při křtu Josefa Menšíka st. (* 1800 čp. 119), který se později v roce 1828 oženil s jeho dcerou Barborou."),

    131: dict(n="Barbora Horychová", y="* 1. 12. 1767", st="doc",
              otec=262, matka=263,
              f=["* 1. 12. 1767, ~ 2. 12. 1767 Jistebnice čp. 136", "× 18. 1. 1791 Jistebnice (František Horych)"],
              roz="Dědová", puvod="Jistebnice čp. 136",
              r=["jistebnice_krest_barbora_dedova_1767", "jistebnice_oddani_frantisek_horych_1791", "jistebnice_oddani_josef_mensik_1828", "jistebnice_krest_josef_mensik_1832", "jistebnice_oddani_josef_mensik_1865"],
              note="Manželka zednického mistra Františka Horycha z Jistebnice, dcera jistebnického měšťana Jana Děda a Terezie. Narozena 1. 12. 1767 (pokřtěna 2. 12. 1767 jako Barbora Anna v Jistebnici). Dne 18. 1. 1791 byla v Jistebnici oddána s Františkem Horychem. Matka Barbory Menšíkové roz. Horychové (* 1801)."),

    132: dict(n="Antonín Šmedla st.", y="* cca 1771", st="doc",

              f=["* cca 1771 Brandýs nad Labem", "× 17. 11. 1793 Jistebnice Anna Kostková"],

              zam="mistr punčochářský v Jistebnici čp. 30", puvod="Brandýs nad Labem",

              r=["jistebnice_oddani_antonin_smedla_1793", "jistebnice_krest_marie_smedlova_1835", "jistebnice_oddani_josef_mensik_1865"],

              note="Mistr punčochářský v Jistebnici, původem z Brandýsa nad Labem, syn zemřelého Josefa Šmedly. Oddán 17. 11. 1793 v Jistebnici s Annou Kostkovou (v matrice zapsán ve věku 22 let). Otec punčocháře a kostelníka Antonína Šmedly ml."),

    133: dict(n="Anna Šmedlová", y="* 8. 3. 1766", st="doc",
              otec=266, matka=267,
              f=["* 8. 3. 1766, ~ 9. 3. 1766 Jistebnice čp. 30", "× 17. 11. 1793 Jistebnice Antonín Šmedla"],
              roz="Kostková", puvod="Jistebnice",
              r=["jistebnice_krest_anna_kostkova_1766", "jistebnice_oddani_antonin_smedla_1793", "jistebnice_krest_marie_smedlova_1835", "jistebnice_oddani_josef_mensik_1865"],
              note="Manželka punčocháře Antonína Šmedly, dcera jistebnického měšťana Jana Kostky a Kateřiny. Narozena 8. 3. 1766 (pokřtěna 9. 3. 1766 jako Anna Marie). Dne 17. 11. 1793 se v Jistebnici čp. 30 provdala za punčocháře Antonína Šmedlu (v oddací matrice zapsán věk 24 let)."),

    134: dict(n="Václav Šebele", y="", st="doc",

              f=["× Apolonie Šebelová"],

              zam="správčí ve Vlasenicích", puvod="Vlasenice",

              r=["jistebnice_krest_marie_smedlova_1835", "jistebnice_oddani_josef_mensik_1865"],

              note="Správčí ve Vlasenicích, otec Františky Šmedlové roz. Šebelové."),

    135: dict(n="Apolonie Šebelová", y="", st="doc",

              f=["× Václav Šebele"],

              puvod="Vlasenice",

              r=["jistebnice_krest_marie_smedlova_1835", "jistebnice_oddani_josef_mensik_1865"],

              note="Manželka správčího Václava Šebeleho ve Vlasenicích."),

    136: dict(n="Václav Jirkovský", y="* 20. 11. 1787", st="doc",
              otec=272, matka=273,
              f=["* 20. 11. 1787 Zichov čp. 8 (fara Koloveč)", "× 17. 5. 1825 Kutná Hora Anna Tomašíková"],
              zam="invalida / patentinvalida (vysloužilý voják) v Kutné Hoře, Čáslavi a Praze", puvod="Zichov čp. 8 (fara Koloveč, okres Domažlice)", bydl="Kutná Hora (Čech čp. 43) / Čáslav / Praha",
              r=["zichov_krest_vaclav_jirkovsky_1787", "kutna_hora_oddani_vaclav_jirkovsky_1825", "kutna_hora_krest_frantisek_jirkovsky_1826", "praha_prihlaska_vaclav_jirkovsky_1850", "sv_frantisek_oddani_frantisek_jirkovsky_1852", "hastal_krest_alois_jirkovsky_1859"],
              note="Narozen 20. 11. 1787 v Zichově (Žichově) čp. 8 ve farnosti Koloveč (okres Domažlice) jako syn domkaře Petra Jirkovského a Zuzany roz. Málkové. Vysloužilý voják (patentinvalida) v Kutné Hoře (předměstí Čech čp. 43), Čáslavi a od r. 1851 v Praze (policejní přihláška uvádí domovský list obce Zichov ze 26. 12. 1850). Oddán 17. 5. 1825 v Kutné Hoře s Annou Tomašíkovou; otec 8 dětí vč. Františka (* 1826)."),

    137: dict(n="Anna Jirkovská", y="29. 10. 1799 – 12. 8. 1855", st="doc",
              otec=274, matka=275,
              f=["* 29. 10. 1799 Čáslav čp. 71", "× 17. 5. 1825 Kutná Hora Václav Jirkovský", "† 12. 8. 1855 Praha"],
              roz="Tomašíková (Tomášová / Pilzová)", puvod="Čáslav čp. 71", bydl="Kutná Hora / Praha",
              r=["caslav_krest_anna_tomasikova_1799", "kutna_hora_oddani_vaclav_jirkovsky_1825", "kutna_hora_krest_frantisek_jirkovsky_1826", "praha_prihlaska_vaclav_jirkovsky_1850", "sv_frantisek_oddani_frantisek_jirkovsky_1852", "hastal_krest_alois_jirkovsky_1859"],
              note="Narozena 29. 10. 1799 v Čáslavi čp. 71 jako dcera Jana Tomáše (Tomašíka) a Barbory roz. Brabcové (v oddacím zápisu z r. 1825 omylem přepsáno tužkou jako „29. VIII. 1798“, tj. 8bris = říjen). Oddána 17. 5. 1825 v Kutné Hoře (26 let) s Václavem Jirkovským. Zemřela 12. 8. 1855 v Praze (zaznamenáno na pražské policejní přihlášce). Matka Františka Jirkovského (* 1826)."),

    139: dict(n="Barbora Franzová", y="", st="doc",
              matka=279,
              f=["ze Smíchova"], zam="pradlena a ošetřovatelka v Praze", puvod="Smíchov", bydl="Praha / Smíchov",
              r=["sv_frantisek_oddani_frantisek_jirkovsky_1852", "hastal_krest_alois_jirkovsky_1859"],
              note="Pradlena a ošetřovatelka v Praze, původem ze Smíchova (dcera Marie roz. Wolitzké ze Smíchova). Svobodná matka Aloisie Jirkovské roz. Franzové (* 1825)."),

    140: dict(n="Josef Tichý", y="* cca 1783", st="doc",
              otec=280,
              f=["* cca 1783 Hudčice čp. 8", "× 24. 11. 1818 Koupě čp. 41 (Anna Šatavová)", "vysloužilý voják, později služebný v Březnici"],
              zam="vysloužilý voják a služebný v Březnici", puvod="Hudčice čp. 8", bydl="Březnice (Předměstí čp. 8)",
              r=["koupe_oddani_josef_tichy_1818", "breznice_krest_frantisek_tichy_1819", "apolinar_krest_aloisie_ticha_1858"],
              note="Vysloužilý voják z Hudčic čp. 8 (syn Vojtěcha Tichého z Hudčic), později služebný a vrchnostenský poddaný v Březnici (Předměstí čp. 8). Dne 24. 11. 1818 se ve věku 35 let v Koupi čp. 41 (farnost Bělčice) oženil s Annou Šatavovou (Šatrovou)."),

    141: dict(n="Anna Tichá", y="* 6. 1. 1789", st="doc",
              otec=282, matka=283,
              f=["~ 6. 1. 1789 Koupě čp. 43", "× 24. 11. 1818 Koupě čp. 41 (Josef Tichý)"],
              roz="Šatavová (Šatrová)", puvod="Koupě čp. 43", bydl="Březnice / Koupě",
              r=["koupe_krest_anna_satavova_1789", "koupe_oddani_josef_tichy_1818", "breznice_krest_frantisek_tichy_1819", "apolinar_krest_aloisie_ticha_1858"],
              note="Pokřtěna 6. 1. 1789 v Koupi čp. 43 (farnost Bělčice) jako Anna Šatavová, dcera Pavla Šatavy a Alžběty roz. Křížkové (v březnickém křtu syna Františka 1819 zkomoleně zapsána jako dcera Havla Šatry a Alžběty Balkové). Dne 24. 11. 1818 oddána v Koupi čp. 41 s Josefem Tichým."),

    142: dict(n="Václav Svoboda", y="", st="doc",

              f=["× Anna Schneiderová"],

              zam="komisionář od policie v Praze", puvod="Praha", bydl="Praha Nové Město čp. 501-II",

              r=["apolinar_krest_aloisie_ticha_1858"],

              note="Komisionář od policie v Praze na Novém Městě čp. 501-II. Otec Anny Tiché roz. Svobodové."),

    143: dict(n="Anna Svobodová", y="", st="doc",
              f=["× Václav Svoboda"],
              roz="Schneiderová", puvod="Praha", bydl="Praha Nové Město čp. 501-II",
              r=["apolinar_krest_aloisie_ticha_1858"],
              note="Manželka pražského policejního komisionáře Václava Svobody, rozená Schneiderová. Matka Anny Tiché roz. Svobodové."),

    144: dict(n="Václav Pivnička", y="cca 1763 – 11. 4. 1832", st="doc",
              f=["* cca 1763 (původem Chorzenitz?)", "mistr provaznický a měšťan v Čechticích čp. 57 a 39", "× 21. 8. 1787 Čechtice (Terezie Boháčková, vd. Bendlerová)", "† 11. 4. 1832 Čechtice čp. 39"],
              zam="mistr provaznický a měšťan v Čechticích", puvod="Chorzenitz? / Čechtice", bydl="Čechtice čp. 57 a 39",
              r=["cechtice_oddani_vaclav_pivnicka_1787", "cechtice_krest_josef_pivnicka_1790", "cechtice_oddani_josef_pivnicka_1829", "cechtice_umrti_vaclav_pivnicka_1832", "cechtice_krest_josef_pivnicka_1844"],
              note="Mistr provaznický a měšťan v Čechticích (čp. 57, později čp. 39). Dne 21. 8. 1787 se v Čechticích (ve věku 24 let, původem zapsán 'von Chorzenitz') oženil s Terezií roz. Boháčkovou, vdovou po Janu Bendlerovi. Zemřel 11. 4. 1832 v Čechticích čp. 39 (v matrice udáno 74 let) na sešlost věkem. Otec Josefa Pivničky (* 1790) a dědeček pražského mistra krejčího Josefa Pivničky (* 1844)."),
    145: dict(n="Terezie Pivničková", y="cca 1760 – 24. 4. 1842", st="doc",
              f=["* cca 1760 (dcera Václava Boháčka)", "× 21. 8. 1787 Čechtice Václav Pivnička (2. sňatek)", "× Jan Bendler (1. sňatek)", "† 24. 4. 1842 Čechtice čp. 38 (vdova, 80 let)"],
              roz="Boháčková", puvod="Čechtice", bydl="Čechtice čp. 57, 39 a 38",
              r=["cechtice_oddani_vaclav_pivnicka_1787", "cechtice_krest_josef_pivnicka_1790", "cechtice_oddani_josef_pivnicka_1829", "cechtice_umrti_terezie_pivnickova_1842", "cechtice_krest_josef_pivnicka_1844"],
              note="Manželka čechtického mistra provaznického Václava Pivničky, matka Josefa Pivničky (* 1790) a babička Josefa Pivničky (* 1844). Rozená Boháčková (dle křestního zápisu syna Václava r. 1797 dcera Václava Boháčka); před sňatkem s Václavem Pivničkou (21. 8. 1787, 27 let) byla vdovou po měšťanu Janu Bendlerovi. Zemřela jako vdova a sousedka 24. 4. 1842 v Čechticích čp. 38 ve věku 80 let na úbytě."),
    146: dict(n="Jakub Boháček", y="21. 7. 1765 – 21. 2. 1828", st="doc",
              otec=292, matka=293,
              f=["* 21. 7. 1765 Čechtice", "měšťan a sklenář v Čechticích čp. 10", "× Anna Kateřina Žebráčková", "† 21. 2. 1828 Čechtice čp. 10 (65 let v matrice)"],
              zam="měšťan a sklenář v Čechticích", puvod="Čechtice", bydl="Čechtice čp. 10",
              r=["cechtice_krest_jakub_bohacek_1765", "cechtice_krest_josefa_bohackova_1805", "cechtice_umrti_jakub_bohacek_1828", "cechtice_oddani_josef_pivnicka_1829", "cechtice_krest_josef_pivnicka_1844"],
              note="Narozen 21. 7. 1765 v Čechticích jako manželský syn Karla Boháčka a jeho manželky Anny (matrika Čechtice 04, pag. 445, sn. 226). Měšťan, soused a mistr sklenářský v Čechticích čp. 10. Manžel Anny Kateřiny roz. Žebráčkové (Žebrákové) z Křivsoudova a otec Josefy Pivničkové roz. Boháčkové (* 1805). Zemřel 21. 2. 1828 v Čechticích čp. 10 (matrika Čechtice 14, pag. 50, sn. 28)."),
    147: dict(n="Anna Kateřina Boháčková", y="", st="doc",
              otec=294, matka=295,
              f=["* Křivsoudov", "× Jakub Boháček"],
              roz="Žebráčková", puvod="Křivsoudov", bydl="Čechtice čp. 10",
              r=["cechtice_krest_josefa_bohackova_1805", "cechtice_krest_josef_pivnicka_1844"],
              note="Pocházela z Křivsoudova jako dcera Jana Žebráčka (č. 294) a Barbory roz. Jelenkové (č. 295). Manželka čechtického souseda Jakuba Boháčka z čp. 10 a matka Josefy Pivničkové roz. Boháčkové (č. 73)."),
    148: dict(n="František Grubner", y="* cca 1769 – † 23. 8. 1826", st="doc",
              otec=296,
              f=["* kolem 1769", "× 22. 11. 1802 Anna Bergerová (Vižina)", "hospodský/šenkýř ve Vižině čp. 77 a ve Skřiplu čp. 11 (panství Osov)", "syn Tomáše Grubnera", "† 23. 8. 1826 Skřipel čp. 11 (57 let, zánět střev)"],
              zam="šenkýř ve Vižině a ve Skřiplu", puvod="Vižina čp. 17 a 77 (panství Osov)", bydl="Vižina čp. 77 / Skřipel čp. 11",
              r=["osov_oddani_frantisek_grubner_1802", "osov_krest_antonin_grubner_1810", "skripel_umrti_frantisek_grubner_1826", "dobris_oddani_antonin_grubner_barbora_floridova_1837", "dobris_krest_antonie_grubnerova_1843"],
              note="Šenkýř a hospodský ve Vižině čp. 77 a později ve Skřiplu čp. 11 na panství Osov, syn Tomáše Grubnera z Vižiny. Dne 22. 11. 1802 se ve věku 33 let ve Vižině čp. 17 oženil s Annou roz. Bergerovou ze Skřiplu; otec dobříšského mistra krejčovského Antonína Grubnera (č. 74). Zemřel 23. 8. 1826 ve Skřiplu čp. 11 ve věku 57 let na zánět střev."),
    149: dict(n="Anna Grubnerová", y="28. 10. 1772 – 1. 10. 1835", st="doc",
              otec=298, matka=299,
              f=["* 28. 10. 1772 Skřipel čp. 11 (pokřtěna jako Frager/Berger)", "× 22. 11. 1802 František Grubner (Vižina)", "dcera šenkýře a rychtáře Jana Bergera a Anny", "† 1. 10. 1835 Skřipel čp. 11 (udáno 65 let, slabost)"],
              roz="Bergerová", puvod="Skřipel / Vižina (panství Osov)", bydl="Vižina čp. 77 / Skřipel čp. 11",
              r=["osov_krest_anna_bergerova_1772", "osov_oddani_frantisek_grubner_1802", "osov_krest_antonin_grubner_1810", "skripel_umrti_anna_grubnerova_1835", "dobris_oddani_antonin_grubner_barbora_floridova_1837", "dobris_krest_antonie_grubnerova_1843"],
              note="Pokřtěna 28. 10. 1772 ve Skřiplu čp. 11 (fara Osov, Osov 06, pag. 5, sn. 4; příjmení otce psáno Frager, v indexu Berger), dcera šenkýře Jana Bergera a Anny. Věk při úmrtí r. 1835 (65 let) odpovídá narození 1772 (při sňatku 1802 udáno 20 let). Dne 22. 11. 1802 se ve Vižině provdala za Františka Grubnera; matka mistra krejčího Antonína Grubnera (č. 74). Zemřela 1. 10. 1835 jako šenkýřka ve Skřiplu čp. 11."),
    150: dict(n="Antonín Klaudy", y="* 13. 6. 1759 – † 1. 11. 1834", st="doc",
              otec=300, matka=301,
              f=["* 13. 6. 1759 Dobříš (pokřtěn 14. 6. 1759)", "měšťan, tabáčník a tesař v Dobříši čp. 53", "× 29. 5. 1798 Druhlice Eva Patrašková (2. sňatek, jako vdovec)", "× Barbora († 17. 2. 1798 Dobříš čp. 53, 35 let, 1. sňatek)", "† 1. 11. 1834 Dobříš čp. 53 (76 let, záducha)"],
              zam="měšťan, tabáčník a tesař v Dobříši", puvod="Dobříš čp. 53", bydl="Dobříš čp. 53",
              r=["dobris_krest_antonin_klaudy_1759", "dobris_umrti_barbora_klaudyova_1798", "svatepole_oddani_antonin_klaudy_1798", "dobris_krest_barbora_klaudyova_1815", "dobris_umrti_antonin_klaudy_1834", "dobris_oddani_antonin_grubner_barbora_floridova_1837", "dobris_krest_antonie_grubnerova_1843"],
              note="Narodil se 13. 6. 1759 v Dobříši (pokřtěn 14. 6. 1759, Dobříš 03, fol. 153, sn. 80) jako syn Karla Klaudy a Mariany. Měšťan, tabáčník a tesař v Dobříši čp. 53. Jeho první manželka Barbora zemřela 17. 2. 1798 v Dobříši čp. 53 ve věku 35 let. Dne 29. 5. 1798 se jako vdovec oženil v Druhlicích čp. 22 s Evou roz. Patraškovou (č. 151). Otec Barbory Grubnerové roz. Klaudyové (č. 75; v pražských matrikách příjmení zkomoleno na Filoridová). Zemřel 1. 11. 1834 v Dobříši čp. 53 ve věku 76 let na záduchu (Brustdampf); v indexu Dobříš 31 i v matrice zemřelých Dobříš 27 (pag. 130, sn. 68) zapsán pod tvarem Klouda / Klauda."),
    151: dict(n="Eva Klaudyová", y="8. 1. 1776 – 4. 1. 1843", st="doc",
              otec=302, matka=303,
              f=["* 8. 1. 1776 Druhlice čp. 22", "× 29. 5. 1798 Druhlice čp. 22 (Antonín Klaudy)", "† 4. 1. 1843 Dobříš čp. 53 (pohřbena 6. 1., 69 let, sešlost věkem)"],
              roz="Patrašková", puvod="Druhlice čp. 22 / 50", bydl="Dobříš čp. 53",
              r=["svatepole_krest_eva_patraskova_1776", "svatepole_oddani_antonin_klaudy_1798", "dobris_krest_barbora_klaudyova_1815", "dobris_oddani_antonin_grubner_barbora_floridova_1837", "dobris_umrti_eva_klaudyova_1843", "dobris_krest_antonie_grubnerova_1843"],
              note="Narozena 8. 1. 1776 v Druhlicích čp. 22 (pokřtěna 9. 1. 1776 ve Svatém Poli) jako dcera svobodného sedláka Vojtěcha Patraška a Magdaleny. Manželka dobříšského měšťana, tabáčníka a tesaře Antonína Klaudy (svatba 29. 5. 1798 v Druhlicích čp. 22, věk 22 let). Matka Barbory Grubnerové roz. Klaudyové (č. 75). Zemřela 4. 1. 1843 v Dobříši čp. 53 jako vdova po + Antonínu Klaudovi ve věku 69 let na sešlost věkem (pohřbena 6. 1., Dobříš 28, pag. 25, sn. 15)."),

    152: dict(n="Michal Tomíček", y="* 17. 2. 1796 – † 7. 11. 1848", st="doc",
              otec=304, matka=305,
              f=["* 17. 2. 1796 Poniklá čp. 108 (pokřtěn jako Karel Michal)", "měšťan a pekař v Poniklé čp. 117", "× 9. 7. 1818 Poniklá (Anna Skalská)", "† 7. 11. 1848 Poniklá čp. 117 (52 l. 8 m. 15 d.)"],
              zam="měšťan a pekař v Poniklé", bydl="Poniklá čp. 117", puvod="Poniklá čp. 108",
              r=["ponikla_krest_michal_tomicek_1796", "ponikla_oddani_michal_tomicek_1818", "ponikla_krest_josef_tomicek_1824", "ponikla_umrti_michal_tomicek_1848", "kolin_oddani_josef_tomicek_1850", "ponikla_umrti_anna_tomickova_1850", "kolin_krest_antonin_tomicek_1853"],
              note="Prapradědeček MUDr. Ludmily Menšíkové, měšťan a pekař v Poniklé čp. 117 v Podkrkonoší. Narozen 17. 2. 1796 v Poniklé čp. 108 (pokřtěn jako Karel Michal) jako syn pekaře Michala Tomíčka a Eleonory (Lenory), dcery Františka Šíra z Poniklé čp. 110. Dne 9. 7. 1818 se v Poniklé oženil s Annou roz. Skalskou z Poniklé čp. 89. Otec c. k. kancelisty Josefa Tomíčka (* 1824). Zemřel 7. 11. 1848 v Poniklé čp. 117 ve věku 52 let, 8 měsíců a 15 dní a 10. 11. byl pohřben."),
    153: dict(n="Anna Tomíčková", y="* 27. 6. 1801 – † 27. 11. 1850", st="doc",
              otec=306, matka=307,
              f=["* 27. 6. 1801 Poniklá čp. 89 (pokřtěna Anna Eleonora Alžběta)", "× 9. 7. 1818 Poniklá (Michal Tomíček)", "† 27. 11. 1850 Poniklá čp. 117 (49 l. 5 m., vodnatelnost)"],
              roz="Skalská", bydl="Poniklá čp. 117", puvod="Poniklá čp. 89",
              r=["ponikla_krest_anna_skalska_1801", "ponikla_oddani_michal_tomicek_1818", "ponikla_krest_josef_tomicek_1824", "kolin_oddani_josef_tomicek_1850", "ponikla_umrti_anna_tomickova_1850", "kolin_krest_antonin_tomicek_1853"],
              note="Praprababička MUDr. Ludmily Menšíkové. Narozena 27. 6. 1801 v Poniklé čp. 89 (pokřtěna Anna Eleonora Alžběta; poznámka v matrice: křestní list vydán 3. 8. 1938 do Německa) jako dcera podruha/sedláka Jerolíma Skalského a Johany, dcery sedláka Ignáce Noska z Poniklé čp. 28. Dne 9. 7. 1818 se v Poniklé provdala za pekaře Michala Tomíčka z čp. 117. Matka Josefa Tomíčka (* 1824). Zemřela 27. 11. 1850 v Poniklé čp. 117 na vodnatelnost ve věku 49 let a 5 měsíců a 30. 11. byla pohřbena."),
    154: dict(n="Josef Harrer", y="* 14. 3. 1770 – † 28. 12. 1833", st="doc",
              otec=308, matka=309,
              f=["* 14. 3. 1770 Kolín (pokřtěn téhož dne jako Josephus Franciscus)", "městský / magistrátní radní v Kolíně čp. 122 a 23 (Předměstí)", "× Johana Schreberová", "† 28. 12. 1833 Kolín (64 let)"],
              zam="městský a magistrátní radní v Kolíně", bydl="Kolín čp. 122 / Předměstí čp. 23", puvod="Kolín",
              r=["kolin_krest_josef_harrer_1770", "kolin_krest_karolina_harrerova_1823", "kolin_umrti_josef_harrer_1833", "kolin_oddani_josef_tomicek_1850", "kolin_krest_antonin_tomicek_1853"],
              note="Prapradědeček MUDr. Ludmily Menšíkové, vážený měšťan, městský a magistrátní radní v Kolíně (čp. 122, při úmrtí Předměstí čp. 23). Narozen a pokřtěn 14. 3. 1770 v Kolíně (Kolín 06, pag. 186, sn. 96; jediný nositel jména Josephus Harrer v dané matrice, přesně odpovídá věku 64 let při úmrtí) jako syn kolínského měšťana/obyvatele Františka Harera a Kateřiny. Manžel Johany roz. Schreberové a otec Karolíny Harrerové provdané Tomíčkové. Zemřel 28. 12. 1833 v Kolíně ve věku 64 let na ochrnutí plic a 1. 1. 1834 byl pohřben u sv. Víta."),
    155: dict(n="Johana Harrerová", y="* cca 1786 – † 17. 8. 1853", st="doc",
              f=["* cca 1786, rodem z Příbrami", "dcera vrchnostenského úředníka Josefa Schrebera a Kláry z Feldkirchu ve Vorarlbergu", "× Josef Harrer", "† 17. 8. 1853 Kolín čp. 23, Pražské předměstí (67 let, gycht)"],
              roz="Schreberová", bydl="Kolín čp. 122 / Předměstí čp. 23", puvod="Příbram / Feldkirch",
              r=["kolin_krest_karolina_harrerova_1823", "kolin_oddani_josef_tomicek_1850", "kolin_krest_antonin_tomicek_1853", "kolin_umrti_johana_harrerova_1853"],
              note="Praprababička MUDr. Ludmily Menšíkové. Narozena kolem r. 1786 (rodem z Příbrami) jako manželská dcera vrchnostenského hejtmana a správce Josefa Schrebera a matky Kláry z Feldkirchu ve Vorarlbergu (Rakousko). Manželka kolínského městského radního Josefa Harrera z Kolína čp. 122 a matka Karolíny Harrerové provdané Tomíčkové. Zemřela 17. 8. 1853 v Kolíně čp. 23 (Pražské předměstí) ve věku 67 let na pakostnici a 19. 8. byla pohřbena u sv. Víta."),

    156: dict(n="Josef Halík st.", y="* cca 1813 – † 8. 7. 1864", st="doc",
              otec=312, matka=313,
              f=["* cca 1813 Nový Brázdim čp. 17", "podruh v Dřevčicích čp. 8, pak gruntovník a představený v Holubicích čp. 3", "× 6. 2. 1832 Dřevčice čp. 29 (Anna Zárubová)", "† 8. 7. 1864 Holubice čp. 3 (51 let)"],
              zam="gruntovník a představený v Holubicích", bydl="Holubice čp. 3", puvod="Nový Brázdim čp. 17",
              r=["drevcice_oddani_josef_halik_1832", "minice_oddani_josef_halik_1852", "minice_umrti_anna_halikova_1856", "minice_oddani_josef_halik_1855", "minice_krest_anna_halikova_1857", "holubice_umrti_josef_halik_1864"],
              note="Prapradědeček MUDr. Ludmily Menšíkové, původem z Nového Brázdima čp. 17 (syn sedláka Josefa Halíka a Lidmily z Veleně; v indexu farnosti Sluhy 1812–1815 nedohledán). Dne 6. 2. 1832 se jako 18letý podruh v Dřevčicích čp. 8 oženil se souhlasem otce v Dřevčicích čp. 29 s Annou roz. Zárubovou (č. 157). Později gruntovník a představený v Holubicích čp. 3 (panství Nelahozeves). Dne 13. 1. 1852 vlastnoručně podepsal v oddací knize svolení ke sňatku svého tehdy neplnoletého syna Josefa s Alžbětou Bencovou ('Jozef Halik otec ženicha'). Dne 13. 8. 1856 v Holubicích čp. 3 ovdověl po úmrtí manželky Anny. Zemřel 8. 7. 1864 v Holubicích čp. 3 ve věku 51 roků na akutní plicní edém."),
    157: dict(n="Anna Halíková", y="* 17. 3. 1813 – † 13. 8. 1856", st="doc",
              otec=314, matka=315,
              f=["* 17. 3. 1813 Dřevčice čp. 29 (příp. starší sestra * 30. 1. 1808)", "× 6. 2. 1832 Dřevčice čp. 29 (Josef Halík st., 18 let, se svolením otce pro nezletilou)", "† 13. 8. 1856 Holubice čp. 3 (zapsán věk 48 let, souchotiny)"],
              roz="Zárubová", bydl="Holubice čp. 3", puvod="Dřevčice čp. 29 / Třebusice",
              r=["drevcice_krest_anna_zarubova_1813", "drevcice_krest_anna_zarubova_1808", "drevcice_oddani_josef_halik_1832", "minice_umrti_anna_halikova_1856", "minice_oddani_josef_halik_1852", "minice_oddani_josef_halik_1855", "minice_krest_anna_halikova_1857"],
              note="Praprababička MUDr. Ludmily Menšíkové. Narodila se 17. 3. 1813 v Dřevčicích čp. 29 jako dcera rychtáře Jana Záruby a Barbory, dcery Matěje Šindelky z Úhonic (týmž rodičům se již 30. 1. 1808 narodila starší dcera téhož jména). Datum 17. 3. 1813 přesně odpovídá věku 18 let i nutnému otcovskému svolení pro nezletilou nevěstu (minorennis, pod 24 let) při sňatku 6. 2. 1832 v Dřevčicích čp. 29 s Josefem Halíkem st. (č. 156); v úmrtní matrice v Minicích z 13. 8. 1856 byl její věk odhadem zapsán jako 48 let. Zemřela v Holubicích čp. 3 na souchotiny a byla 15. 8. 1856 pohřbena v Minicích."),
    158: dict(n="Václav Procházka", y="* cca 1796 – † 1855–1861", st="doc",
              otec=316, matka=317,
              f=["sedlák v Holubicích čp. 4", "× 9. 2. 1820 Barbora Šárová (Holubice)", "syn mistra zednického Martina Procházky z Lenešic/Braníka a Anny roz. Novákové z Velkých Stránčic", "† mezi 12. 6. 1855 a 27. 6. 1861 (mimo farnost Minice/Holubice)"],
              zam="sedlák v Holubicích", bydl="Holubice čp. 4", puvod="Holubice / Lenešice / Braník",
              r=["minice_oddani_vaclav_prochazka_1820", "minice_krest_marie_prochazkova_1833", "minice_oddani_josef_halik_1855", "minice_krest_anna_halikova_1857", "holubice_umrti_barbora_prochazkova_1861"],
              note="Prapradědeček MUDr. Ludmily Menšíkové, sedlák v Holubicích čp. 4. Manželský syn Martina Procházky (při sňatku r. 1820 uváděného z Braníka, r. 1833 jako mistra zednického z Lenešic u Loun) a matky Anny roz. Novákové z Velkých Stránčic (evangelického augsburského vyznání). Dne 9. 2. 1820 se ve věku 24 let (katolík, svobodný) v Holubicích oženil s Barborou roz. Šárovou z Holubic čp. 4. Dne 12. 6. 1855 vlastnoručně podepsal svolení ke sňatku své neplnoleté dcery Marie se sedlákem Josefem Halíkem. Zemřel mezi 12. 6. 1855 a 27. 6. 1861, kdy je jeho manželka Barbora zapsána již jako vdova (v matrice zemřelých Minice 18 za roky 1855–1861 není zapsán)."),
    159: dict(n="Barbora Procházková", y="3. 12. 1797 – † 27. 6. 1861", st="doc",
              otec=318, matka=319,
              f=["* 3. 12. 1797, Holubice čp. 4", "× 9. 2. 1820 Václav Procházka (Holubice)", "dcera Jana Šáry z Holubic čp. 4 a Anny roz. Růžkové z Minic čp. 23", "† 27. 6. 1861 Holubice čp. 4 (vdova, udáno 67 let)"],
              roz="Šárová", bydl="Holubice čp. 4", puvod="Holubice čp. 4",
              r=["minice_krest_barbora_sarova_1797", "minice_oddani_vaclav_prochazka_1820", "minice_krest_marie_prochazkova_1833", "minice_oddani_josef_halik_1855", "minice_krest_anna_halikova_1857", "holubice_umrti_barbora_prochazkova_1861"],
              note="Praprababička MUDr. Ludmily Menšíkové. Narozena 3. 12. 1797 v Holubicích čp. 4 (pokřtěna 4. 12.) jako manželská dcera sedláka Jana Šáry a Anny roz. Růžankové/Růžkové z Minic čp. 23 (katolického vyznání). Dne 9. 2. 1820 se (v matrice psána s odhadnutým věkem 20 let) v Holubicích provdala za Václava Procházku; matka Marie Procházkové provdané Halíkové. Zemřela 27. 6. 1861 v Holubicích čp. 4 jako výminkářka a vdova po + Václavu Procházkovi (udáno 67 let, skutečný věk 63 let)."),

    170: dict(n="Josef Jarolím", y="* 22. 7. 1812 – † 12. 4. 1886", st="doc",
              otec=340, matka=341,
              f=["* 22. 7. 1812 Žleby čp. 13 (pokřtěn 23. 7. 1812)", "mistr obuvnický ve Žlebech čp. 52, 7 a 126", "× 8. 11. 1836 Žleby čp. 7 (Kateřina Táborská)", "† 12. 4. 1886 Žleby čp. 197 (74 let, sešlost věkem)"],
              zam="obuvník, později obyvatel a žebrák", bydl="Žleby čp. 126 / čp. 197", puvod="Žleby čp. 13 / čp. 52",
              r=["zleby_krest_josef_jarolim_1812", "zleby_oddani_josef_jarolim_1836", "zleby_krest_jan_jarolim_1863", "zleby_umrti_katerina_jarolimova_1886", "zleby_umrti_josef_jarolim_1886", "zleby_krest_emilie_jarolimova_1899"],
              note="Otec Barbory Jarolímové, obuvnický mistr a obyvatel ve Žlebech. Narozen 22. 7. 1812 ve Žlebech čp. 13 (pokřtěn 23. 7. 1812, Žleby 05, pag. 29, sn. 17) jako syn ševcovského mistra Josefa Jarolíma a Alžběty roz. Režné. Dne 8. 11. 1836 se ve Žlebech čp. 7 oženil s Kateřinou roz. Táborskou (Žleby 14, pag. 78, sn. 42). Zemřel jako žebrák 12. 4. 1886 ve Žlebech čp. 197 ve věku 74 let na sešlost věkem."),

    171: dict(n="Kateřina Táborská", y="* 28. 10. 1812 – † 26. 1. 1886", st="doc",
              otec=342, matka=343,
              f=["* 28. 10. 1812 Žleby", "× 8. 11. 1836 Žleby čp. 7 (Josef Jarolím)", "dcera Josefa Táborského a Anny roz. Holubkové", "† 26. 1. 1886 Žleby čp. 126 (73 let, sešlost stářím)"],
              bydl="Žleby čp. 7 / čp. 11 / čp. 126", puvod="Žleby čp. 7",
              r=["zleby_oddani_josef_jarolim_1836", "zleby_krest_jan_jarolim_1863", "zleby_umrti_katerina_jarolimova_1886", "zleby_krest_emilie_jarolimova_1899"],
              note="Matka Barbory Jarolímové, narozena 28. 10. 1812 (datum doloženo oddacím zápisem 8. 11. 1836, Žleby 14, pag. 78, sn. 42), dcera souseda Josefa Táborského ze Žlebů čp. 7 a Anny roz. Holubkové z Hostovlic čp. 18. Zemřela 26. 1. 1886 ve Žlebech čp. 126 jako manželka Josefa Jarolíma ve věku 73 let na sešlost stářím."),

    172: dict(n="Martin Havel", y="cca 1770–1776 – 18. 6. 1847", st="doc",
              otec=344,
              f=["* cca 1770–1776", "× 17. 11. 1811 Dolní Krupá čp. 3 (Magdalena Dolanská)", "† 18. 6. 1847 Dolní Krupá čp. 42 (77 let)", "syn † Jiřího Havla z Krupé"],
              zam="krejčí, domkař a výměnkář", bydl="Dolní Krupá čp. 42",
              r=["krupa_oddani_martin_havel_1811", "krupa_krest_jan_havel_1814", "krupa_umrti_martin_havel_1847", "krupa_krest_antonie_havlova_1857", "krupa_oddani_jan_jarolim_1888"],
              note="Krejčí, domkař a výměnkář v Dolní Krupé čp. 42, syn † Jiřího Havla z Krupé. Dne 17. 11. 1811 se v Dolní Krupé čp. 3 (udán věk 35 let, * cca 1776) oženil s Magdalenou Dolanskou. Otec mistra krejčovského Jana Havla (* 1814). Zemřel 18. 6. 1847 v Dolní Krupé čp. 42 ve věku 77 let (* cca 1770) na záduší."),

    173: dict(n="Magdalena Dolanská", y="29. 4. 1785 – před 1857", st="doc",
              otec=346, matka=347,
              f=["* 29. 4. 1785 Dolní Krupá čp. 22", "× 17. 11. 1811 Dolní Krupá čp. 3 (Martin Havel)", "† před 13. 1. 1857", "dcera Josefa Dolanského a Anny"],
              bydl="Dolní Krupá čp. 22 a 42", puvod="Dolní Krupá čp. 22",
              r=["krupa_krest_magdalena_dolanska_1785", "krupa_oddani_martin_havel_1811", "krupa_krest_antonie_havlova_1857", "krupa_oddani_jan_jarolim_1888"],
              note="Dcera Josefa Dolanského a Anny, narozená a pokřtěná 29. 4. 1785 v Dolní Krupé čp. 22. Dne 17. 11. 1811 se v Dolní Krupé čp. 3 ve věku 26 let provdala za krejčovského tovaryše Martina Havla. Matka krejčího Jana Havla; k roku 1857 již zesnulá."),

    174: dict(n="Ignác Jeřábek", y="* cca 1798 – † 3. 4. 1865", st="doc",

              f=["* cca 1798", "× Josefa Hoffmannová", "† 3. 4. 1865 Dolní Krupá čp. 42 (67 let, vdovec, sešlost věkem)"],

              zam="školní učitel", bydl="Čachotín čp. 15, Jiříkov čp. 4 a Dolní Krupá čp. 42",

              r=["krupa_krest_antonie_havlova_1857", "krupa_umrti_ignac_jerabek_1865", "krupa_oddani_jan_jarolim_1888", "zleby_krest_emilie_jarolimova_1899"],

              note="Školní učitel v Čachotíně čp. 15, k roku 1857 žil v Jiříkově čp. 4, později na odpočinku v Dolní Krupé čp. 42 (u zetě Jana Havla). Otec Anny Jeřábkové. Zemřel jako vdovec 3. 4. 1865 v Dolní Krupé čp. 42 ve věku 67 let (* cca 1798) na sešlost věkem a 5. 4. byl pohřben."),

    175: dict(n="Josefa Hoffmannová", y="* 19. 4. 1794 – † před 1864", st="doc",
              otec=350, matka=351,
              f=["* 19. 4. 1794 Pohled (Frauenthal) čp. 7", "dcera učitele Josefa Hoffmanna a Moniky Risslové", "× Ignác Jeřábek", "† před 9. 7. 1864"],

              bydl="Frauenthal (Pohled) čp. 5 / 7",

              r=["pohled_krest_josefa_hoffmannova_1794", "krupa_krest_antonie_havlova_1857"],

              note="Narozena 19. 4. 1794 v Pohledu (Frauenthal) čp. 7 jako manželská dcera učitele Josefa Hoffmanna a Moniky roz. Risslové. Manželka učitele Ignáce Jeřábka a matka Anny Jeřábkové. Zemřela před 9. 7. 1864."),

    176: dict(n="Josef Holánek", y="* cca 1796/1797 – † 6. 6. 1836", st="doc",
              f=["* cca 1796/1797, rodem z Křižanova na Moravě", "mistr kovářský a zámečnický ve Starém Ransku čp. 45 a 53", "× 9. 6. 1817 Staré Ransko čp. 33 (Rozálie / Barbora Slámová)", "† 6. 6. 1836 Staré Ransko čp. 53 (39 let, vodnatelnost)"],
              zam="mistr kovářský a zámečnický", bydl="Staré Ransko čp. 45 a čp. 53", puvod="Křižanov (Morava)",
              r=["ransko_oddani_josef_holanek_1817", "ransko_krest_jan_holanek_1820", "ransko_umrti_josef_holanek_1836", "ransko_krest_frantisek_holanek_1854"],
              note="Mistr kovářský a zámečnický ve Starém Ransku čp. 45 (roku 1820) a domkář v čp. 53, rodem z Křižanova na Moravě (* cca 1796/1797). Dne 9. 6. 1817 se ve Starém Ransku čp. 33 oženil s dcerou tesaře Jana Slámy (při sňatku zapsanou jako Rozálie, v křestních zápisech syna Jana i vnuka Františka jako Barbora). Zemřel 6. 6. 1836 ve Starém Ransku čp. 53 ve věku 39 let na vodnatelnost a 9. 6. byl pohřben."),

    177: dict(n="Barbora (Filipina) Slámová", y="12. 4. 1795 – 12. 10. 1870", st="doc",
              otec=354, matka=355,
              f=["* 12. 4. 1795 Staré Ransko čp. 16 (pokřtěna 13. 4. 1795 jako Filopina / Filipina)", "× 9. 6. 1817 Staré Ransko čp. 33 (Josef Holánek; v matrice O zapsána jako Rozálie)", "† 12. 10. 1870 Staré Ransko čp. 53 (pohřbena 14. 10., 75 let, sešlost věkem)"],
              roz="Slámová", bydl="Staré Ransko čp. 16, čp. 33, čp. 45 a čp. 53", puvod="Staré Ransko čp. 16",
              r=["ransko_krest_barbora_slamova_1795", "ransko_oddani_josef_holanek_1817", "ransko_krest_jan_holanek_1820", "ransko_krest_frantisek_holanek_1854", "ransko_umrti_filipina_holankova_1870"],
              note="Křtem ze dne 13. 4. 1795 (* 12. 4. 1795, Staré Ransko čp. 16, sign. 8327, fol. 7, sn. 7) doložena jako Filopina (Filipina), dcera chalupníka Jana Slámy a Alžběty Dymáčkové – rodinná tradice PDF tedy jméno Filipina uchovala správně. V pozdějších zápisech figuruje pod jmény Rozálie (při sňatku 9. 6. 1817 na čp. 33, 22 let, sign. 8327, pag. 119, sn. 63) a Barbora (v křestních matrikách syna Jana * 1820, sign. 8327, sn. 47, i vnuka Františka * 1854, sign. 711, sn. 188). Zemřela 12. 10. 1870 ve Starém Ransku čp. 53 jako Filipína Holánková, vdova po zámečníkovi Josefovi Holánkovi, ve věku 75 let na sešlost věkem (pohřbena 14. 10., sign. 8327, pag. 298, sn. 153)."),

    178: dict(n="Vojtěch Hlaváček", y="", st="doc",
              f=["× Barbora Heislerová", "syn † Matouše Hlaváčka z Markvarce čp. 8 a † Anny Plesnivé"],
              zam="uhlíř, domkař a mistr zámečnický", bydl="Staré Ransko čp. 49",
              r=["ransko_krest_vojtech_hlavacek_1837", "ransko_krest_frantisek_holanek_1854"],
              note="Uhlíř, domkař a mistr zámečnický ve Starém Ransku čp. 49 (poddaný panství Polná). Doložen v křestní matrice syna Vojtěcha (* 1837, sign. 8327, sn. 57) i vnuka Františka Holánka (* 1854). Podle zápisu z r. 1837 byl synem † Matouše Hlaváčka, sedláka v Markvarci čp. 8 (panství Černovice, kraj Táborský) a † Anny rozené Matěje Plesnivého z Markvarce čp. 9."),

    179: dict(n="Barbora Haislerová", y="", st="doc",
              f=["× Vojtěch Hlaváček", "dcera Josefa Heislera a † Rosalie Haurové"],
              bydl="Staré Ransko čp. 49, dříve Matějovice čp. 14 / Hamry čp. 9",
              r=["ransko_krest_vojtech_hlavacek_1837", "ransko_krest_frantisek_holanek_1854"],
              note="Podle křtu syna Vojtěcha (* 1837, sign. 8327, sn. 57) byla manželskou dcerou Josefa Heislera, podruha a nádeníka v Matějovicích čp. 14 (panství Bystřické, kraj Jihlavský na Moravě), a † Rosalie rozené Jana Haura, sklenáře z Gründelhütten v Horních Rakousích; u vnuka (* 1854) uváděna z Hamrů čp. 9 na hlineckém panství."),

    180: dict(n="Tomáš Šíma", y="* cca 1774–1777 – † 3. 5. 1828", st="doc",
              otec=360,
              f=["* cca 1774–1777", "× 18. 1. 1807 Olešenka čp. 25 (Marie Anna Halíková)", "panský dráb ve Starém Ransku čp. 1", "† 3. 5. 1828, Staré Ransko čp. 1 (54 let, souchotiny)"], zam="panský dráb", bydl="Staré Ransko čp. 1 a čp. 2",
              r=["olesenka_oddani_tomas_sima_1807", "ransko_umrti_tomas_sima_1828", "ransko_oddani_matej_sima_1837", "ransko_krest_jan_sima_1837", "ransko_krest_julie_simova_1854"],
              note="Panský dráb ve Starém Ransku čp. 1 (později uváděno i čp. 2), syn + Vojtěcha Šímy. Dne 18. 1. 1807 se v Olešence čp. 25 (udán věk 30 let) oženil s Marií Annou Halíkovou. Zemřel 3. 5. 1828 ve věku 54 let (* cca 1774) na souchotiny (Staré Ransko sign. 8327, pag. 199, sn. 103)."),

    181: dict(n="Marie Halíková", y="* 6. 2. 1785 – ?", st="doc",
              otec=362, matka=363,
              f=["* 6. 2. 1785 Olešenka čp. 25", "× 18. 1. 1807 Olešenka čp. 25 (Tomáš Šíma)", "dcera Ondřeje Halíka a Kateřiny Duškové z Olešenky čp. 25"], bydl="Olešenka (Volešná) čp. 25", puvod="Olešenka čp. 25",
              r=["olesenka_krest_marie_halikova_1785", "olesenka_oddani_tomas_sima_1807", "ransko_oddani_matej_sima_1837", "ransko_krest_jan_sima_1837", "ransko_krest_julie_simova_1854"],
              note="Narozena a pokřtěna 6. 2. 1785 v Olešence čp. 25 (farnost Přibyslav) jako Marie Anna, dcera sedláka Ondřeje Halíka a Kateřiny Duškové. Dne 18. 1. 1807 se v Olešence čp. 25 (20 let) provdala za Tomáše Šímu."),

    182: dict(n="František Ben", y="", st="doc",
              f=["× Karolina Králíčková"], zam="hamernický mistr", bydl="Staré Ransko čp. 41",
              r=["ransko_oddani_matej_sima_1837", "ransko_krest_jan_sima_1837", "ransko_krest_julie_simova_1854"],
              note="Mistr hamernický v pobočním hamru ve Starém Ransku čp. 41 (poddaný panství Polná). Doložen v oddacím zápisu dcery Františky (1837) i křestních zápisech vnuků Jana (1837) a Julie (1854). Manžel Karoliny rozené Králíčkové."),

    183: dict(n="Karolina Králíčková", y="", st="doc",
              f=["× František Ben", "dcera † Jana Králíčka, krejčího v Jindřichově Hradci"], bydl="Jindřichův Hradec (později uváděna z České Kamenice)",
              r=["ransko_oddani_matej_sima_1837", "ransko_krest_jan_sima_1837", "ransko_krest_julie_simova_1854"],
              note="Podle oddacího zápisu dcery Františky (31. 1. 1837) a křtu vnuka Jana (6. 3. 1837) byla dcerou † Jana Králíčka, krejčího v Jindřichově Hradci (u křtu vnučky Julie r. 1854 uváděna z České Kamenice). Manželka hamernického mistra Františka Bena."),

    184: dict(n="Jan Henzl", y="* cca 1812–1815 – † 13. 2. 1867", st="doc",
              otec=368, matka=369,
              f=["* cca 1812–1815, Hluboká čp. 15", "× 22. 11. 1836 Anna Nováková (Hluboká čp. 15)", "půlláník v Hluboké čp. 15", "† 13. 2. 1867, Hluboká čp. 15 (52 let)"],
              zam="půlláník (v tradici kovář a zámečník)", bydl="Hluboká čp. 15", puvod="Hluboká čp. 15",
              r=["hluboka_oddani_jan_henzl_1836", "hluboka_krest_vaclav_henzl_1844", "hluboka_umrti_jan_henzl_1867", "hluboka_krest_franz_henzl_1872"],
              note="Pra-pra-pradědeček Jana Menšíka, usedlý jako půlláník na gruntu čp. 15 v Hluboké (poddaný panství Polná). Manželský syn Josefa Henzla, sedláka z Hluboké čp. 15, a Terezie roz. Danielové. Dne 22. 11. 1836 se v Hluboké (udán jako 24letý) oženil s Annou roz. Novákovou z Chlumětína. Zemřel 13. 2. 1867 v Hluboké čp. 15 ve věku 52 let."),
    185: dict(n="Anna Nováková", y="6. 12. 1814 – † 13. 2. 1848", st="doc",
              otec=370, matka=371,
              f=["~ 6. 12. 1814 Chlumětín čp. 55", "× 22. 11. 1836 Jan Henzl (Hluboká čp. 15)", "dcera kováře Františka Nováka a Josefy roz. Teplé", "† 13. 2. 1848, Hluboká čp. 15 (32 let)"],
              roz="Nováková", bydl="Hluboká čp. 15", puvod="Chlumětín čp. 55",
              r=["chlumetin_krest_anna_novakova_1814", "hluboka_oddani_jan_henzl_1836", "hluboka_krest_vaclav_henzl_1844", "hluboka_umrti_anna_henzlova_1848", "hluboka_krest_franz_henzl_1872"],
              note="Pra-pra-prababička Jana Menšíka, pokřtěna 6. 12. 1814 v Chlumětíně čp. 55 (farnost Svratka). Manželská dcera Františka Nováka (vojáka, později mistra kovářského v Chlumětíně čp. 55) a Josefy roz. Teplé ze Svratoucha (helvetského vyznání). Dne 22. 11. 1836 se ve věku 22 let provdala za půlláníka Jana Henzla z Hluboké čp. 15; matka Josefa, Marie, Václava (č. 92) a Františka. Zemřela 13. 2. 1848 v Hluboké čp. 15 ve věku 32 let (pohřbena 15. 2.)."),

    186: dict(n="František Procházka", y="1. 12. 1816 – 31. 5. 1899", st="doc",
              otec=372, matka=373,
              f=["* 1. 12. 1816 Hluboká čp. 26", "sedlák, půlláník a obecník v Hluboké čp. 53, 7 a 43",
                 "× 27. 1. 1846 Hluboká (Františka Křesťanová)", "† 31. 5. 1899 Hluboká čp. 43 (82 let, sešlost věkem)"],
              zam="půlláník a sedlák v Hluboké čp. 7", bydl="Hluboká čp. 7 a 43", puvod="Hluboká čp. 26",
              r=["hluboka_krest_frantisek_prochazka_1816", "hluboka_oddani_frantisek_prochazka_1846", "hluboka_krest_marie_prochazkova_1846", "hluboka_krest_franz_henzl_1872", "hluboka_umrti_frantisek_prochazka_1899"],
              note="Pra-pra-pradědeček Jana Menšíka (č. 186). Narodil se 1. 12. 1816 v Hluboké čp. 26 jako syn Josefa Procházky a Marie roz. Lepeníkové. Dne 27. 1. 1846 se jako devětadvacetiletý obecník z čp. 53 oženil v Hluboké čp. 7 se sedmnáctiletou Františkou Křesťanovou. Později půlláník a sedlák v Hluboké čp. 7 a výměnkář v čp. 43; zemřel 31. 5. 1899 v Hluboké čp. 43 ve věku 82 let, 6 měsíců a 28 dní na sešlost věkem."),

    187: dict(n="Františka Křesťanová", y="8. 8. 1829 – 17. 7. 1901", st="doc",
              otec=374, matka=375,
              f=["* 8. 8. 1829 Hluboká čp. 7", "× 27. 1. 1846 Hluboká (František Procházka)",
                 "dcera Jana Křesťana z Hluboké čp. 7 a Kateřiny roz. Panské ze Slavětína", "† 17. 7. 1901 Hluboká čp. 43 (71 let, 11 měsíců, 9 dní)"],
              roz="Křesťanová", bydl="Hluboká čp. 7 a 43", puvod="Hluboká čp. 7",
              r=["hluboka_krest_frantiska_krestanova_1829", "hluboka_oddani_frantisek_prochazka_1846", "hluboka_krest_marie_prochazkova_1846", "hluboka_krest_franz_henzl_1872", "hluboka_umrti_frantiska_prochazkova_1901"],
              note="Pra-pra-prababička Jana Menšíka (č. 187). Narodila se 8. 8. 1829 v Hluboké čp. 7 jako dcera obecníka Jana Křesťana a Kateřiny roz. Panské ze Slavětína. Dne 27. 1. 1846 se ve věku pouhých 17 let provdala za Františka Procházku – otec Jan Křesťan k sňatku nezletilé dcery udělil souhlas stvrzený třemi křížky. Matka Marie provdané Henzlové. Zemřela jako vdova po výměnkáři Františku Procházkovi 17. 7. 1901 v Hluboké čp. 43 ve věku 71 let, 11 měsíců a 9 dní (marasmus)."),

    188: dict(n="Tomáš Pospíchal", y="* 1. 8. 1810 – † 30. 5. 1880", st="doc",
              otec=376, matka=377,
              f=["* 1. 8. 1810 Chlum čp. 35", "mistr krejčovský a domkař v Chlumu čp. 35 a 32", "× 10. 11. 1836 Krucemburk (Josefa Kasalová)", "† 30. 5. 1880 Chlum čp. 32 (70 let, ochrnutí plic)", "syn Tomáše Pospíchala z Chlumu čp. 35 a Kateřiny Pátkové z Krucemburku čp. 122"],
              zam="mistr krejčovský a domkař v Chlumu", bydl="Chlum čp. 35 a 32", puvod="Chlum",
              r=["chlum_krest_tomas_pospichal_1810", "krucemburk_oddani_pospichal_kasalova_1836", "chlum_krest_jan_pospichal_1847", "chlum_krest_aloisie_pospichalova_1875", "chlum_umrti_tomas_pospichal_1880"],
              note="Pra-pra-pradědeček Jana Menšíka, mistr krejčovský a domkař v Chlumu čp. 35. Narozen 1. 8. 1810 v Chlumu čp. 35 (pokřtěn 2. 8. 1810 kurátem Josefem Martincem, kmotři Jan Pospíchal chalupník z Chlumu a Terezie). Dne 10. 11. 1836 se v Krucemburku oženil s devatenáctiletou Josefou Kasalovou z Krucemburku čp. 43. Otec tesaře Jana Pospíchala. Zemřel 30. 5. 1880 v Chlumu čp. 32 ve věku 70 let na ochrnutí plic."),

    189: dict(n="Josefa Pospíchalová", y="* 6. 3. 1817 – ?", st="doc",
              otec=378, matka=379,
              f=["* 6. 3. 1817 Krucemburk čp. 43", "× 10. 11. 1836 Krucemburk (Tomáš Pospíchal)", "dcera Jana Kasala (syna Václava) z Krucemburku čp. 43 a Apoleny Kasalové (dcery Františka Kasala a Anny roz. Krupkové) z Krucemburku čp. 43"],
              roz="Kasalová", bydl="Chlum čp. 35", puvod="Krucemburk čp. 43",
              r=["krucemburk_krest_josefa_kasalova_1817", "krucemburk_oddani_pospichal_kasalova_1836", "chlum_krest_jan_pospichal_1847", "chlum_krest_aloisie_pospichalova_1875"],
              note="Pra-pra-prababička Jana Menšíka, rozená Kasalová z Krucemburku čp. 43. Narozena 6. 3. 1817 v Krucemburku čp. 43 jako dcera domkaře Jana Kasala (syna Václava Kasala) a Apoleny, dcery Františka Kasala a Anny rozené Krupkové. Dne 10. 11. 1836 se v Krucemburku provdala za krejčovského mistra Tomáše Pospíchala z Chlumu čp. 35. Otec Jan Kasal připojil k zápisu vlastnoruční podpis."),
    190: dict(n="Jan Podroužek", y="* 11. 1. 1829 – ?", st="doc",
              otec=380, matka=381,
              f=["* 11. 1. 1829 Chlum čp. 31 (křest 12. 1. 1829)", "půlláník v Chlumu čp. 31", "× 16. 1. 1855 Chlum (Antonie Řeháková)", "syn Jana Podroužka st. z Chlumu čp. 31 a Anny Rejnové z Kohoutova", "vlastnoruční podpis v oddací matrice 1876"],
              zam="půlláník v Chlumu", bydl="Chlum čp. 31", puvod="Chlum",
              r=["chlum_krest_jan_podrouzek_1829", "chlum_oddani_jan_podrouzek_1855", "chlum_krest_frantiska_podrouzkova_1854", "chlum_oddani_jan_pospichal_1876"],
              note="Pra-pra-pradědeček Jana Menšíka. Narozen 11. 1. 1829 v Chlumu čp. 31 a pokřtěn 12. 1. 1829 kaplanem Janem Casparem Rogaským jako syn půlláníka Jana Podroužka a Anny rozené Rejnové z Kohoutova. Půlláník na rodovém gruntě čp. 31 v Chlumu. Dne 16. 1. 1855 se v Krucemburku oženil s Antonií Řehákovou z Chlumu čp. 120, čímž legitimoval dceru Františku (* 1854). V roce 1876 připojil do matriky vlastnoruční otcovský souhlas k jejímu sňatku s Janem Pospíchalem."),

    191: dict(n="Antonie Podroužková", y="* cca 1826 – † 10. 7. 1889", st="doc",
              otec=382, matka=383,
              f=["* cca 1826 (Chlum čp. 100/120)", "× 16. 1. 1855 Chlum (Jan Podroužek)", "† 10. 7. 1889 Chlum čp. 31 (63 let, průtrž)", "dcera domkaře Josefa Řeháka z Chlumu čp. 120 a Anny roz. Bártové (Bartošové) ze Slouče čp. 2"],
              roz="Řeháková", bydl="Chlum čp. 31, 100 a 120", puvod="Chlum čp. 100/120",
              r=["chlum_oddani_jan_podrouzek_1855", "chlum_krest_frantiska_podrouzkova_1854", "chlum_umrti_antonie_podrouzkova_1889"],
              note="Pra-pra-prababička Jana Menšíka. Narozena kolem roku 1826 (dle úmrtní matriky z Chlumu čp. 100, při sňatku z čp. 120), dcera domkaře Josefa Řeháka a Anny roz. Bártové (Bartošové), dcery mlynáře ze Slouče čp. 2. Dne 16. 1. 1855 se provdala za půlláníka Jana Podroužka z Chlumu čp. 31. Zemřela 10. 7. 1889 v Chlumu čp. 31 ve věku 63 let na průtrž."),
    224: dict(n="Václav Krejsek", y="* cca 1769 – † 1832", st="doc",
              otec=448,
              f=["* cca 1769 Blažkov", "× 5. 2. 1793 Blažkov čp. 26 (Anna Maglová / Stehlíková)", "† 1832 Blažkov čp. 26 (na choleru)",
                 "syn + Jana Krejska, sedláka v Blažkově", "pradědeček mistra kolářského Otakara Krejska"],
              zam="sedlák v Blažkově čp. 26", bydl="Blažkov čp. 26", puvod="Blažkov",
              r=["blazkov_oddani_vaclav_krejsek_1793", "blazkov_krest_jan_krejsek_1796", "josefsdorf_oddani_jan_krejsek_1825", "blazkov_umrti_vaclav_krejsek_1832"],
              note="Evangelický sedlák v Blažkově na rodovém gruntu čp. 26, syn + Jana Krejska. Dne 5. 2. 1793 se v Blažkově čp. 26 ve věku 24 let oženil s 24letou Annou Maglovou (Stehlíkovou) z Dolní Zvole (svědkem byl Jan Hamřík #456). Zemřel v roce 1832 v Blažkově čp. 26 na epidemii asijské cholery (evangelická matrika zemřelých Nové Město na Moravě sv. 16719, detail 7380, sn. 118, pag. 233, č. 1)."),

    225: dict(n="Anna Krejsková", y="* cca 1769", st="doc",
              otec=450,
              f=["* cca 1769 Dolní Zvole", "× 5. 2. 1793 Blažkov čp. 26 (Václav Krejsek)", "dcera + Františka Magla (Stehlíka?), mlynáře v Dolní Zvoli", "matka Jana Krejska (* 1796)"],
              roz="Stehlíková (Maglová)", bydl="Blažkov čp. 26", puvod="Dolní Zvole",
              r=["blazkov_oddani_vaclav_krejsek_1793", "blazkov_krest_jan_krejsek_1796", "josefsdorf_oddani_jan_krejsek_1825"],
              note="Katolická dcera zesnulého mlynáře Františka Magla z Dolní Zvole; v oddacím indexu Zvole (1793) i při sňatku syna Jana (1825) uváděna pod příjmením Stehlíková (pravděpodobně příjmení po chalupě/mlýně či otčím)."),

    226: dict(n="Václav Procházka", y="* cca 1769", st="doc",
              otec=452,
              f=["* cca 1769 Prosetín", "× 4. 5. 1797 Josefov čp. 5 (vd. Terezie Kropáčková roz. Zubánková)", "syn Tomáše Procházky z Prosetína", "otec Anny Procházkové (* 1801)"],
              zam="sedlák v Josefsdorfu (Storfu) čp. 5", bydl="Josefsdorf čp. 5", puvod="Prosetín",
              r=["josefsdorf_oddani_vaclav_prochazka_1797", "josefsdorf_oddani_jan_krejsek_1825"],
              note="Evangelický sedlák (chalupník) ve familiantské vsi Josefsdorf (Storf) čp. 5 na pernštejnském panství (fara Rožná), původem syn Tomáše Procházky z Prosetína. Dne 4. 5. 1797 se ve věku 28 let přiženil do čp. 5 k vdově Terezii Kropáčkové roz. Zubánkové."),

    227: dict(n="Terezie Procházková", y="* cca 1767", st="doc",
              f=["* cca 1767 Domanínek", "× 1. Karel Kropáček († 15. 2. 1797 Josefov čp. 5)", "× 2. 4. 5. 1797 Josefov čp. 5 (Václav Procházka)", "matka Anny Procházkové (* 1801)"],
              roz="Zubánková", bydl="Josefsdorf čp. 5", puvod="Domanínek (fara Bystřice n/P.)",
              r=["josefsdorf_oddani_vaclav_prochazka_1797", "josefsdorf_oddani_jan_krejsek_1825"],
              note="Pocházela z evangelického rodu Zubánků z Domanínku u Bystřice nad Pernštejnem. Poprvé provdána za půlláníka Karla Kropáčka v Josefově čp. 5 (zemřel 15. 2. 1797 na tyfus/Faulfieber spolu s dcerkou Marií); 4. 5. 1797 se jako 30letá vdova podruhé provdala za Václava Procházku z Prosetína (svědek Vavřinec Zubánek z Janovic)."),

    228: dict(n="František Hamřík st.", y="24. 11. 1780 – † před 1847", st="doc",
              otec=456, matka=457,
              f=["~ 24. 11. 1780 Blažkov čp. 14", "× 23. 11. 1802 Zvole čp. 14 (Terezie Maučková)", "† před 10. 2. 1847 Blažkov čp. 14", "syn Jana Hamříka, svobodníka z Blažkova, a Emerenciany roz. Wenigerové"],
              zam="svobodník v Blažkově čp. 14", bydl="Blažkov čp. 14", puvod="Blažkov čp. 14",
              r=["blazkov_krest_frantisek_hamrik_1780", "zvole_oddani_frantisek_hamrik_1802", "blazkov_oddani_frantisek_falsky_1819", "blazkov_krest_frantisek_hamrik_1827", "zvole_oddani_frantisek_hamrik_1847"],
              note="Svobodník (Freysaß) v Blažkově na usedlosti čp. 14, syn svobodníka Jana Hamříka a Emerenciany roz. Wenigerové (pokřtěn 24. 11. 1780 v čp. 14). Dne 23. 11. 1802 se ve věku 21 let oženil s 18letou Terezií Maučkovou z mlýna v Dolní Zvoli čp. 65; r. 1819 šel za svědka Františku Falskému."),

    229: dict(n="Terezie Hamříková", y="* cca 1784", st="doc",
              otec=458, matka=459,
              f=["* cca 1784 Dolní Zvole čp. 65", "× 23. 11. 1802 Zvole čp. 14 (František Hamřík st.)", "dcera Václava Maučky, mlynáře v Dolní Zvoli čp. 65, a Veroniky roz. Homolákové", "matka svobodníka Františka Hamříka ml. (* 1827)"],
              roz="Maučková", bydl="Blažkov čp. 14", puvod="Dolní Zvole čp. 65",
              r=["zvole_oddani_frantisek_hamrik_1802", "blazkov_krest_frantisek_hamrik_1827", "zvole_oddani_frantisek_hamrik_1847"],
              note="Evangelická dcera mlynáře Václava Maučky a Veroniky roz. Homolákové ze Zvole čp. 65 (v oddací matrice 1802 i v křtu syna Františka 1827 jasně čitelná jako Theresia Maučkin / Maučka — opraveno dřívější mylné čtení z oddacího zápisu 1847 jako Augustina Josefa Valoušková)."),

    230: dict(n="František Falský", y="* cca 1794 – po 1867", st="doc",
              otec=460,
              f=["* cca 1794 Zvole čp. 10", "× 27. 2. 1819 Blažkov čp. 10 (Kateřina Mišníčková)", "syn Jana Falského, hostinského ze Zvole čp. 10", "svědek na svatbě vnuka Václava Krejska 1867"],
              zam="svobodník v Blažkově čp. 28, hostinský a majitel usedlosti ve Zvoli čp. 10",
              bydl="Zvole čp. 10 a Blažkov čp. 28", puvod="Zvole čp. 10",
              r=["blazkov_oddani_frantisek_falsky_1819", "zvole_oddani_frantisek_hamrik_1847", "blazkov_krest_marianna_hamrikova_1849", "blazkov_oddani_vaclav_krejsek_1867"],
              note="Významná osobnost regionu: syn hostinského Jana Falského ze Zvole čp. 10. Dne 27. 2. 1819 se ve věku 25 let oženil s Kateřinou Mišníčkovou (32 let) z Blažkova čp. 28 a stal se svobodníkem v Blažkově čp. 28 i hostinským ve Zvoli čp. 10. Vlastnoručně podepsán na svatebním zápise dcery Anny v únoru 1847."),

    231: dict(n="Kateřina Falská", y="5. 6. 1788 – † před 1847", st="doc",
              otec=462, matka=463,
              f=["~ 5. 6. 1788 Blažkov čp. 28", "× 27. 2. 1819 Blažkov čp. 10 (František Falský)", "† před 10. 2. 1847", "dcera + Ignáce Mišníčka (Macháčka), svobodníka v Blažkově čp. 28, a Viktorie roz. Erdmannové", "matka Anny Hamříkové roz. Falské"],
              roz="Mišníčková (Macháčková)", bydl="Blažkov čp. 28 / Zvole čp. 10", puvod="Blažkov čp. 28",
              r=["blazkov_krest_katerina_misnickova_1788", "blazkov_oddani_frantisek_falsky_1819", "zvole_oddani_frantisek_hamrik_1847"],
              note="Pocházela ze svobodnického rodu Mišníčků (v křestní matrice 1788–1791 psáno Macháček) z Blažkova čp. 28 — pokřtěna 5. 6. 1788 novoměstským evangelickým pastorem Aaronem Štětinou jako dcera Ignáce Macháčka/Mišníčka a Viktorie roz. Erdmannové."),

    240: dict(n="Václav Černý", y="* cca 1797–1798 – † 11. 5. 1865", st="doc",
              otec=480,
              f=["* cca 1797–1798 (syn kováře Václava Černého ze vsi Dusy/Duby čp. 4, panství Sedlec)",
                 "× 31. 1. 1826 Žiželice čp. 103 (Anna Šišková)",
                 "kovářský tovaryš v Žiželicích, později mistr kovářský v Dobšicích čp. 27", "† 11. 5. 1865 Dobšice čp. 27 (udáno 70 let)"],
              zam="mistr kovářský v Dobšicích čp. 27", bydl="Dobšice čp. 27", puvod="Dusy/Duby čp. 4 (panství Sedlec)",
              r=["zizelice_oddani_vaclav_cerny_1826", "vlkov_oddani_frantisek_cerny_1856", "dobsice_krest_jan_cerny_1860", "dobsice_umrti_vaclav_cerny_1865"],
              note="Mistr kovářský v Dobšicích čp. 27 (fara Žehuň). Narodil se kolem let 1797–1798 jako syn kováře Václava Černého ze vsi Dusy (nebo Duby) čp. 4 na panství Sedlec. Dne 31. 1. 1826 se jako osmadvacetiletý kovářský tovaryš oženil v Žiželicích čp. 103 s Annou Šiškovou z tamního kovářského rodu. Do Dobšic čp. 27 přišel až po roce 1832 po odchodu předchozího kováře Jiřího Kopla. Zemřel 11. 5. 1865 v Dobšicích čp. 27 jako kovář na výminku (udáno 70 let, v indexu Zi 14. 5.). Otec kováře Františka Černého a dědeček kováře Jana Černého (* 1860)."),

    241: dict(n="Anna Černá", y="30. 8. 1805 – 21. 1. 1871", st="doc",
              otec=482, matka=483,
              f=["* 30. 8. 1805 Žiželice čp. 1", "× 31. 1. 1826 Žiželice čp. 103 (Václav Černý)",
                 "dcera kováře Jana Šišky a Barbory roz. Liškové ze Žiželic", "† 21. 1. 1871 Dobšice čp. 27 (vdova, udáno 76 let)"],
              roz="Šišková", bydl="Dobšice čp. 27", puvod="Žiželice čp. 1 / 103 / 119",
              r=["zizelice_krest_anna_siskova_1805", "zizelice_oddani_vaclav_cerny_1826", "vlkov_oddani_frantisek_cerny_1856", "dobsice_krest_jan_cerny_1860", "dobsice_umrti_anna_cerna_1871"],
              note="Narodila se 30. 8. 1805 v Žiželicích čp. 1 (pokřtěna 31. 8. jako Marie Anna), dcera kováře Jana Šišky a Barbory roz. Liškové. Dne 31. 1. 1826 se v Žiželicích čp. 103 provdala za kovářského tovaryše Václava Černého. Zemřela jako vdova 21. 1. 1871 v Dobšicích čp. 27 (v matrice zapsána omylem jako rodilá Tichá a s věkem 76 let, skutečný věk byl 65 let). Matka kováře Františka Černého."),

    242: dict(n="Josef Michl", y="cca 1775–21. 11. 1855", st="doc",
              otec=484, matka=485,
              f=["* cca 1775–1786", "× 17. 5. 1835 Lužec nad Cidlinou čp. 12 (Anna Fialová)", "† 21. 11. 1855, Vlkov čp. 13 (ve věku 80 let)", "syn Josefa Michla z Lovčic čp. 14 a Magdaleny roz. Ježkové"],
              zam="mistr kovářský ve Vlkově čp. 13", bydl="Vlkov čp. 13", puvod="Vlkov / Lovčice",
              r=["luzec_oddani_josef_michl_1835", "vlkov_umrti_josef_michl_1855", "vlkov_oddani_frantisek_cerny_1856", "dobsice_krest_jan_cerny_1860", "podebrady_oddani_jan_cerny_1885"],
              note="Mistr kovářský ve Vlkově čp. 13, syn Josefa Michla z Lovčic čp. 14 a Magdaleny roz. Ježkové. Dne 17. 5. 1835 se v Lužci nad Cidlinou čp. 12 (udán věk 49 let, * cca 1786) oženil s Annou roz. Fialovou z Lužce čp. 12. Zemřel 21. 11. 1855 ve Vlkově čp. 13 (udán věk 80 let, * cca 1775; zaopatřen a pohřben farářem hrabětem Jiřím Kolowratem). Otec Kateřiny provdané Černé a dědeček kováře Jana Černého."),

    243: dict(n="Anna Michlová", y="17. 11. 1813 – po 1855", st="doc",
              otec=486, matka=487,
              f=["* 17. 11. 1813 Lužec nad Cidlinou čp. 12 (křest 18. 11. 1813)", "× 17. 5. 1835 Lužec nad Cidlinou čp. 12 (Josef Michl)", "dcera Václava Fialy, sedláka v Lužci čp. 12, a Magdaleny roz. Jiřího Dušánka z Lužce čp. 5"],
              roz="Fialová", bydl="Vlkov čp. 13", puvod="Lužec nad Cidlinou čp. 12",
              r=["luzec_krest_anna_fialova_1813", "luzec_oddani_josef_michl_1835", "vlkov_oddani_frantisek_cerny_1856", "dobsice_krest_jan_cerny_1860"],
              note="Narozena 17. 11. 1813 (pokřtěna 18. 11. 1813) v Lužci nad Cidlinou čp. 12, dcera sedláka Václava Fialy a Magdaleny roz. Jiřího Dušánka z Lužce čp. 5 (v pozdějších dobšických a vlkovských zápisech 1856/1860 uváděna jako z Lužan). Dne 17. 5. 1835 se v Lužci nad Cidlinou čp. 12 ve věku 22 let provdala za kováře Josefa Michla z Vlkova čp. 13; matka Kateřiny provdané Černé a babička kováře Jana Černého. V úmrtní matrice Vlkova nad Lesy do roku 1871 (sign. 95-13) nenalezena."),

    244: dict(n="Václav Hromada st.", y="7. 7. 1793 – 24. 7. 1838", st="doc",
              f=["* 7. 7. 1793 Vyšehořovice čp. 7", "× 4. 2. 1817 Vyšehořovice Alžběta Jirkovská", "† 24. 7. 1838 Vyšehořovice čp. 22 (úbytě)"],
              zam="gruntovník ve Vyšehořovicích čp. 22", bydl="Vyšehořovice čp. 22", puvod="Vyšehořovice čp. 7",
              r=["vysehorovice_krest_vaclav_hromada_1793", "vysehorovice_oddani_vaclav_hromada_1817", "vysehorovice_krest_vaclav_hromada_1832", "vysehorovice_umrti_vaclav_hromada_1838", "kovanice_oddani_vaclav_hromada_1853", "chvalovice_krest_anna_hromadova_1864"],
              note="Gruntovník ve Vyšehořovicích čp. 22 na kounickém panství, pokřtěn 7. 7. 1793 ve Vyšehořovicích čp. 7 jako syn sedláka Matěje Hromady a Mařeny (Magdaleny) roz. Buriankové. Dne 4. 2. 1817 se ve Vyšehořovicích (24 let) oženil s Alžbětou Jirkovskou z čp. 25 (18 let). Zemřel 24. 7. 1838 ve Vyšehořovicích čp. 22 (pohřben 26. 7., udáno 50 let, úbytě; Vyšehořovice 11, fol. 26, sn. 28). Otec gruntovníka Václava Hromady ml. z Chvalovic."),

    245: dict(n="Alžběta Hromadová", y="* cca 1799", st="doc",
              f=["* cca 1799", "× 4. 2. 1817 Vyšehořovice Václav Hromada"],
              roz="Jirkovská", bydl="Vyšehořovice čp. 22", puvod="Vyšehořovice čp. 25",
              r=["vysehorovice_oddani_vaclav_hromada_1817", "vysehorovice_krest_vaclav_hromada_1832", "kovanice_oddani_vaclav_hromada_1853", "chvalovice_krest_anna_hromadova_1864"],
              note="Dcera Jana Jirkovského, výminkáře z usedlosti čp. 25 ve Vyšehořovicích, a Alžběty roz. Špačkové z Úhonic. Dne 4. 2. 1817 se ve věku 18 let provdala ve Vyšehořovicích za Václava Hromadu st. z čp. 22; matka Václava Hromady ml. z Chvalovic."),

    246: dict(n="Josef Kovářík", y="asi 1792–25. 11. 1877", st="doc",
              f=["* asi 1792", "× 12. 6. 1821 Chrást / Kounice (Anna Homolová)", "† 25. 11. 1877 Chvalovice čp. 44 (85 let)"],
              zam="výminkář a dříve gruntovník v Chvalovicích čp. 21", bydl="Chvalovice čp. 21 a 44", puvod="Chvalovice",
              r=["chrast_oddani_josef_kovarik_1821", "kovanice_oddani_vaclav_hromada_1853", "chvalovice_krest_anna_hromadova_1864", "chvalovice_umrti_josef_kovarik_1877"],
              note="Hospodář a gruntovník v Chvalovicích čp. 21, který roku 1853 předal grunt mladému zeti Václavu Hromadovi a dceři Anně a odešel na výminek. Dne 12. 6. 1821 se v Chrástu (Manderšejdě) čp. 15 (zapsán věk 19 let) oženil s Annou roz. Homolovou, dcerou rychtáře Josefa Homoly z Chrástu. Dne 12. 4. 1853 vlastnoručně podepsal v matrice souhlas se sňatkem své dcery Anny. Zemřel 25. 11. 1877 ve Chvalovicích čp. 44 ve věku 85 let."),

    247: dict(n="Anna Kováříková", y="cca 1803–?", st="doc",
              otec=494,
              f=["* cca 1803–1805 Chrást", "× 12. 6. 1821 Chrást / Kounice (Josef Kovářík)", "dcera Josefa Homoly, rychtáře z Chrástu"],
              roz="Homolová", bydl="Chvalovice čp. 21", puvod="Chrást (okres Nymburk / Český Brod)",
              r=["chrast_oddani_josef_kovarik_1821", "kovanice_oddani_vaclav_hromada_1853", "chvalovice_krest_anna_hromadova_1864"],
              note="Narozena kolem r. 1803–1805, vlastní dcera rychtáře Josefa Homoly z Chrástu (Manderšejdu, farnost Kounice). Dne 12. 6. 1821 se v Chrástu čp. 15 provdala za Josefa Kováříka ze Chvalovic; matka Anny provdané Hromadové."),

    248: dict(n="Antonín Měšťánek", y="cca 1791–27. 1. 1844", st="doc",
              f=["* cca 1791–1793", "× 9. 11. 1818 Pučery čp. 2 (Barbora Šafáříková, vdova po Jakubu Sedláčkovi)", "† 27. 1. 1844, Pučery čp. 2 (ve věku 53 let)"],
              zam="kočí (Pferdknecht), zeměbranec, později domkář a nádeník v Pučerech čp. 2", bydl="Pučery čp. 2 (okres Kouřimský)", puvod="Pučery / Rozomiwitz?",
              r=["pucery_oddani_antonin_mestanek_1818", "pucery_umrti_antonin_mestanek_1844", "bojiste_oddani_vaclav_mestanek_1858", "bojiste_krest_josef_mestanek_1859"],
              note="Kočí (Pferdknecht) a zeměbranec, později domkář, nádeník a obyvatel v Pučerech čp. 2 na Kouřimsku. Dne 9. 11. 1818 se ve věku 25 let (* cca 1793) v Pučerech čp. 2 oženil s Barborou (* cca 1791, roz. Šafáříkovou), vdovou po výměnkáři Jakubu Sedláčkovi z Pučer čp. 2 (Solopysky 14, fol. 13, sn. 54). Zemřel 27. 1. 1844 v Pučerech čp. 2 ve věku 53 let (* cca 1791). Otec tesaře a dělostřeleckého záložníka Václava Měšťánka a dědeček Josefa Měšťánka (* 1859)."),

    249: dict(n="Barbora Měšťánková", y="* 11. 4. 1785", st="doc",
              otec=498, matka=499,
              f=["* 11. 4. 1785 Pučery čp. 19", "dcera pololáníka Matěje Šafáříka z Pučer a Doroty roz. Mašínové", "× 9. 11. 1818 Pučery čp. 2 Antonín Měšťánek (2. sňatek)", "× 22. 4. 1804 Pučery čp. 2 Jakub Sedláček (1. sňatek, 48 let)"],
              roz="Šafáříková", bydl="Pučery čp. 19 a čp. 2", puvod="Pučery čp. 19",
              r=["pucery_krest_barbora_safarikova_1785", "pucery_oddani_jakub_sedlacek_1804", "pucery_oddani_antonin_mestanek_1818", "pucery_krest_vaclav_mestanek_1830", "bojiste_oddani_vaclav_mestanek_1858", "bojiste_krest_josef_mestanek_1859"],
              note="Narozena 11. 4. 1785 v Pučerech čp. 19 jako dcera pololáníka Matěje Šafáříka a Doroty roz. Jana Mašína. Dne 22. 4. 1804 se ve věku 19 let provdala za vdovce a sedláka Jakuba Sedláčka z Pučer čp. 2 (48 let). Po jeho smrti se 9. 11. 1818 v Pučerech čp. 2 podruhé provdala za Antonína Měšťánka (v zápisu z r. 1818 udán nižší věk 27 let)."),

    250: dict(n="Václav Kos", y="* cca 1811", st="doc",
              f=["* cca 1810–1811 Svrabov čp. 35", "× 13. 1. 1835 Pečky (farnost Nebovidy pro Bojiště čp. 10) Marie Kollářová"],
              zam="tovaryš tesařský a domkář v Bojišti čp. 10", bydl="Bojiště čp. 10", puvod="Svrabov (Svatbín) čp. 35",
              r=["bojiste_oddani_vaclav_kos_1835", "bojiste_krest_barbora_kosova_1835", "bojiste_oddani_vaclav_mestanek_1858", "bojiste_krest_josef_mestanek_1859", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885"],
              note="Tovaryš tesařský a domkář v Bojišti čp. 10 na Kolínsku, syn Jana Kosa, tovaryše tesařského a baráčníka ze Svrabova (dnes Svatbín u Kostelce nad Černými lesy) čp. 35 a Kateřiny roz. Fukalkové ze Škvorce čp. 9. Dne 13. 1. 1835 se ve věku 24 let v Pečkách oženil s Marií Kollářovou z Peček/Bojiště. Dne 4. 10. 1858 byl osobně přítomen na svatbě dcery Barbory s Václavem Měšťánkem v Pečkách a připojil svůj otcovský souhlas. Dědeček Josefa Měšťánka (* 1859)."),

    251: dict(n="Marie Kosová", y="* cca 1808–1810 – † 16. 6. 1841", st="doc",
              f=["* cca 1808–1810 Pečky", "× 13. 1. 1835 Pečky (farnost Nebovidy pro Bojiště čp. 10) Václav Kos", "† 16. 6. 1841 Bojiště čp. 10 (30 let 7 měsíců 10 dní, Nervenfieber)"],
              roz="Kollářová", bydl="Bojiště čp. 10", puvod="Pečky čp. 55 / 63",
              r=["bojiste_oddani_vaclav_kos_1835", "bojiste_krest_barbora_kosova_1835", "bojiste_umrti_marie_kosova_1841", "bojiste_oddani_vaclav_mestanek_1858", "bojiste_krest_josef_mestanek_1859"],
              note="Pocházela ze stavení čp. 55 (při úmrtí psána z Peček čp. 63) v Pečkách (Červené Pečky) na Kolínsku, dcera po zemřelém baráčníkovi Melicharu Kollářovi a Anny roz. Pomyjové z Peček čp. 52. Dne 13. 1. 1835 se ve věku 27 let v Pečkách provdala za tovaryše tesařského Václava Kosa a žila s ním v Bojišti čp. 10. Zemřela 16. 6. 1841 o půlnoci v Bojišti čp. 10 ve věku 30 let, 7 měsíců a 10 dní na horkou nemoc s krevním zánětem (Nervenfieber) a 18. 6. byla pohřbena (Nebovidy 09, pag. 344, sn. 174). Matka Barbory provdané Měšťánkové a babička Josefa Měšťánka (* 1859)."),

    254: dict(n="Jiří Ouzký", y="17. 12. 1813 – 27. 3. 1881", st="doc",
              otec=508, matka=509,
              f=["* 17. 12. 1813 Hradišťko čp. 22", "× 22. 11. 1841 Končice čp. 12 Barbora Daníčková", "† 27. 3. 1881 Končice čp. 14 (40 let v manželství)"],
              zam="domkař a baráčník v Končicích čp. 14, dříve vysloužilý kapitulantský voják", bydl="Končice čp. 12 a 14", puvod="Hradišťko čp. 22",
              r=["hradistko_krest_jiri_ouzky_1813", "koncice_krest_katerina_ouzka_1839", "koncice_oddani_jiri_ouzky_1841", "koncice_krest_anna_ouzka_1848", "koncice_krest_katerina_ouzka_1862", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885", "koncice_umrti_jiri_ouzky_1881"],
              note="Narozen 17. 12. 1813 v Hradišťku čp. 22 (v oddacím zápise uveden křest 23. 1. 1809 a věk 32 let) jako syn Josefa Ouzkého a Anny Novotné. Vysloužilý kapitulantský voják c. k. pěšího pluku Reisinger, poté domkař a baráčník v Končicích čp. 14. Dne 22. 11. 1841 se v Končicích čp. 12 oženil s Barborou roz. Daníčkovou z Končic čp. 12/38 (žil 40 let v manželství). Zemřel 27. 3. 1881 v Končicích čp. 14 na sešlost věkem (udáno 76 let, skutečný věk 67 let). Dědeček Kateřiny provdané Měšťánkové."),

    255: dict(n="Barbora Ouzká", y="20. 11. 1809 – 15. 7. 1883", st="doc",
              otec=510, matka=511,
              f=["* 20. 11. 1809 Končice čp. 38", "× 22. 11. 1841 Končice čp. 12 Jiří Ouzký", "† 15. 7. 1883 Končice čp. 14 (vdova, 73 let)"],
              roz="Daníčková", bydl="Končice čp. 12 a 14", puvod="Končice čp. 38",
              r=["koncice_krest_barbora_danickova_1809", "koncice_krest_katerina_ouzka_1839", "koncice_oddani_jiri_ouzky_1841", "koncice_krest_anna_ouzka_1848", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885", "koncice_umrti_barbora_ouzka_1883"],
              note="Narozena 20. 11. 1809 v Končicích čp. 38 (dříve/později čp. 12) jako dcera půlsedláka Jiřího Daníčka a Magdaleny Černé ze Zbraně. Dne 22. 11. 1841 se v Končicích čp. 12 provdala za Jiřího Ouzkého z Končic čp. 14. Zemřela jako vdova 15. 7. 1883 v Končicích čp. 14 ve věku udaném jako 73 let, 10 měsíců a 25 dní na sešlost věkem."),



    # 8. generace (144–147, 260, 262, 264, 266, 310, 311, 316–319, 342, 352–363, 510)

    256: dict(n="Josef Menšík", y="před 1738–?", st="prob",

              f=["× Alžběta", "otec Františka Ferdinanda Menšíka (~ 21. 2. 1758 Jistebnice)"],

              puvod="Jistebnice",

              r=["jistebnice_krest_frantisek_mensik_1758"],

              note="Pravděpodobný otec řezníka Františka Menšíka (#128): v matrice Jistebnice 6 (sn. 119) je 21. 2. 1758 pokřtěn Franciscus Ferdinandus, jediný František Menšík v jistebnickém indexu 1754–1770, jako syn Josefa Menšíka a Alžběty z Jistebnice. Vedeno jako prob do ověření věku #128 z jeho úmrtního zápisu (při sňatku 1785 udáno 24 let, což je o 3 roky méně)."),

    257: dict(n="Alžběta Menšíková", y="před 1740–?", st="prob",

              f=["× Josef Menšík", "matka Františka Ferdinanda Menšíka (~ 21. 2. 1758 Jistebnice)"],

              puvod="Jistebnice",

              r=["jistebnice_krest_frantisek_mensik_1758"],

              note="Manželka Josefa Menšíka z Jistebnice, pravděpodobná matka řezníka Františka Menšíka (#128, ~ 21. 2. 1758). Vedeno jako prob do ověření úmrtí #128."),

    260: dict(n="Jan Horych", y="před 1749–?", st="doc",
              f=["× Anna", "měšťan a mistr zednický v Jistebnici", "otec Františka Horycha (* 31. 7. 1769)"],
              zam="měšťan a mistr zednický v Jistebnici", puvod="Jistebnice",
              r=["jistebnice_krest_frantisek_horych_1769", "jistebnice_oddani_frantisek_horych_1791"],
              note="Měšťan a mistr zednický v Jistebnici, poddaný k jistebnickému panství, manžel Anny. Otec zednického mistra Františka Horycha (* 31. 7. 1769)."),

    261: dict(n="Anna Horychová", y="před 1751–?", st="doc",
              f=["× Jan Horych", "matka Františka Horycha (* 31. 7. 1769)"],
              bydl="Jistebnice", puvod="Jistebnice",
              r=["jistebnice_krest_frantisek_horych_1769"],
              note="Manželka zednického mistra Jana Horycha v Jistebnici, matka Františka Jana Horycha (* 31. 7. 1769)."),

    262: dict(n="Jan Děd", y="† před 1791", st="doc",
              f=["× Terezie", "měšťan v Jistebnici čp. 136", "† před 18. 1. 1791", "otec Barbory provdané Horychové (* 1. 12. 1767)"],
              bydl="Jistebnice čp. 136", puvod="Jistebnice",
              r=["jistebnice_krest_barbora_dedova_1767", "jistebnice_oddani_frantisek_horych_1791"],
              note="Měšťan v Jistebnici čp. 136, manžel Terezie, otec Barbory Horychové roz. Dědové (* 1. 12. 1767). V době svatby dcery v lednu 1791 již po smrti."),

    263: dict(n="Terezie Dědová", y="před 1749–?", st="doc",
              f=["× Jan Děd", "matka Barbory Horychové roz. Dědové (* 1. 12. 1767)"],
              bydl="Jistebnice čp. 136", puvod="Jistebnice",
              r=["jistebnice_krest_barbora_dedova_1767"],
              note="Manželka Jana Děda v Jistebnici, matka Barbory Anny Dědové (* 1. 12. 1767)."),

    264: dict(n="Josef Šmedla", y="† před 1793", st="doc",

              f=["† před 17. 11. 1793"],

              puvod="Brandýs nad Labem",

              r=["jistebnice_oddani_antonin_smedla_1793"],

              note="Měšťan v Brandýse nad Labem, otec punčocháře Antonína Šmedly st. V oddacím zápisu syna 1793 v Jistebnici uveden jako již zemřelý."),

    266: dict(n="Jan Kostka", y="před 1746–?", st="doc",
              f=["× Kateřina", "měšťan v Jistebnici čp. 30", "otec Anny Šmedlové roz. Kostkové (* 8. 3. 1766)"], puvod="Jistebnice", bydl="Jistebnice čp. 30",
              r=["jistebnice_krest_anna_kostkova_1766", "jistebnice_oddani_antonin_smedla_1793"],
              note="Měšťan v Jistebnici čp. 30, manžel Kateřiny, otec Anny Šmedlové roz. Kostkové (* 8. 3. 1766)."),

    267: dict(n="Kateřina Kostková", y="před 1748–?", st="doc",
              f=["× Jan Kostka", "matka Anny Šmedlové roz. Kostkové (* 8. 3. 1766)"], puvod="Jistebnice", bydl="Jistebnice čp. 30",
              r=["jistebnice_krest_anna_kostkova_1766"],
              note="Manželka Jana Kostky v Jistebnici, matka Anny Marie Kostkové (* 8. 3. 1766)."),

    310: dict(n="Josef Schreber", y="† před 1823", st="doc",
              f=["vrchnostenský úředník (Amtmann / hejtman)", "× Klára Schreberová", "† před květnem 1823"],
              zam="vrchnostenský úředník (hejtman)", bydl="Kolín", puvod="Kolín",
              r=["kolin_krest_karolina_harrerova_1823"],
              note="Předek v 8. generaci MUDr. Ludmily Menšíkové (praprapradědeček). Působil jako vrchnostenský úředník (knížecí správce / hejtman). Manžel Kláry z Feldkirchu ve Vorarlbergu a otec Johany Schreberové provdané za kolínského radního Josefa Harrera. V matrice křtu vnučky Karolíny (1823) je uveden jako již zemřelý."),
    311: dict(n="Klára Schreberová", y="před 1800–?", st="doc",
              f=["* Feldkirch (Vorarlberg, Rakousko)", "× Josef Schreber"],
              bydl="Feldkirch, Kolín", puvod="Feldkirch",
              r=["kolin_krest_karolina_harrerova_1823"],
              note="Předek v 8. generaci MUDr. Ludmily Menšíkové (prapraprababička). Pocházela z alpského města Feldkirch ve Vorarlbergu v západním Rakousku. Manželka vrchnostenského úředníka Josefa Schrebera a matka Johany Harrerové roz. Schreberové."),
    340: dict(n="Josef Jarolím", y="27. 3. 1786 – ?", st="doc",
              otec=680, matka=681,
              f=["* 27. 3. 1786 Žleby čp. 33", "× 10. 11. 1811 Žleby čp. 51 (Alžběta Režná)", "mistr ševcovský a podruh ve Žlebech čp. 13 a čp. 52", "otec obuvníka Josefa Jarolíma (* 22. 7. 1812)"],
              zam="mistr ševcovský", bydl="Žleby čp. 13 / čp. 52", puvod="Žleby čp. 33",
              r=["zleby_krest_josef_jarolim_1786", "zleby_oddani_josef_jarolim_1811", "zleby_krest_josef_jarolim_1812", "zleby_oddani_josef_jarolim_1836"],
              note="Pokřtěn 27. 3. 1786 ve Žlebech čp. 33, syn zedníka Františka Jarolíma a Barbory. Mistr ševcovský a podruh ve Žlebech čp. 13 a čp. 52. Dne 10. 11. 1811 se ve Žlebech čp. 51 (26 let) oženil s Alžbětou roz. Režnou. Otec Josefa Jarolíma (* 22. 7. 1812)."),
    341: dict(n="Alžběta Jarolímová", y="15. 12. 1790 – ?", st="doc",
              otec=682, matka=683,
              f=["* 15. 12. 1790 Žleby čp. 13", "× 10. 11. 1811 Žleby čp. 51 (Josef Jarolím)", "dcera řezníka Pavla Režného ze Žlebů čp. 13 a Anny roz. Růžičkové", "matka obuvníka Josefa Jarolíma (* 22. 7. 1812)"],
              roz="Režná", bydl="Žleby čp. 13 / čp. 52", puvod="Žleby čp. 13",
              r=["zleby_krest_alzbeta_rezna_1790", "zleby_oddani_josef_jarolim_1811", "zleby_krest_josef_jarolim_1812", "zleby_oddani_josef_jarolim_1836"],
              note="Pokřtěna 15. 12. 1790 ve Žlebech čp. 13 (porodní bába Anna Jarolímová!), dcera Pavla Režného, řezníka a souseda ze Žlebů čp. 13, a Anny roz. Růžičkové. Dne 10. 11. 1811 se ve Žlebech čp. 51 (20 let) provdala za Josefa Jarolíma."),
    680: dict(n="František Jarolím", y="† před 10. 11. 1811", st="doc",
              otec=1360,
              f=["zedník ve Žlebech čp. 33", "× 1782 Barbora Peláková", "† před 10. 11. 1811", "otec Josefa Jarolíma (* 27. 3. 1786)"],
              zam="zedník", bydl="Žleby čp. 33", puvod="Žleby",
              r=["zleby_oddani_frantisek_jarolim_1782", "zleby_krest_josef_jarolim_1786", "zleby_oddani_josef_jarolim_1811"],
              note="Syn zdejšího podruha Karla Jarolíma, zedník ve Žlebech čp. 33. V roce 1782 (mezi 22. 4. a 11. 8.) se oženil s Barborou, dcerou nádeníka Ondřeje Peláka. V době synova sňatku (10. 11. 1811) již zesnulý."),
    681: dict(n="Barbora Jarolímová", y="před 1768–?", st="doc",
              otec=1362,
              roz="Peláková",
              f=["× 1782 František Jarolím", "matka Josefa Jarolíma (* 27. 3. 1786)"],
              bydl="Žleby čp. 33", puvod="Žleby",
              r=["zleby_oddani_frantisek_jarolim_1782", "zleby_krest_josef_jarolim_1786"],
              note="Dcera nádeníka Ondřeje Peláka. V roce 1782 (mezi 22. 4. a 11. 8.) se ve Žlebech čp. 33 provdala za Františka Jarolíma."),
    1360: dict(n="Karel Jarolím", y="před 1764–?", st="doc",
               f=["podruh ve Žlebech", "otec Františka Jarolíma (× 1782)"],
               zam="podruh", bydl="Žleby", puvod="Žleby",
               r=["zleby_oddani_frantisek_jarolim_1782"],
               note="Podruh ve Žlebech (Inquilinus hujatis), otec zedníka Františka Jarolíma (× 1782 ve Žlebech čp. 33)."),
    1362: dict(n="Ondřej Pelák", y="před 1764–?", st="doc",
               f=["nádeník", "otec Barbory Jarolímové roz. Pelákové (× 1782)"],
               zam="nádeník", puvod="Žleby",
               r=["zleby_oddani_frantisek_jarolim_1782"],
               note="Nádeník (Operarius), otec Barbory Jarolímové roz. Pelákové (× 1782 ve Žlebech čp. 33)."),
    682: dict(n="Pavel Režný", y="před 1773–?", st="doc",
              f=["řezník a soused ve Žlebech čp. 13", "× Anna Růžičková", "otec Alžběty Jarolímové roz. Režné (* 15. 12. 1790)"],
              zam="řezník a soused", bydl="Žleby čp. 13", puvod="Žleby",
              r=["zleby_krest_alzbeta_rezna_1790", "zleby_oddani_josef_jarolim_1811", "zleby_krest_josef_jarolim_1812"],
              note="Řezník a soused ve Žlebech čp. 13, manžel Anny roz. Růžičkové a otec Alžběty Jarolímové roz. Režné (* 15. 12. 1790)."),
    683: dict(n="Anna Režná", y="před 1773–?", st="doc",
              f=["× Pavel Režný", "matka Alžběty Jarolímové roz. Režné (* 15. 12. 1790)"],
              roz="Růžičková", bydl="Žleby čp. 13", puvod="Žleby",
              r=["zleby_krest_alzbeta_rezna_1790", "zleby_krest_josef_jarolim_1812"],
              note="Rozená Růžičková, manželka řezníka Pavla Režného ze Žlebů čp. 13 a matka Alžběty Jarolímové roz. Režné (* 15. 12. 1790)."),
    342: dict(n="Josef Táborský", y="cca 1786 – 24. 5. 1846", st="doc",
              f=["měšťan a soused ve Žlebech čp. 7", "× Anna Holubková", "evangelík helvetského vyznání", "† 24. 5. 1846 Žleby čp. 7 (60 let)"],
              bydl="Žleby čp. 7 / čp. 126",
              r=["zleby_oddani_josef_jarolim_1836", "zleby_umrti_josef_taborsky_1846", "zleby_krest_jan_jarolim_1863", "zleby_krest_emilie_jarolimova_1899"],
              note="Měšťan a soused ve Žlebech čp. 7, manžel Anny roz. Holubkové z Hostovlic čp. 18, evangelík helvetského vyznání; zemřel 24. 5. 1846 ve věku 60 let na zatvrdnutí jater. Doložen také v oddacím zápisu dcery Kateřiny (1836) a křestních zápisech vnuka Jana a pravnučky Emilie Jarolímových."),
    343: dict(n="Anna Táborská", y="", st="doc",
              f=["rozená Holubková, dcera sedláka Mikuláše Holubka z Hostovlic čp. 18", "× Josef Táborský", "matka Kateřiny Jarolímové roz. Táborské (* 28. 10. 1812)"],
              roz="Holubková", bydl="Žleby čp. 7", puvod="Hostovlice čp. 18",
              r=["zleby_oddani_josef_jarolim_1836"],
              note="Dcera sedláka Mikuláše Holubka z Hostovlic čp. 18, manželka žlebského souseda Josefa Táborského a matka Kateřiny Jarolímové roz. Táborské (* 28. 10. 1812)."),

    344: dict(n="Jiří Havel", y="† před 17. 11. 1811", st="doc",
              f=["z Dolní Krupé", "† před 17. 11. 1811", "otec krejčího Martina Havla"],
              bydl="Dolní Krupá",
              r=["krupa_oddani_martin_havel_1811"],
              note="Otec krejčího Martina Havla z Dolní Krupé; v době synova sňatku (17. 11. 1811) již zesnulý."),

    346: dict(n="Josef Dolanský", y="† před 17. 11. 1811", st="doc",
              f=["z Dolní Krupé čp. 22", "× Anna", "† před 17. 11. 1811", "otec Magdaleny provdané Havlové (* 1785)"],
              bydl="Dolní Krupá čp. 22", puvod="Dolní Krupá čp. 22",
              r=["krupa_krest_magdalena_dolanska_1785", "krupa_oddani_martin_havel_1811"],
              note="Otec Magdaleny Dolanské (* 29. 4. 1785 v Dolní Krupé čp. 22); v době dceřina sňatku s Martinem Havlem (17. 11. 1811) již zesnulý."),

    347: dict(n="Anna Dolanská", y="", st="doc",
              f=["z Dolní Krupé čp. 22", "× Josef Dolanský", "matka Magdaleny provdané Havlové (* 1785)"],
              bydl="Dolní Krupá čp. 22", puvod="Dolní Krupá",
              r=["krupa_krest_magdalena_dolanska_1785"],
              note="Matka Magdaleny Dolanské (* 29. 4. 1785 v Dolní Krupé čp. 22), manželka Josefa Dolanského."),

    350: dict(n="Josef Hoffmann", y="cca 1763 – ?", st="doc",
              f=["školní učitel v Pohledu (Frauenthal) čp. 7", "× 29. 9. 1793 Pohled čp. 7 Monika Risslová (30 let)"],
              zam="školní učitel", bydl="Pohled (Frauenthal) čp. 7",
              r=["pohled_oddani_josef_hoffmann_1793", "pohled_krest_josefa_hoffmannova_1794"],
              note="Školní učitel (Schullehrer) v Pohledu (Frauenthal) čp. 7. Dne 29. 9. 1793 se tamtéž ve věku 30 let (* cca 1763) oženil s Monikou roz. Risslovou; otec Josefy Hoffmannové provdané Jeřábkové (* 1794)."),
    351: dict(n="Monika Risslová", y="cca 1767 – ?", st="doc",
              f=["× 29. 9. 1793 Pohled čp. 7 Josef Hoffmann (26 let)"],
              roz="Risslová", bydl="Pohled (Frauenthal) čp. 7",
              r=["pohled_oddani_josef_hoffmann_1793", "pohled_krest_josefa_hoffmannova_1794"],
              note="Manželka učitele Josefa Hoffmanna v Pohledu (Frauenthal) čp. 7, za nějž se provdala 29. 9. 1793 ve věku 26 let (* cca 1767). Matka Josefy Hoffmannové provdané Jeřábkové (* 1794)."),

    352: dict(n="František Holánek", y="", st="fam",

              f=["× 1. 2. 1791 Křižanov 37 Mariana Žundálková"], bydl="Křižanov", r=[], note="Údaje z rodinného stromu PDF a exportu Geni / MyHeritage."),

    354: dict(n="Jan Sláma", y="cca 1753 – 1. 2. 1828", st="doc",
              f=["* cca 1753", "mistr tesařský a domkař ve Starém Ransku čp. 33", "syn † Jana Slámy, domkaře ze Sopot", "× 3. 2. 1783 Ransko čp. 9 Alžběta Dymáčková", "† 1. 2. 1828 Staré Ransko čp. 33 (pohřben 3. 2., 75 let, věkem)"],
              zam="mistr tesařský a domkař", bydl="Staré Ransko čp. 33", puvod="Sopoty",
              r=["ransko_oddani_jan_slama_1783", "ransko_krest_jan_holanek_1820", "ransko_umrti_jan_slama_1828", "ransko_umrti_alzbeta_slamova_1838"],
              note="Mistr tesařský a domkař ve Starém Ransku čp. 33, syn zemřelého domkaře Jana Slámy ze Sopot. Dne 3. 2. 1783 se v Ransku čp. 9 oženil s Alžbětou roz. Dymáčkovou. Zemřel 1. 2. 1828 ve Starém Ransku čp. 33 ve věku 75 let (* cca 1753) sešlostí věkem (pohřben 3. 2., sign. 8327, pag. 198, sn. 103)."),

    355: dict(n="Alžběta Dymáčková", y="cca 1754 – 13. 3. 1838", st="doc",
              f=["dcera † Karla Dymáčka, železáře z Ranska", "× 3. 2. 1783 Ransko čp. 9 Jan Sláma", "† 13. 3. 1838 Staré Ransko čp. 33 (84 let)"],
              roz="Dymáčková", bydl="Staré Ransko čp. 33", puvod="Staré Ransko",
              r=["ransko_oddani_jan_slama_1783", "ransko_umrti_alzbeta_slamova_1838", "ransko_krest_jan_holanek_1820"],
              note="Dcera zemřelého železáře Karla Dymáčka z Ranska. Dne 3. 2. 1783 se v Ransku čp. 9 provdala za Jana Slámu ze Sopot. Zemřela jako vdova 13. 3. 1838 ve Starém Ransku čp. 33 ve věku 84 let."),

    356: dict(n="Matouš Hlaváček", y="† před 1837", st="doc",
              f=["sedlák v Markvarci čp. 8 (panství Černovice)", "× Anna Plesnivá", "† před 7. 4. 1837"],
              zam="sedlák v Markvarci čp. 8", bydl="Markvarec čp. 8 (panství Černovice)", puvod="Markvarec",
              r=["ransko_krest_vojtech_hlavacek_1837"],
              note="Předek v 8. generaci (č. 356), sedlák v Markvarci čp. 8 na panství Černovice v kraji Táborském. Doložen v křestním zápisu vnuka Vojtěcha Hlaváčka (* 6. 4. 1837 ve Starém Ransku) jako † Matouš Hlaváček."),

    357: dict(n="Anna Plesnivá", y="† před 1837", st="doc",
              f=["dcera Matěje Plesnivého, sedláka z Markvarce čp. 9", "× Matouš Hlaváček", "† před 7. 4. 1837"],
              bydl="Markvarec čp. 8 (dříve čp. 9)", puvod="Markvarec čp. 9 (panství Černovice)",
              r=["ransko_krest_vojtech_hlavacek_1837"],
              note="Předkyně v 8. generaci (č. 357), dcera Matěje Plesnivého, sedláka z Markvarce čp. 9 (panství Černovice, kraj Táborský). Doložena v křestním zápisu vnuka Vojtěcha Hlaváčka (* 6. 4. 1837 ve Starém Ransku)."),

    358: dict(n="Josef Heisler", y="", st="doc",
              f=["podruh a nádeník v Matějovicích čp. 14", "× † Rosalie Haurová"],
              zam="podruh a nádeník v Matějovicích čp. 14", bydl="Matějovice čp. 14 (panství Bystřické, kraj Jihlavský na Moravě)", puvod="Matějovice / Františkodol",
              r=["ransko_krest_vojtech_hlavacek_1837"],
              note="Předek v 8. generaci (č. 358), podruh a nádeník ve vsi Matějovicích čp. 14 na panství Bystřickém v kraji Jihlavském na Moravě (v rodinném stromu PDF uváděn ve Františkodole). Doložen v křestním zápisu vnuka Vojtěcha Hlaváčka (* 6. 4. 1837 ve Starém Ransku)."),

    359: dict(n="Rosalie Haurová", y="† před 1837", st="doc",
              f=["dcera Jana Haura, sklenáře z Gründelhütten v Horních Rakousích", "× Josef Heisler", "† před 7. 4. 1837"],
              bydl="Matějovice čp. 14", puvod="Gründelhütten (Horní Rakousy)",
              r=["ransko_krest_vojtech_hlavacek_1837"],
              note="Předkyně v 8. generaci (č. 359), dcera sklenáře Jana Haura z Gründelhütten v Horních Rakousích. Doložena v křestním zápisu vnuka Vojtěcha Hlaváčka (* 6. 4. 1837 ve Starém Ransku) jako † manželka Josefa Heislera."),

    360: dict(n="Vojtěch Šíma", y="† před 18. 1. 1807", st="doc",
              f=["† před 18. 1. 1807", "otec Tomáše Šímy (* cca 1774–1777)"], bydl="Staré Ransko", r=["olesenka_oddani_tomas_sima_1807"], note="Doložen jako již zemřelý otec ženicha Tomáše Šímy v oddacím zápisu v Olešence čp. 25 dne 18. 1. 1807."),

    362: dict(n="Ondřej Halík", y="asi 1748–1828", st="doc",
              f=["* asi 1748", "sedlák a starý hospodář na výměnku v Olešence (Volešné) čp. 25", "× Kateřina Dušková", "† 11. 9. 1828 Olešenka čp. 25 (80 let, pohřben 13. 9., záducha?)"],
              zam="sedlák, hospodář na výměnku", bydl="Olešenka (Volešná) čp. 25", puvod="Olešenka čp. 25",
              r=["olesenka_krest_marie_halikova_1785", "olesenka_oddani_tomas_sima_1807", "ransko_krest_jan_sima_1837", "olesenka_umrti_ondrej_halik_1828"],
              note="Sedlák a starý hospodář na výměnku v Olešence (Volešná) čp. 25 na panství Polná/Přibyslav. Doložen v křestním zápisu dcery Marie Anny (* 6. 2. 1785), v jejím oddacím zápisu (18. 1. 1807) i ve vlastním úmrtním zápisu (11. 9. 1828, ve věku 80 let)."),

    363: dict(n="Kateřina Dušková", y="asi 1745–1826", st="doc",
              f=["* asi 1745", "sedlka a stará hospodyně v Olešence čp. 25", "× Ondřej Halík", "† 13. 10. 1826 Olešenka čp. 25 (81 let, pohřbena 15. 10., souchotiny)", "matka Marie Anny Halíkové (* 6. 2. 1785)"],
              zam="sedlka, stará hospodyně", bydl="Olešenka čp. 25", puvod="Olešenka",
              r=["olesenka_krest_marie_halikova_1785", "olesenka_umrti_katerina_halikova_1826"],
              note="Manželka sedláka Ondřeje Halíka v Olešence čp. 25; doložena v křestním zápisu dcery Marie Anny dne 6. 2. 1785 i ve vlastním úmrtním zápisu (13. 10. 1826, ve věku 81 let)."),

    366: dict(n="Jan Králíček", y="† před 1837", st="doc",
              f=["krejčí v Jindřichově Hradci", "† před 31. 1. 1837"],
              zam="krejčí v Jindřichově Hradci", bydl="Jindřichův Hradec", puvod="Jindřichův Hradec",
              r=["ransko_oddani_matej_sima_1837", "ransko_krest_jan_sima_1837"],
              note="Předek v 8. generaci (č. 366), krejčí v Jindřichově Hradci. Doložen jako † otec Karoliny Benové roz. Králíčkové v oddacím zápisu vnučky Františky Šímové (31. 1. 1837) i v křestním zápisu pravnuka Jana Křt. Šímy (6. 3. 1837)."),
    382: dict(n="Josef Řehák", y="cca 1800 – 17. 7. 1868", st="doc",
              f=["domkař v Chlumu čp. 120", "× Anna Bártová", "† 17. 7. 1868 Chlum čp. 120 (68 let)"],
              zam="domkař v Chlumu čp. 120", bydl="Chlum čp. 120", puvod="Chlum",
              r=["chlum_umrti_josef_rehak_1868", "chlum_krest_frantiska_podrouzkova_1854", "chlum_krest_aloisie_pospichalova_1875"],
              note="Předek Jana Menšíka v 8. generaci (č. 382), domkař v Chlumu čp. 120 (panství Rychmburk). Manžel Anny roz. Bártové ze Slouče čp. 2 a otec Antonie Podroužkové roz. Řehákové. Zemřel 17. 7. 1868 v Chlumu čp. 120 ve věku 68 let (* cca 1800). V matrikách uváděn též jako Josef Řeháček."),

    # 8. generace – doplněno z GEDCOM (353)

    353: dict(n='Mariana Žundálková', y='1764–1802', st='mh',

             f=['* 13. 8. 1764 Kundratice', '× 1. 2. 1791 Křižanov 37 František Holánek', '† 19. 10. 1802 Křižanov 37'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),



    508: dict(n="Josef Ouzký", y="* cca 1767 – † 5. 3. 1845", st="doc",
              f=["* cca 1767", "baráčník a výměnkář v Hradišťku čp. 12, 22 a 34", "× Anna Novotná", "† 5. 3. 1845 Hradišťko čp. 34 (78 let)"],
              zam="baráčník a výměnkář", bydl="Hradišťko čp. 12 / 22 / 34", puvod="Hradišťko",
              r=["hradistko_krest_jiri_ouzky_1813", "hradistko_umrti_anna_ouzka_1838", "hradistko_umrti_josef_ouzsky_1845", "koncice_krest_anna_ouzka_1848"],
              note="Baráčník v Hradišťku čp. 12, 22 a 34, manžel Anny roz. Novotné z Končic a otec Jiřího Ouzkého (* 1813). Zemřel jako vdovec a výměnkář 5. 3. 1845 v Hradišťku čp. 34 ve věku 78 let (* cca 1767)."),

    509: dict(n="Anna Novotná", y="* cca 1778 – † 21. 7. 1838", st="doc",
              f=["* cca 1778, Končice", "dcera Jana Novotného z Končic čp. 29", "× Josef Ouzký", "† 21. 7. 1838 Hradišťko čp. 34 (60 let)"],
              roz="Novotná", bydl="Hradišťko čp. 12 / 22 / 34", puvod="Končice čp. 1 / 29",
              r=["hradistko_krest_jiri_ouzky_1813", "hradistko_umrti_anna_ouzka_1838", "koncice_krest_anna_ouzka_1848"],
              note="Dcera Jana Novotného z Končic (v úmrtním zápise čp. 29, u křtu vnučky r. 1848 uváděna z čp. 1), manželka baráčníka Josefa Ouzkého z Hradišťka a matka Jiřího Ouzkého (* 1813). Zemřela 21. 7. 1838 v Hradišťku čp. 34 ve věku 60 let (* cca 1778)."),

    510: dict(n="Jiří Daníček", y="cca 1779–15. 7. 1849", st="doc",
              f=["* cca 1779–1780", "× 7. 2. 1809 Zbraň čp. 10 (Magdalena Černá)", "† 15. 7. 1849, Končice čp. 12 (ve věku 70 let)"],
              zam="půlsedlák a baráčník v Končicích čp. 38 a 12", bydl="Končice čp. 38 / 12", puvod="Končice",
              r=["zbran_oddani_jiri_danicek_1809", "koncice_krest_barbora_danickova_1809", "koncice_krest_anna_ouzka_1848", "koncice_umrti_jiri_danicek_1849", "koncice_oddani_josef_mestanek_1883", "koncice_krest_marie_mestankova_1885"],
              note="Půlsedlák v Končicích čp. 38 a později baráčník a výměnkář v Končicích čp. 12. Dne 7. 2. 1809 se ve Zbrani čp. 10 (ve věku 29 let, zapsán jako Wlaníček) oženil s Magdalenou roz. Černou ze Zbraně; otec Barbory provdané Ouzké (* 1809) a pradědeček Kateřiny provdané Měšťánkové. Zemřel 15. 7. 1849 v Končicích čp. 12 (zapsán jako Waníček) ve věku 70 let."),

    511: dict(n="Magdalena Černá", y="cca 1787–?", st="doc",
              otec=1022,
              f=["* cca 1787", "× 7. 2. 1809 Zbraň čp. 10 (Jiří Daníček)", "dcera Jana Černého, baráčníka ze Zbraně čp. 10"],
              roz="Černá", bydl="Končice čp. 38 / 12", puvod="Zbraň čp. 10",
              r=["zbran_oddani_jiri_danicek_1809", "koncice_krest_barbora_danickova_1809", "koncice_krest_anna_ouzka_1848"],
              note="Dcera baráčníka Jana Černého ze Zbraně čp. 10, narozena kolem r. 1787. Dne 7. 2. 1809 se ve Zbrani čp. 10 (ve věku 22 let) provdala za Jiřího Daníčka z Končic čp. 38; matka Barbory provdané Ouzké (* 1809)."),



    # 9. generace (488–491, 704–711)

    448: dict(n="Jan Krejsek", y="před 1750 – † před 1777", st="doc",
              f=["sedlák (Bauer) v Blažkově čp. 26", "† před 19. 11. 1777", "otec Václava Krejska (* cca 1769)"],
              zam="sedlák v Blažkově", bydl="Blažkov čp. 26", puvod="Blažkov",
              r=["blazkov_oddani_vaclav_krejsek_1793"],
              note="Sedlák (Bauer) v Blažkově čp. 26, otec evangelického sedláka Václava Krejska (oddán 5. 2. 1793). Zemřel před 19. 11. 1777, kdy se vdova po něm v čp. 26 podruhé provdala za Jana Aulehlu (detail/7349 sn. 63)."),

    450: dict(n="František Magel (Stehlík)", y="před 1750 – † před 1793", st="doc",
              f=["mlynář v Dolní Zvoli", "† před 5. 2. 1793", "otec Anny Krejskové roz. Maglové / Stehlíkové (* cca 1769)"],
              zam="mlynář v Dolní Zvoli", bydl="Dolní Zvole", puvod="Dolní Zvole",
              r=["blazkov_oddani_vaclav_krejsek_1793"],
              note="Mlynář v Dolní Zvoli (Müller untere Zwolla), zemřel před 5. 2. 1793. V oddacím zápisu dcery Anny (1793) zapsán jako František Magel; v indexu Zvole i u sňatku vnuka 1825 je dcera uváděna jako Stehlíková (alias / příjmení po mlýně)."),

    452: dict(n="Tomáš Procházka", y="před 1750–?", st="doc",
              f=["z Prosetína", "otec Václava Procházky (* cca 1769)"],
              bydl="Prosetín", puvod="Prosetín",
              r=["josefsdorf_oddani_vaclav_prochazka_1797"],
              note="Pocházel z Prosetína (evangelický sbor Prosetín), otec Václava Procházky (oddán 4. 5. 1797 v Josefově čp. 5)."),

    456: dict(n="Jan Hamřík", y="před 1760–?", st="doc",
              otec=912,
              f=["× 1. 9. 1778 Blažkov čp. 14 (Emerenciana Wenigerová)", "svobodník (Libertinus / Freygärtner) v Blažkově čp. 14", "syn Jana Hamříka st., svobodníka z Blažkova"],
              zam="svobodník (Libertinus) v Blažkově čp. 14", bydl="Blažkov čp. 14", puvod="Blažkov",
              r=["blazkov_oddani_jan_hamrik_1778", "blazkov_krest_frantisek_hamrik_1780", "blazkov_oddani_vaclav_krejsek_1793", "zvole_oddani_frantisek_hamrik_1802"],
              note="Svobodník (Libertinus / Freygärtner) v Blažkově čp. 14, syn svobodníka Jana Hamříka st. Dne 1. 9. 1778 se s dispenzí od 4. stupně příbuzenství oženil s Emerencianou Wenigerovou z Horní Rožičky; r. 1793 svědek na svatbě Václava Krejska (#224)."),

    457: dict(n="Emerenciana Hamříková", y="před 1762–?", st="doc",
              otec=914,
              f=["× 1. 9. 1778 Blažkov čp. 14 (Jan Hamřík)", "dcera Josefa Wenigera, svobodníka z Horní Rožičky", "matka Františka Hamříka st. (~ 24. 11. 1780)"],
              roz="Wenigerová", bydl="Blažkov čp. 14", puvod="Horní Rožička",
              r=["blazkov_oddani_jan_hamrik_1778", "blazkov_krest_frantisek_hamrik_1780"],
              note="Dcera svobodníka Josefa Wenigera z Horní Rožičky. Dne 1. 9. 1778 oddána v Blažkově čp. 14 s Janem Hamříkem (s dispenzí od 4. stupně příbuzenství rovného)."),

    458: dict(n="Václav Maučka", y="před 1762 – † před 1827", st="doc",
              f=["× Veronika Homoláková", "mlynář v Dolní Zvoli čp. 65", "† před 14. 10. 1827", "otec Terezie Hamříkové roz. Maučkové (* cca 1784)"],
              zam="mlynář v Dolní Zvoli čp. 65", bydl="Dolní Zvole čp. 65", puvod="Zvole čp. 65",
              r=["zvole_krest_jan_maucka_1791", "zvole_oddani_frantisek_hamrik_1802", "blazkov_krest_frantisek_hamrik_1827"],
              note="Evangelický mlynář na mlýně v Dolní Zvoli čp. 65 (Unterzwolla Nro 65), manžel Veroniky roz. Homolákové, otec Terezie provdané Hamříkové (1802). Při křtu vnuka Františka v říjnu 1827 již uveden jako zemřelý (abgelebt)."),

    459: dict(n="Veronika Maučková", y="před 1764–?", st="doc",
              f=["× Václav Maučka", "mlynářka v Dolní Zvoli čp. 65", "matka Terezie Hamříkové roz. Maučkové (* cca 1784)"],
              roz="Homoláková", bydl="Dolní Zvole čp. 65", puvod="Dolní Zvole čp. 65",
              r=["zvole_krest_jan_maucka_1791", "blazkov_krest_josefa_misnickova_1790"],
              note="Manželka mlynáře Václava Maučky v Dolní Zvoli čp. 65 (doložena jako Veronika geborne Homolagin při křtu syna Jana 4. 1. 1791; kmotrou Josefy Macháčkové/Mišníčkové 1790)."),

    460: dict(n="Jan Falský", y="před 1775–?", st="doc",
              f=["hostinský (Wirth) ve Zvoli čp. 10", "otec Františka Falského (* cca 1794)"],
              zam="hostinský ve Zvoli čp. 10", bydl="Zvole čp. 10", puvod="Zvole čp. 10",
              r=["blazkov_oddani_frantisek_falsky_1819"],
              note="Hostinský (Wirth) ve Zvoli čp. 10, otec svobodníka a hostinského Františka Falského (oddán 27. 2. 1819 v Blažkově). Do Zvole čp. 10 přišel po r. 1793–1797 (v indexu zemřelých Zvole uveden Jan Falský r. 1840)."),

    462: dict(n="Ignác Mišníček (Macháček)", y="před 1768 – † před 1819", st="doc",
              f=["× Viktorie Erdmannová", "svobodník (Freysaß) v Blažkově čp. 28", "† před 27. 2. 1819", "otec Kateřiny Falské roz. Mišníčkové (~ 5. 6. 1788)"],
              zam="svobodník v Blažkově čp. 28", bydl="Blažkov čp. 28", puvod="Blažkov čp. 28",
              r=["blazkov_krest_katerina_misnickova_1788", "blazkov_krest_josefa_misnickova_1790", "zvole_krest_jan_maucka_1791", "blazkov_oddani_frantisek_falsky_1819"],
              note="Evangelický svobodník (Freysaß) v Blažkově čp. 28, manžel Viktorie roz. Erdmannové; v křestních matrikách dětí 1788–1791 (a jako kmotr Jana Maučky 1791) zapsán jako Ignác Macháček, v oddací matrice dcery 1819 jako + Ignác Mišníček. Zemřel před 27. 2. 1819."),

    463: dict(n="Viktorie Mišníčková (Macháčková)", y="před 1768–?", st="doc",
              f=["× Ignác Mišníček (Macháček)", "matka Kateřiny Falské roz. Mišníčkové (~ 5. 6. 1788)"],
              roz="Erdmannová", bydl="Blažkov čp. 28", puvod="Blažkov čp. 28",
              r=["blazkov_krest_katerina_misnickova_1788", "blazkov_krest_josefa_misnickova_1790"],
              note="Manželka svobodníka Ignáce Macháčka / Mišníčka v Blažkově čp. 28 (při křtu dcery Josefy 15. 8. 1790 a syna Josefa 7. 9. 1791 výslovně zapsána jako Viktoria geborne Erdmanin)."),

    480: dict(n="Václav Černý", y="† před 1826", st="doc",
              f=["kovář ve vsi Dusy/Duby čp. 4 (panství Sedlec)", "† před 31. 1. 1826"],
              zam="kovář", bydl="Dusy/Duby čp. 4 (panství Sedlec)", puvod="Dusy/Duby čp. 4",
              r=["zizelice_oddani_vaclav_cerny_1826"],
              note="Přímý předek v 8. generaci (č. 480), kovář ze vsi Dusy (nebo Duby) čp. 4 na panství Sedlec. Otec Václava Černého (* cca 1797–1798). Zemřel před 31. 1. 1826."),

    482: dict(n="Jan Šiška", y="", st="doc",
              f=["kovářský tovaryš a mistr kovářský v Žiželicích čp. 1, 103 a 119", "× Barbora Lišková"],
              zam="mistr kovářský v Žiželicích", bydl="Žiželice čp. 1 / 103 / 119", puvod="Žiželice",
              r=["zizelice_krest_anna_siskova_1805", "zizelice_oddani_vaclav_cerny_1826"],
              note="Přímý předek v 8. generaci (č. 482), kovářský tovaryš (1805 v čp. 1) a později mistr kovářský v Žiželicích čp. 103 a 119. Manžel Barbory roz. Liškové a otec Anny provdané Černé (* 1805)."),

    483: dict(n="Barbora Lišková", y="", st="doc",
              otec=966,
              f=["* Žiželice", "× Jan Šiška", "dcera tkadlece Františka Lišky ze Žiželic"],
              roz="Lišková", bydl="Žiželice čp. 1", puvod="Žiželice",
              r=["zizelice_krest_anna_siskova_1805"],
              note="Přímá předkyně v 8. generaci (č. 483), dcera zemřelého tkadlce Františka Lišky ze Žiželic. Manželka kováře Jana Šišky a matka Anny provdané Černé (* 1805)."),

    488: dict(n="Matěj Hromada", y="9. 3. 1763 – 20. 4. 1843", st="doc",
              f=["* 9. 3. 1763 Vyšehořovice (křest 10. 3.)", "× Magdalena Burianková", "† 20. 4. 1843 Vyšehořovice čp. 22 (udáno 75 let)"], zam="rychtář a gruntovník ve Vyšehořovicích čp. 22",
              puvod="Vyšehořovice", bydl="Vyšehořovice čp. 7 a 22",
              r=["vysehorovice_krest_matej_hromada_1763", "vysehorovice_krest_vaclav_hromada_1793", "vysehorovice_oddani_vaclav_hromada_1817", "vysehorovice_krest_vaclav_hromada_1832", "vysehorovice_umrti_matej_hromada_1843"],
              note="Rychtář a gruntovník ve Vyšehořovicích čp. 7 a 22 na kounickém panství. Narozen 9. 3. 1763 ve Vyšehořovicích (pokřtěn 10. 3.) jako syn sedláka Václava Hromady a Anny. Otec gruntovníka Václava Hromady st. (* 1793). Zemřel jako bývalý rychtář a výměnkář 20. 4. 1843 ve Vyšehořovicích čp. 22 (udáno 75 let, skutečný věk 80 let)."),

    489: dict(n="Magdalena Hromadová", y="cca 1758 – 11. 10. 1833", st="doc",
              f=["* cca 1758 Chýšť čp. 10", "× Matěj Hromada", "† 11. 10. 1833 Vyšehořovice čp. 22 (75 let, souchotiny)"],
              roz="Burianková", puvod="Chýšť čp. 10", bydl="Vyšehořovice čp. 7 a 22",
              r=["vysehorovice_krest_vaclav_hromada_1793", "vysehorovice_krest_vaclav_hromada_1832", "vysehorovice_umrti_magdalena_hromadova_1833"],
              note="Dcera Matěje Burianka z Chýště čp. 10 na panství Chlumec nad Cidlinou. Manželka rychtáře a gruntovníka Matěje Hromady z Vyšehořovic čp. 22. Zemřela 11. 10. 1833 ve Vyšehořovicích čp. 22 jako manželka výměnkáře Matěje Hromady ve věku 75 let na souchotiny (pohřbena 13. 10. 1833)."),

    490: dict(n="Jan Jirkovský", y="~ 16. 5. 1750 – † 5. 10. 1839", st="doc",
              otec=980, matka=981,
              f=["~ 16. 5. 1750 Vyšehořovice (pokřtěn v Kounicích)", "syn Jiříka Jirkovského a Alžběty", "× Alžběta Špačková", "† 5. 10. 1839 Vyšehořovice čp. 25 (udáno 80 let, ve skutečnosti 89 let)"],
              zam="výminkář ve Vyšehořovicích čp. 25", puvod="Vyšehořovice", bydl="Vyšehořovice čp. 25",
              r=["bristvi_krest_jan_jirkovsky_1750", "vysehorovice_oddani_vaclav_hromada_1817", "vysehorovice_krest_vaclav_hromada_1832", "vysehorovice_umrti_jan_jirkovsky_1839"],
              note="Hospodář a výminkář ve Vyšehořovicích čp. 25 na kounickém panství, pokřtěn 16. 5. 1750 jako Jan Nepomucký, syn Jiříka Jirkovského a Alžběty z Vyšehořovic; otec Alžběty Hromadové roz. Jirkovské (* cca 1799). Zemřel 5. 10. 1839 ve Vyšehořovicích čp. 25 (udán věk 80 let, ve skutečnosti 89 let)."),

    491: dict(n="Alžběta Jirkovská", y="", st="doc",
              f=["× Jan Jirkovský"],
              roz="Špačková", puvod="Úhonice", bydl="Vyšehořovice čp. 25",
              r=["vysehorovice_krest_vaclav_hromada_1832"],
              note="Pocházela z Úhonic, manželka Jana Jirkovského, výminkáře ve Vyšehořovicích čp. 25."),

    498: dict(n="Matěj Šafářík", y="~ 20. 2. 1743 – po 1785", st="doc",
              otec=996, matka=997,
              f=["~ 20. 2. 1743 Pučery (fara Solopysky)", "× 29. 10. 1769 Solopysky / Pučery (Dorota Mašínová)", "syn Josefa Šafáře a Marie Magdaleny z Pučer"],
              zam="pololáník v Pučerech čp. 19", puvod="Pučery", bydl="Pučery čp. 19",
              r=["pucery_krest_matej_safarik_1743", "pucery_oddani_matej_safarik_1769", "pucery_krest_barbora_safarikova_1785", "pucery_oddani_jakub_sedlacek_1804"],
              note="Pololáník v Pučerech čp. 19 (panství Zásmuky), syn Josefa Šafáře (Šafáříka) a Marie Magdaleny. Pokřtěn 20. 2. 1743 v Solopyskách. Dne 29. 10. 1769 se v Solopyskách oženil s Dorotou Mašínovou z Pučer. Otec Barbory provdané Sedláčkové, podruhé Měšťánkové (* 1785)."),

    499: dict(n="Dorota Šafáříková", y="před 1752 – po 1785", st="doc",
              otec=998,
              f=["× 29. 10. 1769 Solopysky / Pučery (Matěj Šafářík)", "dcera Jana Mašína z Pučer"],
              roz="Mašínová", puvod="Pučery", bydl="Pučery čp. 19",
              r=["pucery_oddani_matej_safarik_1769", "pucery_krest_barbora_safarikova_1785"],
              note="Dcera Jana Mašína (Maška) z Pučer, poddaná panství zásmuckému. Dne 29. 10. 1769 se v Solopyskách provdala za Matěje Šafáříka z Pučer."),

    500: dict(n="Jan Kos", y="", st="doc",
              f=["× Kateřina Fukalková"],
              zam="tovaryš tesařský a baráčník ve Svrabově čp. 35", puvod="Svrabov (panství Černokostelecké)", bydl="Svrabov čp. 35",
              r=["bojiste_oddani_vaclav_kos_1835", "bojiste_krest_barbora_kosova_1835"],
              note="Tovaryš tesařský a baráčník ve vsi Svrabov (dnešní Svatbín u Kostelce nad Černými lesy) čp. 35 na panství Černokosteleckém v kraji Kouřimském. Manžel Kateřiny roz. Fukalkové a otec tovaryše tesařského Václava Kosa."),

    501: dict(n="Kateřina Kosová", y="", st="doc",
              f=["× Jan Kos"],
              roz="Fukalková", puvod="Škvorec čp. 9 (panství Černokostelecké)", bydl="Svrabov čp. 35",
              r=["bojiste_oddani_vaclav_kos_1835", "bojiste_krest_barbora_kosova_1835"],
              note="Dcera Tomáše Fúkalky, baráčníka ze Škvorce čp. 9 na panství Černokosteleckém. Manželka Jana Kosa, tovaryše tesařského a baráčníka ze Svrabova čp. 35 a matka Václava Kosa."),

    502: dict(n="Melichar Kollář", y="† před 1835", st="doc",
              f=["† před 1835", "× Anna Pomyjová"],
              zam="baráčník v Pečkách čp. 55", puvod="Pečky", bydl="Pečky čp. 55",
              r=["bojiste_oddani_vaclav_kos_1835", "bojiste_krest_barbora_kosova_1835"],
              note="Baráčník v Pečkách (Červené Pečky) čp. 55 na panství Pečky v kraji Čáslavském, zemřel před lednem 1835. Manžel Anny roz. Pomyjové z Peček čp. 52 a otec Marie provdané Kosové."),

    503: dict(n="Anna Kollářová", y="", st="doc",
              f=["× Melichar Kollář"],
              roz="Pomyjová", puvod="Pečky čp. 52", bydl="Pečky čp. 55",
              r=["bojiste_oddani_vaclav_kos_1835", "bojiste_krest_barbora_kosova_1835"],
              note="Dcera Jana Pomyje, chalupníka z Peček čp. 52 na panství Pečky. Manželka baráčníka Melichara Kolláře z Peček čp. 55 a matka Marie provdané Kosové."),

    1002: dict(n="Tomáš Fúkalka", y="", st="doc",
               f=[], zam="baráčník ve Škvorci čp. 9",
               puvod="Škvorec čp. 9 (panství Černokostelecké)", bydl="Škvorec čp. 9",
               r=["bojiste_oddani_vaclav_kos_1835"],
               note="Baráčník ve Škvorci čp. 9 na panství Černokosteleckém, otec Kateřiny Kosové roz. Fukalkové."),

    1006: dict(n="Jan Pomyje", y="", st="doc",
               f=[], zam="chalupník v Pečkách čp. 52",
               puvod="Pečky čp. 52 (panství Pečky)", bydl="Pečky čp. 52",
               r=["bojiste_oddani_vaclav_kos_1835"],
               note="Chalupník v Pečkách (Červené Pečky) čp. 52 na panství Pečky, otec Anny Kollářové roz. Pomyjové."),

    996: dict(n="Josef Šafářík", y="", st="doc",
              f=["soused v Pučerech", "× Marie Magdalena"], puvod="Pučery", bydl="Pučery",
              r=["pucery_krest_matej_safarik_1743", "pucery_oddani_matej_safarik_1769"],
              note="Soused v Pučerech na panství zásmuckém, manžel Marie Magdaleny, otec Matěje Šafáříka (* 1743)."),

    997: dict(n="Marie Magdalena Šafáříková", y="", st="doc",
              f=["× Josef Šafářík"], puvod="Pučery", bydl="Pučery",
              r=["pucery_krest_matej_safarik_1743"],
              note="Manželka Josefa Šafáře (Šafáříka), souseda v Pučerech, matka Matěje Šafáříka (* 1743)."),

    998: dict(n="Jan Mašín", y="? – před 1785", st="doc",
              f=["z Pučer", "† před 11. 4. 1785"], puvod="Pučery", bydl="Pučery",
              r=["pucery_oddani_matej_safarik_1769", "pucery_krest_barbora_safarikova_1785"],
              note="Obyvatel v Pučerech (uváděn jako Mašín / Mašek), otec Doroty provdané Šafáříkové (∞ 1769). Při křtu vnučky Barbory v dubnu 1785 již uváděn jako zemřelý."),

    704: dict(n='Václav Holánek', y='1726–1787', st='mh',

             f=['* 23. 9. 1726 Křižanov', '× 10. 11. 1754 Křižanov Judita Holánková', '† 23. 11. 1787 Křižanov 37'],

             zam='kovář', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    705: dict(n='Judita Holánková', y='1734–1809', st='mh',

             f=['* 19. 10. 1734 Jívoví', '× 10. 11. 1754 Křižanov Václav Holánek', '† 18. 3. 1809 Křižanov 37'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    706: dict(n='Matěj Žundálek', y='1735–1800', st='mh',

             f=['* 2. 2. 1735', '× asi 1755 Alžběta Žundálková', '† 2. 4. 1800'],

             zam='sedlák', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    707: dict(n='Alžběta Žundálková', y='1738–1806', st='mh',

             f=['* 1738', '× asi 1755 Matěj Žundálek', '† 13. 5. 1806 Kundratice 24'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    708: dict(n="Jan Sláma", y="cca 1716 – 19. 6. 1772", st="doc",
              f=["* cca 1716 (v rodinném exportu 30. 3. 1715)", "× 2. 2. 1744 Sopoty Rozálie Pokorná (jako vdovec)", "† 19. 6. 1772 Sopoty čp. 12 (56 let)"],
              bydl="Sopoty čp. 12", puvod="Sopoty",
              r=["sopoty_oddani_jan_slama_1744", "sopoty_umrti_jan_slama_1772"],
              note="Domkař ze Sopot čp. 12, otec tesaře Jana Slámy (#354). Dne 2. 2. 1744 se jako vdovec oženil s Rozálií Pokornou z Borové. Pohřben 19. 6. 1772 v Sopotech ve věku 56 let."),

    709: dict(n="Rozálie Pokorná", y="cca 1722 – 8. 4. 1773", st="doc",
              f=["* cca 1722", "dcera † Františka Pokorného z Borové", "× 2. 2. 1744 Sopoty Jan Sláma", "† 8. 4. 1773 Sopoty čp. 12 (51 let)"],
              roz="Pokorná", bydl="Sopoty čp. 12", puvod="Borová",
              r=["sopoty_oddani_jan_slama_1744", "sopoty_umrti_rozalie_slamova_1773"],
              note="Dcera † Františka Pokorného z Borové. Dne 2. 2. 1744 se provdala za vdovce Jana Slámu ze Sopot. Pohřbena 8. 4. 1773 v Sopotech ve věku 51 let."),

    710: dict(n="Karel Dymáček", y="11. 7. 1718 – 6. 5. 1772", st="doc",
              f=["* 11. 7. 1718 Ransko", "× 17. 9. 1752 Ransko / Krucemburk Anna Dobrovolná (jako vdovec, s dispenzem)", "† 6. 5. 1772 Ransko čp. 9 (54 let)"],
              zam="železář (slévač)", bydl="Ransko čp. 9", puvod="Ransko",
              pohreb="Krucemburk, sv. Mikuláš",
              r=["ransko_narozeni_karel_dymacek_1718", "ransko_oddani_karel_dymacek_1752", "ransko_umrti_karel_dymacek_1772"],
              note="Železář (ferri cusor) v Ransku čp. 9, syn Tobiáše Dymáčka (#1420) a Mariany (#1421), otec Alžběty Slámové roz. Dymáčkové (#355). Pokřtěn 11. 7. 1718 v Ransku. Dne 17. 9. 1752 se jako vdovec (po dispenzu ve 3. stupni švagrovství) oženil s Annou, dcerou Martina Dobrovolného z Krucemburku. Pohřben 6. 5. 1772 v Krucemburku ve věku 54 let."),

    711: dict(n="Anna Dobrovolná", y="1728–1780", st="doc",
              f=["* 1. 7. 1728 (z rodinného exportu)", "dcera Martina Dobrovolného z Krucemburku", "× 17. 9. 1752 Ransko / Krucemburk Karel Dymáček", "† 1780 (z rodinného exportu)"],
              roz="Dobrovolná", bydl="Ransko čp. 9", puvod="Krucemburk",
              r=["ransko_oddani_karel_dymacek_1752"],
              note="Manželská dcera Martina Dobrovolného z městyse Krucemburk. Dne 17. 9. 1752 se provdala za vdovce Karla Dymáčka z Ranska."),

    714: dict(n="Matěj Plesnivý", y="před 1765 – ?", st="doc",
              f=["sedlák v Markvarci čp. 9 (panství Černovice)", "otec Anny Hlaváčkové roz. Plesnivé"],
              zam="sedlák v Markvarci čp. 9", bydl="Markvarec čp. 9 (panství Černovice)", puvod="Markvarec čp. 9",
              r=["ransko_krest_vojtech_hlavacek_1837"],
              note="Předek v 9. generaci (č. 714), sedlák v Markvarci čp. 9 na panství Černovice v kraji Táborském. Doložen v křestním zápisu pravnuka Vojtěcha Hlaváčka (* 6. 4. 1837 ve Starém Ransku) jako otec Anny Hlaváčkové roz. Plesnivé."),

    718: dict(n="Jan Haur", y="před 1765 – ?", st="doc",
              f=["sklenář z Gründelhütten v Horních Rakousích", "otec Rosalie Heislerové roz. Haurové"],
              zam="sklenář", bydl="Gründelhütten (Horní Rakousy)", puvod="Gründelhütten (Horní Rakousy)",
              r=["ransko_krest_vojtech_hlavacek_1837"],
              note="Předek v 9. generaci (č. 718), sklenář z Gründelhütten v Horních Rakousích. Doložen v křestním zápisu pravnuka Vojtěcha Hlaváčka (* 6. 4. 1837 ve Starém Ransku) jako otec Rosalie Heislerové roz. Haurové."),



    # 10. generace (978, 1408–1423)

    978: dict(n="Matěj Burianek", y="", st="doc",
              f=[], puvod="Chýšť čp. 10", bydl="Chýšť čp. 10",
              r=["vysehorovice_krest_vaclav_hromada_1832"],
              note="Otec Magdaleny Hromadové roz. Buriankové z Chýště čp. 10."),

    1408: dict(n='Vít Holánek', y='1680–1756', st='mh',

             f=['* asi 1680', '× 22. 7. 1720 Mariana Vodičková Škodová', '† 24. 5. 1756'],

             zam='kovář', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    1409: dict(n='Mariana Vodičková Škodová', y='1681–1742', st='mh',

             f=['* 19. 5. 1681', '× 22. 7. 1720 Vít Holánek', '† 9. 7. 1742'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    1410: dict(n='Josef Holánek', y='1701–1789', st='mh',

             f=['* 13. 3. 1701', '× 10. 2. 1726 Jívoví a Kundratice Barbora Havelková', '† 30. 7. 1789 Jívoví 1'],

             zam='sedlák', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    1411: dict(n='Barbora Havelková', y='1704–1783', st='mh',

             f=['* 4. 12. 1704', '× 10. 2. 1726 Jívoví a Kundratice Josef Holánek', '† 19. 2. 1783 Jívoví 1'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    1412: dict(n='Antonín Žundálek', y='1710–1750', st='mh',

             f=['* asi 1710', '× 24. 2. 1734 Margareta Cziczálková', '† asi 1750'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    1413: dict(n='Margareta Cziczálková', y='1711–1741', st='mh',

             f=['* 15. 6. 1711', '× 24. 2. 1734 Antonín Žundálek', '† 30. 10. 1741'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    1416: dict(n="Josef Sláma", y="cca 1672 – 4. 10. 1732", st="doc",
               f=["* cca 1672 (z věku 60 let při úmrtí)", "× 18. 11. 1703 Sopoty Alžběta Dymáčková (v GEDCOM chybně 18. 12.)", "† 4. 10. 1732 Sopoty (60 let)"],
               bydl="Sopoty",
               r=["sopoty_oddani_josef_slama_1703", "sopoty_umrti_josef_slama_1732"],
               note="Předek v 10. generaci, manžel Alžběty Dymáčkové (#1417) ze Sopot. Dne 18. 11. 1703 (v matrice 18 9bris) se oženil s Alžbětou, dcerou Jana Dymáčka. Zemřel 4. 10. 1732 v Sopotech ve věku 60 let."),

    1417: dict(n="Alžběta Dymáčková", y="cca 1688 – 14. 9. 1751", st="doc",
               f=["* cca 1688 (v rodinném exportu 1683)", "× 18. 11. 1703 Sopoty Josef Sláma", "† 14. 9. 1751 Sopoty (63 let)"],
               roz="Dymáčková", bydl="Sopoty",
               r=["sopoty_oddani_josef_slama_1703", "sopoty_umrti_alzbeta_slamova_1751"],
               note="Dcera Jana Dymáčka, manželka Josefa Slámy ze Sopot (#1416). Oddána 18. 11. 1703, pohřbena 14. 9. 1751 ve věku 63 let."),

    1418: dict(n='František Pokorný', y='1700–1744', st='mh',

             f=['* asi 1700', '† asi 1744'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    1420: dict(n="Tobiáš Dymáček", y="cca 1680 – 9. 6. 1762", st="doc",
               f=["* 13. 6. 1686 Sobiňovská huť (z rodinného exportu)", "× 8. 11. 1711 Sobiňov Mariana Chlebečková", "† 9. 6. 1762 Ransko (pohřeb 11. 6., 82 let)"],
               bydl="Sobiňov, Ransko", pohreb="Krucemburk, sv. Mikuláš",
               r=["ransko_oddani_tobias_dymacek_1711", "ransko_umrti_tobias_dymacek_1762"],
               note="Předek v 10. generaci, otec Karla Dymáčka (#710). Dne 8. 11. 1711 se jako mládenec ze Sobiňova oženil s Marianou, dcerou zemřelého Matěje Chlebečka ze Ždírce. Zemřel 9. 6. 1762 v Ransku ve věku 82 let a 11. 6. byl pohřben v Krucemburku."),

    1421: dict(n="Mariana Chlebečková", y="1694–1748", st="doc",
               f=["* 25. 8. 1694 Sobíňov (z rodinného exportu)", "× 8. 11. 1711 Sobiňov Tobiáš Dymáček", "† 26. 1. 1748 Ransko (z rodinného exportu)"],
               roz="Chlebečková", bydl="Ždírec, Ransko", pohreb="Krucemburk, sv. Mikuláš",
               r=["ransko_oddani_tobias_dymacek_1711"],
               note="Dcera zemřelého Matěje Chlebečka ze Ždírce, manželka Tobiáše Dymáčka (#1420) a matka Karla Dymáčka (#710)."),

    1422: dict(n="Martin Dobrovolný", y="cca 1697 – 5. 1. 1773", st="doc",
               f=["* 11. 11. 1697 (z rodinného exportu; při úmrtí udáno 70 let)", "× 28. 1. 1725 Krucemburk Apolena Zrzavá", "† 5. 1. 1773 Krucemburk čp. 102 (70 let)"],
               zam="sedlák", bydl="Krucemburk čp. 102", pohreb="Krucemburk, sv. Mikuláš",
               r=["krucemburk_oddani_martin_dobrovolny_1725", "krucemburk_umrti_martin_dobrovolny_1773"],
               note="Sedlák v Krucemburku čp. 102, syn Jana Dobrovolného z Krucemburku, otec Anny Dymáčkové roz. Dobrovolné (#711). Dne 28. 1. 1725 se oženil s Apolenou, dcerou Martina Zrzavého z Krucemburku. Pohřben 5. 1. 1773 v Krucemburku ve věku 70 let."),

    1423: dict(n="Apolena Zrzavá", y="cca 1704 – 30. 11. 1763", st="doc",
               f=["* 11. 3. 1704 (z rodinného exportu; při úmrtí udáno 56 let)", "× 28. 1. 1725 Krucemburk Martin Dobrovolný", "† 30. 11. 1763 Krucemburk (56 let)"],
               roz="Zrzavá", bydl="Krucemburk", pohreb="Krucemburk, sv. Mikuláš",
               r=["krucemburk_oddani_martin_dobrovolny_1725", "krucemburk_umrti_apolena_dobrovolna_1763"],
               note="Dcera Martina Zrzavého z Krucemburku, manželka Martina Dobrovolného (#1422) a matka Anny Dymáčkové (#711). Zemřela 30. 11. 1763 v Krucemburku ve věku 56 let."),

    1522: dict(n="Václav Pátek", y="před 1760 – ?", st="doc",
               f=["sedlák v Chlumu", "manžel Magdaleny", "otec Magdaleny provdané Podroužkové"],
               zam="sedlák v Chlumu", bydl="Chlum", puvod="Chlum",
               r=["chlum_krest_jan_podrouzek_1798", "chlum_krest_jan_podrouzek_1829"],
               note="Přímý předek v 10. generaci (č. 1522), sedlák v Chlumu. Manžel Magdaleny (č. 1523), otec Magdaleny provdané Podroužkové (č. 761) a dědeček Jana Podroužka st. (č. 380). Doložen v křestním zápisu vnuka Jana roku 1798 i pravnuka Jana Podroužka ml. roku 1829."),

    1523: dict(n="Magdalena", y="před 1760 – ?", st="doc",
               f=["manželka Václava Pátka sedláka ze Chlumu", "matka Magdaleny provdané Podroužkové"],
               bydl="Chlum", puvod="Chlum",
               r=["chlum_krest_jan_podrouzek_1798"],
               note="Přímá předkyně v 10. generaci (č. 1523). Manželka sedláka Václava Pátka ze Chlumu (č. 1522), matka Magdaleny provdané Podroužkové (č. 761) a babička Jana Podroužka st. (č. 380). Doložena v křestním zápisu vnuka Jana Podroužka st. roku 1798 ('Magdalena dcera Wáclawa Pátka sedláka a Magdaleny')."),

    1524: dict(n="Jan Rejný", y="před 1747 – ?", st="doc",
               otec=3048,
               f=["sedlák v Kohoutově", "manžel Anny Novákové", "otec Františka Rejného (* 1767)"],
               zam="sedlák v Kohoutově", bydl="Kohoutov", puvod="Kohoutov",
               r=["krucemburk_krest_frantisek_rejna_1767"],
               note="Přímý předek v 10. generaci (č. 1524), syn Jana Rejného (č. 3048). Sedlák v Kohoutově (panství Polná). Manžel Anny rozené Novákové (č. 1525) a otec pololáníka Františka Rejného (č. 762). Doložen v křestním zápisu syna Františka roku 1767 ('filius Joannis filij Joannis Rejneg')."),

    1525: dict(n="Anna Nováková", y="před 1747 – ?", st="doc",
               otec=3050,
               f=["manželka Jana Rejného z Kohoutova", "dcera Jana Nováka", "matka Františka Rejného (* 1767)"],
               roz="Nováková", bydl="Kohoutov", puvod="Kohoutov",
               r=["krucemburk_krest_frantisek_rejna_1767"],
               note="Přímá předkyně v 10. generaci (č. 1525), dcera Jana Nováka (č. 3050). Manželka Jana Rejného z Kohoutova (č. 1524) a matka pololáníka Františka Rejného (č. 762). Doložena v křestním zápisu syna Františka roku 1767 ('Anna filia Joannis Nowák')."),

    1526: dict(n="Václav Bislavský", y="před 1755 – ?", st="doc",
               f=["tesař v Krucemburku čp. 116", "manžel Magdaleny Špringerové", "otec Kateřiny provdané Rejné (* 1775)"],
               zam="tesař v Krucemburku", bydl="Krucemburk čp. 116", puvod="Krucemburk",
               r=["krucemburk_krest_katerina_bislavska_1775"],
               note="Přímý předek v 10. generaci (č. 1526), tesař (tigniarius) v Krucemburku čp. 116 (panství Polná). Manžel Magdaleny rozené Špringerové (č. 1527) a otec Kateřiny provdané Rejné (č. 763). Doložen v křestním zápisu dcery Kateřiny roku 1775 ('Bielauschek Wenceslaus tigniarius')."),

    1527: dict(n="Magdalena Špringerová", y="před 1755 – ?", st="doc",
               otec=3054,
               f=["manželka Václava Bislavského z Krucemburku", "dcera Jana Špringera", "matka Kateřiny provdané Rejné (* 1775)"],
               roz="Špringerová", bydl="Krucemburk čp. 116", puvod="Krucemburk",
               r=["krucemburk_krest_katerina_bislavska_1775"],
               note="Přímá předkyně v 10. generaci (č. 1527), dcera zemřelého Jana Špringera (č. 3054). Manželka tesaře Václava Bislavského z Krucemburku čp. 116 (č. 1526) a matka Kateřiny provdané Rejné (č. 763). Doložena v křestním zápisu dcery Kateřiny roku 1775 ('uxor Magdalena filia defuncti Joannis Springer')."),



    # 12. generace (předkové krucemburské větve)
    3048: dict(n="Jan Rejný", y="před 1727 – ?", st="doc",
               f=["hospodář v Kohoutově", "otec Jana Rejného ml."],
               zam="hospodář v Kohoutově", bydl="Kohoutov", puvod="Kohoutov",
               r=["krucemburk_krest_frantisek_rejna_1767"],
               note="Přímý předek ve 12. generaci (č. 3048), hospodář v Kohoutově (panství Polná). Otec Jana Rejného (č. 1524) a dědeček Františka Rejného (č. 762). Doložen v křestním zápisu vnuka Františka roku 1767 ('Joannes filius Joannis Rejneg')."),

    3050: dict(n="Jan Novák", y="před 1727 – ?", st="doc",
               f=["hospodář na panství Polná", "otec Anny provdané Rejné"],
               zam="hospodář", bydl="panství Polná", puvod="panství Polná",
               r=["krucemburk_krest_frantisek_rejna_1767"],
               note="Přímý předek ve 12. generaci (č. 3050), hospodář na panství Polná. Otec Anny provdané Rejné (č. 1525) a dědeček Františka Rejného (č. 762). Doložen v křestním zápisu vnuka Františka roku 1767 ('Anna filia Joannis Nowák')."),

    3054: dict(n="Jan Špringer", y="před 1735 – † před 1775", st="doc",
               f=["hospodář a měšťan v Krucemburku", "otec Magdaleny provdané Bislavské"],
               bydl="Krucemburk", puvod="Krucemburk",
               r=["krucemburk_krest_katerina_bislavska_1775"],
               note="Přímý předek ve 12. generaci (č. 3054), hospodář v Krucemburku. Zemřel před únorem 1775. Otec Magdaleny provdané Bislavské (č. 1527) a dědeček Kateřiny provdané Rejné (č. 763). Doložen v křestním zápisu vnučky Kateřiny roku 1775 ('defuncti Joannis Springer')."),

    # 11. generace (2816–2847)

    2816: dict(n='Jiří Holánek', y='1630–1706', st='mh',

             f=['* asi 1630', '× asi 1655 Dorota Holánková', '† 13. 10. 1706'],

             pohreb='Křižanov, sv. Václav', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2817: dict(n='Dorota Holánková', y='1635–1704', st='mh',

             f=['* asi 1635', '× asi 1655 Jiří Holánek', '† 6. 2. 1704'],

             pohreb='Křižanov, sv. Václav', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2818: dict(n='Řehoř Škoda', y='1643–1726', st='mh',

             f=['* asi 1643 Dolní Bory', '× 13. 2. 1678 Sklené Salomena Šebková', '† 1. 7. 1726 Dolní Bory'],

             zam='mlynář', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2819: dict(n='Salomena Šebková', y='1650–1715', st='mh',

             f=['* asi 1650', '× 13. 2. 1678 Sklené Řehoř Škoda', '† 5. 3. 1715'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2820: dict(n='Šebestian Holánek', y='1666–1747', st='mh',

             f=['* asi 1666', '× 3. 2. 1686 Mariana Skřípalová', '† 6. 8. 1747'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2821: dict(n='Mariana Skřípalová', y='1666–1748', st='mh',

             f=['* asi 1666 Sviny', '× 3. 2. 1686 Šebestian Holánek', '† 22. 8. 1748'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2822: dict(n='Jan Havelka', y='1672–1727', st='mh',

             f=['* 19. 5. 1672', '× 28. 1. 1703 Margita Pávková', '† 28. 8. 1727'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2823: dict(n='Margita Pávková', y='1680–1730', st='mh',

             f=['* 14. 3. 1680', '× 28. 1. 1703 Jan Havelka', '† asi 1730'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2824: dict(n='Jan Žundálek', y='1677–1727', st='mh',

             f=['* asi 1677', '× 13. 7. 1704 Jívoví a pernštejnské panství Mariana Karásková', '† 25. 1. 1727'],

             zam='šafář', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2825: dict(n='Mariana Karásková', y='1685–1733', st='mh',

             f=['* 2. 8. 1685', '× 13. 7. 1704 Jívoví a pernštejnské panství Jan Žundálek', '† 14. 9. 1733'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2826: dict(n='Jakub Cziczálek', y='1669–1737', st='mh',

             f=['* 7. 6. 1669', '× asi 1690 Magdalena Cziczálková', '† 25. 12. 1737'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2827: dict(n='Magdalena Cziczálková', y='1670–1736', st='mh',

             f=['* asi 1670', '× asi 1690 Jakub Cziczálek', '† 11. 5. 1736'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2834: dict(n='Jan Dymáček', y='1660–1705', st='mh',

             f=['* asi 1660 Sobíňov', '† asi 1705'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2840: dict(n='Tomáš Dymáček', y='1664–1710', st='mh',

             f=['* asi 1664', '× 11. 6. 1684 Sobíňov a Horní Studenec Dorota Jeigerová', '† asi 1710'],

             zam='slévač, správce v huti', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2841: dict(n='Dorota Jeigerová', y='1664–1710', st='mh',

             f=['* asi 1664 Horní Studenec', '× 11. 6. 1684 Sobíňov a Horní Studenec Tomáš Dymáček', '† asi 1710 Sobíňov'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2842: dict(n='Matěj Chlebeček', y='1662–1706', st='mh',

             f=['* 24. 2. 1662', '× 1. 10. 1685 Sopoty a pila pod Bílkem Alžběta Ambrožová', '† 7. 12. 1706 Sobíňov'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2843: dict(n='Alžběta Ambrožová', y='1665–1710', st='mh',

             f=['* asi 1665', '× 1. 10. 1685 Sopoty a pila pod Bílkem Matěj Chlebeček', '† asi 1710'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2844: dict(n='Jan Dobrovolný', y='1665–1725', st='mh',

             f=['* 1665 Benátky', '× 21. 10. 1685 Kateřina Pátková', '† 25. 11. 1725'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2845: dict(n='Kateřina Pátková', y='1665–1737', st='mh',

             f=['* 1665', '× 21. 10. 1685 Jan Dobrovolný', '† 27. 12. 1737'],

             pohreb='Krucemburk, sv. Mikuláš', r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2846: dict(n='Martin Zrzavý', y='1668–1720', st='mh',

             f=['* 5. 12. 1668', '× 19. 1. 1698 Alžběta Fejtková', '† asi 1720'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),

    2847: dict(n='Alžběta Fejtková', y='1678–1720', st='mh',

             f=['* asi 1678', '× 19. 1. 1698 Martin Zrzavý', '† asi 1720'], r=[],

             note='Údaj z exportu Geni / MyHeritage (export-Forest.ged).'),




    368: dict(n="Josef Henzl", y="cca 1781 – 12. 2. 1861", st="doc",
              f=["sedlák a půlláník v Hluboké čp. 15", "× Terezie Danielová", "† 12. 2. 1861 v Hluboké čp. 15 (80 let)"],
              zam="sedlák v Hluboké čp. 15", bydl="Hluboká čp. 15", puvod="Hluboká čp. 15",
              r=["hluboka_oddani_jan_henzl_1836", "hluboka_krest_vaclav_henzl_1844", "hluboka_umrti_josef_henzl_1861"],
              note="Přímý předek v 8. generaci (č. 368), sedlák a půlláník na gruntu čp. 15 v Hluboké, poddaný k panství Polná. Manžel Terezie roz. Danielové (později podruhé ženatý s Magdalenou roz. Holubovou, která zemřela 2. 12. 1860 v čp. 15 ve věku 65 let) a otec půlláníka Jana Henzla. Zemřel 12. 2. 1861 v Hluboké čp. 15 ve věku 80 let (narozen cca 1781)."),

    369: dict(n="Terezie Danielová", y="před 1796 – ?", st="doc",
              f=["dcera Jana Daniela", "× Josef Henzl"],
              roz="Danielová", bydl="Hluboká čp. 15", puvod="Březiny / Škrýžov",
              r=["hluboka_oddani_jan_henzl_1836", "hluboka_krest_vaclav_henzl_1844"],
              note="Přímá předkyně v 8. generaci (č. 369). Dcera Jana Daniela (v oddacím zápisu syna r. 1836 uváděna ze Škrýžova, v křestním zápisu vnuka r. 1844 z Březin, panství Polná). Manželka sedláka Josefa Henzla z Hluboké čp. 15 a matka Jana Henzla."),

    370: dict(n="František Novák", y="* cca 1780 – po 1836", st="doc",
              otec=740,
              f=["* cca 1780 Svratouch čp. 35", "× 6. 2. 1805 Svratouch čp. 65 (Josefa Teplá)", "voják od Zachova pluku, později mistr kovářský v Chlumětíně čp. 55", "syn Jana Nováka ze Svratoucha čp. 35"],
              zam="voják, později mistr kovářský v Chlumětíně čp. 55", bydl="Chlumětín čp. 55", puvod="Svratouch čp. 35",
              r=["svratouch_oddani_frantisek_novak_1805", "chlumetin_krest_anna_novakova_1814", "hluboka_oddani_jan_henzl_1836", "hluboka_krest_vaclav_henzl_1844"],
              note="Přímý předek v 8. generaci (č. 370), syn Jana Nováka ze Svratoucha čp. 35. Dne 6. 2. 1805 se ve Svratouchu čp. 65 ve věku 25 let oženil s 18letou Josefou Teplou. Voják od Zachova pluku, později mistr kovářský na kovárně v Chlumětíně čp. 55 (panství Rychmburk)."),

    371: dict(n="Josefa Teplá", y="* cca 1787 – ?", st="doc",
              otec=742, matka=743,
              f=["* cca 1787 Svratouch (helvetského vyznání)", "× 6. 2. 1805 Svratouch čp. 65 (František Novák)", "dcera + Jiřího Teplého (invalidy/výměnkáře ze Svratoucha) a Mariany Teplé"],
              roz="Teplá", bydl="Chlumětín čp. 55", puvod="Svratouch",
              r=["svratouch_oddani_frantisek_novak_1805", "chlumetin_krest_anna_novakova_1814", "hluboka_oddani_jan_henzl_1836", "hluboka_krest_vaclav_henzl_1844"],
              note="Přímá předkyně v 8. generaci (č. 371), dcera Jiřího Teplého (invalidy / výměnkáře ze Svratoucha) a Mariany Teplé. Helvetského vyznání. Dne 6. 2. 1805 oddána ve Svratouchu čp. 65 s Františkem Novákem."),

    372: dict(n="Josef Procházka", y="1776–1847", st="doc",
              f=["* 17. 2. 1776 Hluboká čp. 26", "× 24. 5. 1813 Marie Lepeníková/Losenická (Hluboká čp. 26)", "sedlák v Hluboké čp. 26", "† 8. 6. 1847, Hluboká čp. 26 (76 let)"],
              zam="sedlák", bydl="Hluboká čp. 26",
              r=["hluboka_krest_josef_prochazka_1776", "hluboka_oddani_josef_prochazka_1813", "hluboka_krest_frantisek_prochazka_1816", "hluboka_oddani_frantisek_prochazka_1846", "hluboka_krest_marie_prochazkova_1846", "hluboka_umrti_josef_prochazka_1847"],
              note="Sedlák v Hluboké čp. 26. Pokřtěn 17. 2. 1776 v Hluboké čp. 26 jako syn koláře Josefa Procházky (#744) a Magdaleny (#745). Při sňatku r. 1813 uveden věk 38 let (* ~1775), při úmrtí r. 1847 uveden zaokrouhlený věk 76 let (* ~1771)."),

    744: dict(n="Josef Procházka st.", y="před 1758–?", st="doc",
              f=["kolář (rotarius) v Hluboké čp. 26", "× Magdalena"],
              zam="kolář", bydl="Hluboká čp. 26", puvod="Hluboká čp. 26",
              r=["hluboka_krest_josef_prochazka_1776"],
              note="Kolář (rotarius) v Hluboké čp. 26, poddaný panství Polná. Doložen jako otec Josefa Procházky (#372, ~ 17. 2. 1776)."),

    3032: dict(n="Josef Kasal", y="před 1737 – po 31. 1. 1757", st="doc",
        f="otec #1516 Jiřího Kasala", zam="", bydl="Krucemburk", puvod="Krucemburk",
        r=["krucemburk_oddani_jiri_kasal_1757"],
        note="Přímý předek v 11. generaci (č. 3032), poddaný panství Polná v Krucemburku. Doložen jako otec ženicha Jiřího Kasala dne 31. 1. 1757 (Krucemburk 704, pag. 325)."),
    3034: dict(n="Matěj Pech(?)", y="před 1739 – † před 31. 1. 1757", st="doc",
        f="otec #1517 Alžběty Kasalové", zam="", bydl="Krucemburk (panství Polná)", puvod="panství Polná",
        r=["krucemburk_oddani_jiri_kasal_1757"],
        note="Přímý předek v 11. generaci (č. 3034), poddaný panství Polná. Doložen jako zemřelý otec nevěsty Alžběty dne 31. 1. 1757 (příjmení čteno nejistě jako Pech(?)/Čech(?), Krucemburk 704, pag. 325)."),
    1494: dict(n="Josef Cimpl", y="před 1748 – ?", st="doc",
        f="otec #747 Kateřiny Cimplové", zam="", bydl="Hluboká", puvod="Hluboká",
        r=["hluboka_oddani_josef_cimpl_1756", "hluboka_krest_katerina_cimplova_1768"],
        note="Přímý předek v 10. generaci (č. 1494), poddaný panství Polná v Hluboké, syn Michala Cimpla (#2988) a Doroty roz. Teřákové (#2989). Doložen při křtu dcery Kateřiny 24./25. 10. 1768 (Krucemburk 705, pag. 119)."),
    1495: dict(n="Magdalena Stehnová", y="před 1750 – ?", st="doc",
        f="matka #747 Kateřiny Cimplové", zam="", bydl="Hluboká", puvod="Hluboká",
        r=["hluboka_oddani_josef_cimpl_1756", "hluboka_krest_katerina_cimplova_1768"],
        note="Přímá předkyně v 10. generaci (č. 1495), manželka Josefa Cimpla (#1494) a dcera Martina Stehna (#2990) a Apoleny (#2991). Doložena při křtu dcery Kateřiny 24./25. 10. 1768 (Krucemburk 705, pag. 119)."),
    2988: dict(n="Michal Cimpl", y="před 1728 – ?", st="doc",
        f="otec #1494 Josefa Cimpla", zam="", bydl="Hluboká", puvod="Hluboká",
        r=["hluboka_oddani_josef_cimpl_1756", "hluboka_krest_katerina_cimplova_1768"],
        note="Přímý předek v 11. generaci (č. 2988). Doložen jako děd Kateřiny Cimplové dne 25. 10. 1768 (Krucemburk 705, pag. 119)."),
    2989: dict(n="Dorota Teřáková", y="před 1730 – ?", st="doc",
        f="matka #1494 Josefa Cimpla", zam="", bydl="Hluboká", puvod="Hluboká",
        r=["hluboka_krest_katerina_cimplova_1768"],
        note="Přímá předkyně v 11. generaci (č. 2989), manželka Michala Cimpla (#2988). Doložena jako babička Kateřiny Cimplové dne 25. 10. 1768 (Krucemburk 705, pag. 119)."),
    2990: dict(n="Martin Stehno", y="před 1730 – ?", st="doc",
        f="otec #1495 Magdaleny Stehnové", zam="", bydl="Hluboká", puvod="Hluboká",
        r=["hluboka_oddani_josef_cimpl_1756", "hluboka_krest_katerina_cimplova_1768"],
        note="Přímý předek v 11. generaci (č. 2990). Doložen jako děd Kateřiny Cimplové dne 25. 10. 1768 (Krucemburk 705, pag. 119)."),
    2991: dict(n="Apolena Stehnová", y="před 1732 – ?", st="doc",
        f="matka #1495 Magdaleny Stehnové", zam="", bydl="Hluboká", puvod="Hluboká",
        r=["hluboka_krest_katerina_cimplova_1768"],
        note="Přímá předkyně v 11. generaci (č. 2991), manželka Martina Stehna (#2990). Doložena jako babička Kateřiny Cimplové dne 25. 10. 1768 (Krucemburk 705, pag. 119)."),
    1516: dict(n="Jiří Kasal", y="před 1740 – † před 15. 10. 1782", st="doc",
        f="otec #758 Františka Kasala", zam="domkář (casarius)", bydl="Krucemburk", puvod="Krucemburk",
        r=["krucemburk_oddani_jiri_kasal_1757", "krucemburk_krest_frantisek_kasal_1760", "krucemburk_oddani_frantisek_kasal_1783"],
        note="Přímý předek v 10. generaci (č. 1516), domkář v Krucemburku. Doložen při křtu syna Františka dne 23./24. 4. 1760 (Krucemburk 704, pag. 231) a jako zemřelý při druhém sňatku vdovy Alžběty s Václavem Kalibkou dne 15. 10. 1782 (Krucemburk 2975, pag. 20) i při sňatku syna dne 7. 1. 1783 (pag. 21)."),
    1517: dict(n="Alžběta Kasalová", y="před 1742 – po 15. 10. 1782", st="doc",
        f="matka #758 Františka Kasala", zam="", bydl="Krucemburk", puvod="Krucemburk",
        r=["krucemburk_oddani_jiri_kasal_1757", "krucemburk_krest_frantisek_kasal_1760"],
        note="Přímá předkyně v 10. generaci (č. 1517), manželka domkáře Jiřího Kasala v Krucemburku. Doložena jako matka Františka (* 23. 4. 1760, pokřtěn 24. 4. 1760, Krucemburk 704, pag. 231); dne 15. 10. 1782 se jako vdova po Jiřímu Kasalovi provdala za ševce Václava Kalibku (Krucemburk 2975, pag. 20)."),
    745: dict(n="Magdalena Procházková", y="před 1758–?", st="doc",
              f=["× Josef Procházka st.", "matka Josefa Procházky (~ 17. 2. 1776)"],
              bydl="Hluboká čp. 26",
              r=["hluboka_krest_josef_prochazka_1776"],
              note="Manželka koláře Josefa Procházky st. v Hluboké čp. 26; doložena v křestním zápisu syna Josefa dne 17. 2. 1776."),

    373: dict(n="Marie Lepeníková", y="28. 6. 1791 – po 1847", st="doc",
              otec=746, matka=747,
              f=["* 28. 6. 1791, Hluboká čp. 34", "× 24. 5. 1813 Josef Procházka (Hluboká čp. 26)", "dcera Jana Lepeníka (Losenického) a Kateřiny roz. Cimplové"],
              roz="Lepeníková", bydl="Hluboká čp. 26", puvod="Hluboká čp. 34",
              r=["hluboka_krest_marie_lepenikova_1791", "hluboka_oddani_josef_prochazka_1813", "hluboka_krest_frantisek_prochazka_1816", "hluboka_oddani_frantisek_prochazka_1846", "hluboka_krest_marie_prochazkova_1846"],
              note="Přímá předkyně v 8. generaci (č. 373), pokřtěna 28. 6. 1791 v Hluboké čp. 34 jako Marie Anna, dcera Jana Losenického (Lepeníka) a Kateřiny roz. Cimplové. Dne 24. 5. 1813 se (udána jako 20letá) v Hluboké provdala za sedláka Josefa Procházku z čp. 26; matka Františka Procházky (* 1816). V úmrtní matrice Hluboké za roky 1847–1880 nenalezena."),

    374: dict(n="Jan Křesťan", y="23. 12. 1788 – 23. 3. 1861", st="doc",
              otec=748, matka=749,
              f=["chalupník, čtvrtník a obecník v Hluboké čp. 7", "× Kateřina Panská",
                 "syn Matěje Křesťana a Anny Vávrové z Chlumětína", "† 23. 3. 1861 Hluboká čp. 7 (73 let)"],
              zam="chalupník, čtvrtník a obecník v Hluboké čp. 7", bydl="Hluboká čp. 7", puvod="Hluboká",
              r=["hluboka_krest_jan_krestan_1788", "hluboka_krest_frantiska_krestanova_1829", "hluboka_oddani_frantisek_prochazka_1846", "hluboka_krest_marie_prochazkova_1846", "hluboka_umrti_jan_krestan_1861"],
              note="Přímý předek v 8. generaci (č. 374), chalupník, čtvrtník a obecník v Hluboké čp. 7 (panství Polná). Syn Matěje Křesťana a Anny roz. Vávrové z Chlumětína. Manžel Kateřiny roz. Panské ze Slavětína a otec Františky (* 1829), které roku 1846 osobně udělil souhlas k sňatku v 17 letech stvrzený třemi křížky. Zemřel náhle 23. 3. 1861 v Hluboké čp. 7 jako výměnkář ve věku 73 let."),

    375: dict(n="Kateřina Panská", y="* cca 1790 – † 5. 11. 1856", st="doc",
              otec=750, matka=751,
              f=["* cca 1790 Slavětín čp. 11", "× Jan Křesťan",
                 "dcera Jakuba/Františka Panského ze Slavětína a Rozálie Šalamounové ze Ždírce", "† 5. 11. 1856 Hluboká čp. 7 (66 let)"],
              roz="Panská", bydl="Hluboká čp. 7", puvod="Slavětín čp. 11",
              r=["hluboka_krest_frantiska_krestanova_1829", "hluboka_oddani_frantisek_prochazka_1846", "hluboka_krest_marie_prochazkova_1846", "hluboka_umrti_katerina_krestanova_1856"],
              note="Přímá předkyně v 8. generaci (č. 375), pocházela ze Slavětína čp. 11 (panství Polná). Dcera Jakuba Panského ze Slavětína (v oddacím zápisu dcery 1846 zapsán jako Franta Panský, obecník v Hluboké) a Rozálie roz. Šalamounové ze Ždírce. Manželka čtvrtníka Jana Křesťana z Hluboké čp. 7. Zemřela 5. 11. 1856 v Hluboké čp. 7 ve věku 66 let."),


    376: dict(n="Tomáš Pospíchal", y="* cca 1763/1764 – † 21. 11. 1839", st="doc",
              otec=752,
              f=["* cca 1763/1764", "domkař a chalupník v Chlumu čp. 35", "syn chalupníka Vojtěcha Pospíchala z Chlumu", "× 28. 1. 1794 Krucemburk (Kateřina Pátková)", "† 21. 11. 1839 Chlum čp. 35 (udáno 85 let)"],
              zam="domkař v Chlumu", bydl="Chlum čp. 35", puvod="Chlum",
              r=["krucemburk_oddani_pospichal_patkova_1794", "chlum_krest_tomas_pospichal_1810", "krucemburk_oddani_pospichal_kasalova_1836", "chlum_umrti_tomas_pospichal_1839", "chlum_krest_jan_pospichal_1847", "chlum_umrti_katerina_pospichalova_1848"],
              note="Přímý předek v 8. generaci (č. 376), domkař a chalupník v Chlumu čp. 35 (panství Chrast). Narozen kolem let 1763–1764, syn chalupníka Vojtěcha Pospíchala z Chlumu. Dne 28. 1. 1794 se jako třicetiletý v Krucemburku oženil s devatenáctiletou Kateřinou Pátkovou z Krucemburku čp. 122. Otec mistra krejčovského Tomáše Pospíchala ml. (* 1810). Zemřel 21. 11. 1839 v Chlumu čp. 35 (v matrice udáno 85 let, skutečný věk 75–76 let)."),

    377: dict(n="Kateřina Pátková", y="* 9. 11. 1776 – † 4. 11. 1848", st="doc",
              otec=754, matka=755,
              f=["* 9. 11. 1776 Chlum čp. 58 (křest 10. 11. Krucemburk)", "dcera Martina Pátka sedláka a Magdaleny z Chlumu čp. 58 / Krucemburku čp. 122", "× 28. 1. 1794 Krucemburk (Tomáš Pospíchal)", "† 4. 11. 1848 Chlum čp. 35 (udáno 73 let)"],
              roz="Pátková", bydl="Chlum čp. 35", puvod="Chlum čp. 58 / Krucemburk čp. 122",
              r=["krucemburk_krest_katerina_patkova_1776", "krucemburk_oddani_pospichal_patkova_1794", "chlum_krest_tomas_pospichal_1810", "krucemburk_oddani_pospichal_kasalova_1836", "chlum_krest_jan_pospichal_1847", "chlum_umrti_katerina_pospichalova_1848"],
              note="Přímá předkyně v 8. generaci (č. 377). Narozena 9. 11. 1776 v Chlumu čp. 58 (pokřtěna 10. 11. 1776 v Krucemburku kaplanem Janem Daňkem), dcera sedláka Martina Pátka a jeho manželky Magdaleny (poddaní panství Chrást). Dne 28. 1. 1794 se v Krucemburku jako devatenáctiletá provdala za třicetiletého Tomáše Pospíchala z Chlumu. Matka mistra krejčovského Tomáše Pospíchala ml. (* 1810). Zemřela jako vdova 4. 11. 1848 v Chlumu čp. 35 (udáno 73 let, skutečný věk 72 let)."),

    378: dict(n="Jan Kasal", y="1792 – ?", st="doc",
              otec=756, matka=757,
              f=["* 3. 5. 1792 Krucemburk", "domkař a familiant v Krucemburku čp. 43", "syn Václava Kasala a Magdaleny roz. Vytiskové", "× 11. 8. 1816 Apolena Kasalová", "vlastnoruční podpis v oddací matrice 1836"],
              zam="domkař a familiant v Krucemburku", bydl="Krucemburk čp. 43", puvod="Krucemburk",
              r=["krucemburk_oddani_jan_kasal_apolena_kasalova_1816", "krucemburk_krest_jan_kasal_1792", "krucemburk_oddani_pospichal_kasalova_1836", "krucemburk_krest_josefa_kasalova_1817", "chlum_krest_jan_pospichal_1847"],
              note="Přímý předek v 8. generaci (č. 378), domkař a familiant v Krucemburku čp. 43 (panství Polná). Narozen 3. 5. 1792 v Krucemburku jako syn domkaře Václava Kasala a Magdaleny rozené Vytiskové. Dne 11. 8. 1816 oddán v Krucemburku s Apolenou Kasalovou (č. 379). Dne 10. 11. 1836 dal v Krucemburku před svědky otcovský souhlas k sňatku dcery Josefy a vlastnoručně se podepsal jako 'Jan Kasal Otec'. Doložen ve vlastní křestní matrice 1792, oddací matrice 1816, křestní matrice dcery 1817, oddací matrice dcery 1836 i křestním zápisu vnuka Jana roku 1847."),

    379: dict(n="Apolena Kasalová", y="1784 – ?", st="doc",
              otec=758, matka=759,
              f=["* 13. 4. 1784 Krucemburk čp. 23", "dcera Františka Kasala familianta v Krucemburku čp. 43 a Anny", "× 11. 8. 1816 Jan Kasal"],
              roz="Kasalová", bydl="Krucemburk čp. 43", puvod="Krucemburk čp. 23",
              r=["krucemburk_oddani_jan_kasal_apolena_kasalova_1816", "krucemburk_krest_apolena_kasalova_1784", "krucemburk_oddani_pospichal_kasalova_1836", "krucemburk_krest_josefa_kasalova_1817", "chlum_krest_jan_pospichal_1847"],
              note="Přímá předkyně v 8. generaci (č. 379). Narozena 13. 4. 1784 v Krucemburku čp. 23 jako dcera chalupníka a familianta Františka Kasala (panství Polná) a jeho manželky Anny. Dne 11. 8. 1816 oddána v Krucemburku s domkařem Janem Kasalem (č. 378). Matka Josefy provdané Pospíchalové. Doložena ve vlastní křestní matrice 1784, oddací matrice 1816, křestním zápisu dcery Josefy 1817 i jejím oddacím zápisu roku 1836."),

    380: dict(n="Jan Podroužek st.", y="* 14. 10. 1798 – † 2. 12. 1851", st="doc",
              otec=760, matka=761,
              f=["* 14. 10. 1798 Chlum čp. 31 (křest 14. 10. 1798)", "půlláník a sedlák v Chlumu čp. 31", "× Anna Rejnová", "† 2. 12. 1851 Chlum čp. 31"],
              zam="půlláník a sedlák v Chlumu čp. 31", bydl="Chlum čp. 31", puvod="Chlum čp. 31",
              r=["chlum_krest_jan_podrouzek_1798", "chlum_krest_jan_podrouzek_1829", "chlum_umrti_jan_podrouzek_1851", "chlum_oddani_jan_podrouzek_1855", "chlum_krest_frantiska_podrouzkova_1854"],
              note="Přímý předek v 8. generaci (č. 380), usedlý jako sedlák a půlláník na rodovém gruntě čp. 31 v Chlumu. Narozen 14. 10. 1798 v Chlumu čp. 31 a téhož dne pokřtěn kaplanem Janem Michlíčkem jako syn sedláka Františka Podroužka (č. 760) a Magdaleny rozené Pátkové (č. 761). Manžel Anny roz. Rejnové z Kohoutova a otec půlláníka Jana Podroužka ml. (* 1829). Zemřel 2. 12. 1851 v Chlumu čp. 31 (v matrice zapsán věk 66 let, skutečný věk 53 let; tužkou připsáni sirotci Jan, Josef a Ant.)."),

    381: dict(n="Anna Rejnová", y="12. 5. 1795 – 4. 1. 1862", st="doc",
              otec=762, matka=763,
              f=["* 12. 5. 1795 Kohoutov čp. 5 (křest 12. 5. 1795)", "dcera Františka Rejného a Kateřiny", "× Jan Podroužek st.", "† 4. 1. 1862 Chlum čp. 33 (udáno 62 let, souchotiny)"],
              roz="Rejnová", bydl="Chlum čp. 31", puvod="Kohoutov čp. 5",
              r=["kohoutov_krest_anna_rejnova_1795", "chlum_krest_jan_podrouzek_1829", "chlum_oddani_jan_podrouzek_1855", "chlum_krest_frantiska_podrouzkova_1854", "chlum_umrti_anna_podrouzkova_1862"],
              note="Přímá předkyně v 8. generaci (č. 381). Narodila se 12. 5. 1795 v Kohoutově čp. 5 a téhož dne byla pokřtěna kaplanem Janem Michlíčkem jako dcera pololáníka Františka Rejného (č. 762) a Kateřiny (č. 763). Manželka půlláníka Jana Podroužka st. z Chlumu čp. 31 a matka půlláníka Jana Podroužka ml. (* 1829). Zemřela jako vdova 4. 1. 1862 v Chlumu čp. 33 na souchotiny (v matrice udán věk 62 let, ve skutečnosti 66 let; pohřbena 6. 1. 1862)."),

    383: dict(n="Anna Bártová", y="cca 1802 – 26. 11. 1855", st="doc",
              otec=766,
              f=["* cca 1802 (Dlouhý mlýn u Studnic / Dlouhá čp. 2)", "× Josef Řehák", "† 26. 11. 1855 Chlum čp. 120 (53 let, hlavnička)", "dcera mlynáře Františka Bárty"],
              roz="Bártová (Bartošová)", bydl="Chlum čp. 120", puvod="Dlouhý mlýn u Studnic / Dlouhá čp. 2",
              r=["chlum_umrti_anna_rehakova_1855", "chlum_oddani_jan_podrouzek_1855", "chlum_krest_frantiska_podrouzkova_1854"],
              note="Přímá předkyně v 8. generaci (č. 383), dcera mlynáře Františka Bárty z Dlouhého mlýna u Studnic (v zápisech z let 1854–1855 též z Dlouhé čp. 2 okresu poličského). Manželka domkaře Josefa Řeháka (Řeháčka) v Chlumu čp. 120 a matka Antonie provdané Podroužkové. Zemřela 26. 11. 1855 v Chlumu čp. 120 ve věku 53 let na hlavničku (pohřbena 28. 11. 1855)."),

    766: dict(n="František Bárta", y="před 1784 – před 1855", st="doc",
              f=["mlynář na Dlouhém mlýně u Studnic (Dlouhá čp. 2)", "otec Anny Bártové provd. Řehákové (* cca 1802)"],
              zam="mlynář", bydl="Dlouhý mlýn u Studnic / Dlouhá čp. 2", puvod="Dlouhá / Studnice",
              r=["chlum_umrti_anna_rehakova_1855", "chlum_oddani_jan_podrouzek_1855", "chlum_krest_frantiska_podrouzkova_1854"],
              note="Přímý předek v 9. generaci (č. 766), mlynář z Dlouhého mlýna u Studnic (v krucemburských matrikách z let 1854–1855 uváděn jako mlynář z Dlouhé čp. 2 okresu poličského). Otec Anny Bártové provdané Řehákové (č. 383) a Kateřiny Bártové († 14. 12. 1855 v Chlumu čp. 120 jako dcera již zemřelého Františka Bárty)."),

    756: dict(n="Václav Kasal", y="cca 1759 – ?", st="doc",
              f=["domkař a familiant v Krucemburku", "manžel Magdaleny Vytiskové", "otec Jana Kasala (* 1792)"],
              zam="domkař a familiant v Krucemburku", bydl="Krucemburk", puvod="Krucemburk",
              r=["krucemburk_oddani_vaclav_kasal_1785", "krucemburk_krest_jan_kasal_1792", "krucemburk_oddani_jan_kasal_apolena_kasalova_1816", "krucemburk_krest_josefa_kasalova_1817"],
              note="Přímý předek v 9. generaci (č. 756), domkař a familiant v Krucemburku (panství Polná). Manžel Magdaleny rozené Vytiskové (č. 757), otec domkaře Jana Kasala (* 1792, č. 378) a dědeček Josefy Kasalové (* 1817). Výslovně doložen v křestním zápisu syna Jana roku 1792 ('Wácslaw Kasal'), v oddacím zápisu syna Jana roku 1816 ('Jan Kasal syn Waclawa Kasala familianta') i v křestním zápisu vnučky Josefy roku 1817."),

    757: dict(n="Magdalena Kasalová", y="cca 1767 – ?", st="doc",
              f=["manželka Václava Kasala z Krucemburku", "matka Jana Kasala (* 1792)"],
              roz="Vytisková", bydl="Krucemburk", puvod="Krucemburk",
              r=["krucemburk_oddani_vaclav_kasal_1785", "krucemburk_krest_jan_kasal_1792"],
              note="Přímá předkyně v 9. generaci (č. 757), manželka domkaře Václava Kasala z Krucemburku. Matka Jana Kasala (* 3. 5. 1792 Krucemburk, č. 378) a prababička Jana Pospíchala (* 1847). Doložena v křestním zápisu syna Jana roku 1792 v Krucemburku ('Magdalena dcera Wytiskowa')."),

    758: dict(n="František Kasal", y="23. 4. 1760 – 4. 9. 1839", st="doc",
              f=["* cca 1754, Krucemburk čp. 23", "domkař, chalupník a familiant v Krucemburku čp. 23 a 43", "× Anna Krupková", "otec Apoleny Kasalové (* 1784)", "† 4. 9. 1839 Krucemburk čp. 43 (85 let)"],
              zam="chalupník, domkař a familiant v Krucemburku", bydl="Krucemburk čp. 43", puvod="Krucemburk čp. 23",
              r=["krucemburk_oddani_jan_kasal_apolena_kasalova_1816", "krucemburk_krest_apolena_kasalova_1784", "krucemburk_krest_josefa_kasalova_1817", "krucemburk_oddani_pospichal_kasalova_1836", "krucemburk_umrti_frantisek_kasal_1839"],
              note="Přímý předek v 9. generaci (č. 758), chalupník, domkař a familiant v Krucemburku čp. 23 a 43 (panství Polná). Manžel Anny rozené Krupkové a otec Apoleny Kasalové (* 1784, č. 379). Zemřel 4. 9. 1839 v Krucemburku čp. 43 jako žebrák ve věku 85 let (* cca 1754, v zápisu výslovně uveden původ z Krucemburku čp. 23)."),

    759: dict(n="Anna Krupková", y="před 1766 – ?", st="doc",
              f=["* Krucemburk", "× František Kasal", "matka Apoleny Kasalové (* 1784)"],
              roz="Krupková", bydl="Krucemburk čp. 43", puvod="Krucemburk",
              r=["krucemburk_krest_apolena_kasalova_1784", "krucemburk_krest_josefa_kasalova_1817"],
              note="Přímá předkyně v 9. generaci (č. 759). Manželka domkaře Františka Kasala v Krucemburku a matka Apoleny Kasalové (* 1784, č. 379). Doložena jako matka Anna v křestním zápisu dcery Apoleny roku 1784 a výslovně celým rodným příjmením v křestním zápisu vnučky Josefy roku 1817 ('matky Anny Krupkowý z Krucember.')."),


    746: dict(n="Jan Lepeník", y="cca 1763 – ?", st="doc",
              f=["sedlák v Hluboké čp. 34 (též psán Losenický)", "× Kateřina Cimplová", "otec Marie Lepeníkové (* 1791)"],
              zam="sedlák v Hluboké", bydl="Hluboká čp. 34", puvod="Hluboká čp. 34",
              r=["hluboka_oddani_jan_losenicky_1789", "hluboka_krest_marie_lepenikova_1791", "hluboka_oddani_josef_prochazka_1813", "hluboka_krest_frantisek_prochazka_1816", "hluboka_oddani_frantisek_prochazka_1846"],
              note="Přímý předek v 9. generaci (č. 746), sedlák v Hluboké čp. 34 (v matrikách psán jako Lepeník i Losenický). Manžel Kateřiny roz. Cimplové a otec Marie provdané Procházkové (* 28. 6. 1791)."),

    747: dict(n="Kateřina Cimplová", y="24. 10. 1768 – ?", st="doc",
              f=["× Jan Lepeník (Losenický)", "matka Marie Lepeníkové (* 1791)"],
              roz="Cimplová", bydl="Hluboká čp. 34", puvod="Hluboká",
              r=["hluboka_krest_katerina_cimplova_1768", "hluboka_oddani_jan_losenicky_1789", "hluboka_krest_marie_lepenikova_1791"],
              note="Přímá předkyně v 9. generaci (č. 747), manželka Jana Losenického (Lepeníka) v Hluboké čp. 34 a matka Marie (* 28. 6. 1791)."),

    748: dict(n="Matěj Křesťan", y="cca 1762 – ?", st="doc",
              f=["× Anna Vávrová", "otec Jana Křesťana"],
              bydl="Hluboká", puvod="Hluboká",
              r=["hluboka_oddani_matej_krestan_1784", "hluboka_krest_jan_krestan_1788", "hluboka_krest_frantiska_krestanova_1829"],
              note="Přímý předek v 9. generaci (č. 748), manžel Anny roz. Vávrové z Chlumětína a otec chalupníka Jana Křesťana. Doložen v křestním zápisu vnučky Františky roku 1829."),

    749: dict(n="Anna Vávrová", y="cca 1761 – ?", st="doc",
              f=["* Chlumětín", "× Matěj Křesťan", "matka Jana Křesťana"],
              roz="Vávrová", bydl="Hluboká", puvod="Chlumětín",
              r=["hluboka_oddani_matej_krestan_1784", "hluboka_krest_jan_krestan_1788", "hluboka_krest_frantiska_krestanova_1829"],
              note="Přímá předkyně v 9. generaci (č. 749), pocházela z Chlumětína. Manželka Matěje Křesťana a matka Jana Křesťana. Doložena v křestním zápisu vnučky Františky roku 1829."),

    740: dict(n="Jan Novák", y="před 1760 – ?", st="doc",
              f=["ze Svratoucha čp. 35", "otec Františka Nováka (* cca 1780)"],
              bydl="Svratouch čp. 35", puvod="Svratouch čp. 35",
              r=["svratouch_oddani_frantisek_novak_1805"],
              note="Obyvatel Svratoucha čp. 35, otec vojáka a kováře Františka Nováka (oddán 6. 2. 1805 ve Svratouchu čp. 65)."),

    742: dict(n="Jiří Teplý", y="před 1765 – † před 1805", st="doc",
              f=["invalida a výměnkář ze Svratoucha", "× Mariana", "† před 6. 2. 1805", "otec Josefy Novákové roz. Teplé (* cca 1787)"],
              zam="invalida / výměnkář ze Svratoucha", bydl="Svratouch", puvod="Svratouch",
              r=["svratouch_oddani_frantisek_novak_1805", "chlumetin_krest_anna_novakova_1814"],
              note="Invalida a výměnkář ze Svratoucha, manžel Mariany Teplé, otec Josefy provdané Novákové (1805). Zemřel před 6. 2. 1805."),

    743: dict(n="Mariana Teplá", y="před 1767 – ?", st="doc",
              f=["× Jiří Teplý", "matka Josefy Novákové roz. Teplé (* cca 1787)"],
              bydl="Svratouch", puvod="Svratouch",
              r=["chlumetin_krest_anna_novakova_1814"],
              note="Manželka Jiřího Teplého ze Svratoucha, doložena jako babička z matčiny strany při křtu vnučky Anny Novákové 6. 12. 1814 v Chlumětíně čp. 55 ('z Matky Mariany Teplowy')."),

    750: dict(n="Jakub Panský", y="před 1791 – ?", st="doc",
              f=["ze Slavětína (v zápisu 1846 uveden též jako František)", "× Rozálie Šalamounová", "otec Kateřiny Panské"],
              bydl="Slavětín", puvod="Slavětín",
              r=["hluboka_krest_frantiska_krestanova_1829", "hluboka_oddani_frantisek_prochazka_1846"],
              note="Přímý předek v 9. generaci (č. 750), otec Kateřiny roz. Panské. V křestním zápisu vnučky Františky roku 1829 uveden jako Jakub Panský ze Slavětína, v jejím oddacím zápisu roku 1846 jako Franta (František) Panský, obecník v Hluboké."),

    751: dict(n="Rozálie Šalamounová", y="před 1793 – ?", st="doc",
              f=["* Ždírec", "× Jakub Panský", "matka Kateřiny Panské"],
              roz="Šalamounová", bydl="Slavětín", puvod="Ždírec",
              r=["hluboka_krest_frantiska_krestanova_1829"],
              note="Přímá předkyně v 9. generaci (č. 751), pocházela ze Ždírce. Manželka Jakuba Panského ze Slavětína a matka Kateřiny Panské. Doložena v křestním zápisu vnučky Františky roku 1829."),

    752: dict(n="Vojtěch Pospíchal", y="před 1745 – před 1810", st="doc",
              f=["chalupník v Chlumu", "† před 1. 8. 1810", "otec Tomáše Pospíchala st. (* cca 1763/1764)"],
              zam="chalupník v Chlumu", bydl="Chlum", puvod="Chlum",
              r=["chlum_krest_tomas_pospichal_1810", "krucemburk_krest_vojtech_pospichal_1753"],
              note="Přímý předek v 9. generaci (č. 752), chalupník v Chlumu (panství Chrast). Otec domkaře Tomáše Pospíchala st. (č. 376, * cca 1763/1764) a dědeček krejčovského mistra Tomáše Pospíchala ml. (* 1810). V křestním zápisu vnuka Tomáše z 1. 8. 1810 je otec výslovně uveden jako 'Tomáš Pospjchal syn + Wogtěcha Pospjchala chalupnjka z Chlumu', což dokládá, že v srpnu 1810 byl již po smrti. (Pozn.: krucemburský křest Adalberta Pospíchala z 9. 4. 1753 je mladší jmenovec – otec Tomáše * cca 1763 musel být narozen nejpozději kolem roku 1745.)"),

    754: dict(n="Martin Pátek", y="před 1756 – ?", st="doc",
              f=["sedlák v Chlumu čp. 58, později domkař v Krucemburku čp. 122", "manžel Magdaleny", "otec Kateřiny Pátkové (* 1776)"],
              zam="sedlák v Chlumu čp. 58, domkař v Krucemburku čp. 122", bydl="Chlum čp. 58 / Krucemburk čp. 122", puvod="Chlum / Krucemburk",
              r=["krucemburk_krest_katerina_patkova_1776", "krucemburk_oddani_pospichal_patkova_1794", "chlum_krest_tomas_pospichal_1810", "krucemburk_oddani_pospichal_kasalova_1836", "chlum_krest_jan_pospichal_1847"],
              note="Přímý předek v 9. generaci (č. 754), sedlák v Chlumu čp. 58 (panství Chrást) a později domkař v Krucemburku čp. 122 (panství Polná). Manžel Magdaleny (č. 755), otec Kateřiny Pátkové (* 1776, č. 377) a dědeček krejčovského mistra Tomáše Pospíchala ml. (* 1810). Doložen v křestní matrice dcery Kateřiny 1776 ('Pátek Martinus rusticus et uxor Magdalena Subditi Chrastenses'), oddací matrice dcery 1794, křestním zápisu vnuka Tomáše 1810, oddacím zápisu vnuka 1836 i křestním zápisu pravnuka Jana 1847."),

    755: dict(n="Magdalena", y="* cca 1727 – † 22. 9. 1797", st="doc",
              f=["* cca 1727", "† 22. 9. 1797 Chlum čp. 58 (70 let, na souchoty)", "manželka Martina Pátka sedláka z Chlumu čp. 58", "matka Kateřiny Pátkové (* 1776)"],
              bydl="Chlum čp. 58", puvod="Chlum / Krucemburk",
              r=["krucemburk_krest_katerina_patkova_1776", "chlum_umrti_magdalena_patkova_1797"],
              note="Přímá předkyně v 9. generaci (č. 755), manželka sedláka Martina Pátka z Chlumu čp. 58 (panství Chrást). Matka Kateřiny Pátkové (* 9. 11. 1776 Chlum čp. 58, č. 377). Doložena v křestním zápisu dcery Kateřiny roku 1776 v Krucemburku ('Pátek Martinus rusticus et uxor Magdalena Subditi Chrastenses'). Zemřela 22. 9. 1797 v Chlumu čp. 58 na souchoty ve věku 70 let (narozena cca 1727), pohřbena 24. 9. 1797 kurátem Karlem Willarsem."),

    760: dict(n="František Podroužek", y="před 1780 – ?", st="doc",
              f=["sedlák v Chlumu čp. 31", "manžel Magdaleny Pátkové", "otec Jana Podroužka st. (* 1798)"],
              zam="sedlák v Chlumu čp. 31", bydl="Chlum čp. 31", puvod="Chlum",
              r=["chlum_krest_jan_podrouzek_1798", "chlum_krest_jan_podrouzek_1829"],
              note="Přímý předek v 9. generaci (č. 760), sedlák na rodovém gruntě v Chlumu čp. 31. Manžel Magdaleny rozené Pátkové (č. 761) a otec sedláka Jana Podroužka st. (č. 380). Doložen v křestním zápisu syna Jana roku 1798 i vnuka Jana Podroužka ml. roku 1829."),

    761: dict(n="Magdalena Pátková", y="před 1780 – ?", st="doc",
              otec=1522, matka=1523,
              f=["* Chlum", "dcera Václava Pátka sedláka ze Chlumu a Magdaleny", "manželka Františka Podroužka z Chlumu čp. 31"],
              roz="Pátková", bydl="Chlum čp. 31", puvod="Chlum",
              r=["chlum_krest_jan_podrouzek_1798", "chlum_krest_jan_podrouzek_1829"],
              note="Přímá předkyně v 9. generaci (č. 761), dcera sedláka Václava Pátka ze Chlumu (č. 1522) a jeho manželky Magdaleny (č. 1523). Manželka sedláka Františka Podroužka z Chlumu čp. 31 (č. 760) a matka Jana Podroužka st. (č. 380). Doložena v křestním zápisu syna Jana roku 1798 ('Magdalena dcera Wáclawa Pátka sedláka a Magdaleny') i vnuka Jana Podroužka ml. roku 1829."),

    762: dict(n="František Rejný", y="* 5. 10. 1767 – ?", st="doc",
              otec=1524, matka=1525,
              f=["* 5. 10. 1767 Kohoutov (křest 6. 10. 1767 Krucemburk)", "pololáník a čtvrtník v Kohoutově čp. 5", "× 26. 1. 1790 Kohoutov (Kateřina Bislavská)", "otec Anny provdané Podroužkové (* 1795)"],
              zam="pololáník a čtvrtník v Kohoutově čp. 5", bydl="Kohoutov čp. 5", puvod="Kohoutov",
              r=["krucemburk_krest_frantisek_rejna_1767", "kohoutov_oddani_frantisek_rejna_1790", "kohoutov_krest_anna_rejnova_1795", "chlum_krest_jan_podrouzek_1829"],
              note="Přímý předek v 9. generaci (č. 762), pololáník a čtvrtník na selském gruntě v Kohoutově čp. 5 (farnost Krucemburk). Narozen 5. 10. 1767 v Kohoutově a pokřtěn 6. 10. 1767 ve farním kostele v Krucemburku kaplanem Františkem Jaulem jako syn Jana syna Jana Rejného (č. 1524) a Anny rozené Jana Nováka (č. 1525). Dne 26. 1. 1790 se v Kohoutově čp. 5 jako dvaadvacetiletý oženil s patnáctiletou Kateřinou (č. 763). Otec Anny provdané Podroužkové (* 1795, č. 381). Doložen v křestní matrice Krucemburku 1767, v matrice oddaných Kohoutova 1790 i v křestních zápisech dcery a vnuka."),

    763: dict(n="Kateřina Bislavská", y="* 25. 2. 1775 – ?", st="doc",
              otec=1526, matka=1527,
              f=["* 25. 2. 1775 Krucemburk čp. 116 (křest 28. 2. 1775)", "dcera tesaře Václava Bislavského", "× 26. 1. 1790 Kohoutov (František Rejný)", "matka Anny provdané Podroužkové (* 1795)"],
              roz="Bislavská", bydl="Kohoutov čp. 5", puvod="Krucemburk čp. 116",
              r=["krucemburk_krest_katerina_bislavska_1775", "kohoutov_oddani_frantisek_rejna_1790", "kohoutov_krest_anna_rejnova_1795", "chlum_krest_jan_podrouzek_1829"],
              note="Přímá předkyně v 9. generaci (č. 763). Narozena 25. 2. 1775 v Krucemburku čp. 116 a pokřtěna 28. 2. 1775 ve farním kostele v Krucemburku kaplanem Janem Daňkem jako dcera tesaře Václava Bislavského / Bislauška (č. 1526) a Magdaleny rozené Špringerové (č. 1527). Dne 26. 1. 1790 se v Kohoutově čp. 5 jako patnáctiletá provdala za dvaadvacetiletého sedláka Františka Rejného (č. 762). V oddacím zápisu 1790 i v křestním zápisu dcery Anny (* 1795) je uváděna jako Kateřina Bislavská / Bislaušková; v pozdějším zápisu vnuka Jana Podroužka ml. roku 1829 byl zapsán odkaz na spřízněnou rodinu Stehnů z Kohoutova."),

    272: dict(n="Petr Jirkovský", y="cca 1755 – 13. 12. 1800", st="doc",
              otec=544,
              f=["* cca 1755 (Močerady)", "domkař/chalupník a podruh v Zichově čp. 4, 8 a 14", "× 19. 11. 1776 Koloveč Zuzana Málková", "† 13. 12. 1800 Zichov čp. 14 (45 let)"],
              zam="domkař (Häusler) a podruh v Zichově", bydl="Zichov čp. 8 / čp. 14", puvod="Močerady čp. 18",
              r=["kolovec_oddani_petr_jirkovsky_1776", "zichov_krest_vaclav_jirkovsky_1787", "zichov_umrti_petr_jirkovsky_1800", "kutna_hora_oddani_vaclav_jirkovsky_1825", "kutna_hora_krest_frantisek_jirkovsky_1826"],
              note="Přímý předek v 8. generaci (č. 272), manželský syn po zemřelém sedlákovi Tomáši Jirkovském z Močerad čp. 18 (panství Chudenice). Dne 19. 11. 1776 se v Kolovči oženil se Zuzanou roz. Málkovou ze Slatiny čp. 36; poté žil v Zichově čp. 4, 8 a 14. Zemřel 13. 12. 1800 v Zichově čp. 14 ve věku 45 let (* cca 1755). Otec invalidy Václava Jirkovského (* 20. 11. 1787, č. 136)."),
    273: dict(n="Zuzana Jirkovská", y="cca 1756 – 12. 12. 1816", st="doc",
              matka=547,
              f=["* cca 1756 (Slatina u Chudenic)", "× 19. 11. 1776 Koloveč Petr Jirkovský", "† 12. 12. 1816 Zichov čp. 14 (60 let, vdova)"],
              roz="Málková", bydl="Zichov čp. 8 / čp. 14", puvod="Slatina čp. 36 (u Chudenic)",
              r=["kolovec_oddani_petr_jirkovsky_1776", "zichov_krest_vaclav_jirkovsky_1787", "zichov_umrti_zuzana_jirkovska_1816", "kutna_hora_krest_frantisek_jirkovsky_1826"],
              note="Přímá předkyně v 8. generaci (č. 273), dcera Markéty Málkové ze Slatiny čp. 36 (panství Chudenice). Dne 19. 11. 1776 se v Kolovči provdala za Petra Jirkovského z Močerad čp. 18; zemřela jako vdova 12. 12. 1816 v Zichově čp. 14 ve věku 60 let (* cca 1756). Matka Václava Jirkovského (* 20. 11. 1787 Zichov čp. 8, č. 136)."),
    544: dict(n="Tomáš Jirkovský", y="† před 19. 11. 1776", st="doc",
              f=["sedlák v Močeradech čp. 18 (panství Chudenice)", "† před 19. 11. 1776"],
              zam="sedlák v Močeradech čp. 18", bydl="Močerady čp. 18", puvod="Močerady čp. 18",
              r=["kolovec_oddani_petr_jirkovsky_1776"],
              note="Přímý předek v 9. generaci (č. 544), sedlák (rusticus) v Močeradech čp. 18 na panství Chudenice (zemřel před sňatkem syna Petra 19. 11. 1776)."),
    547: dict(n="Markéta Málková", y="", st="doc",
              f=["ze Slatiny čp. 36 (panství Chudenice)"],
              bydl="Slatina čp. 36 (u Chudenic)", puvod="Slatina čp. 36 (u Chudenic)",
              r=["kolovec_oddani_petr_jirkovsky_1776"],
              note="Přímá předkyně v 9. generaci (č. 547), ze Slatiny čp. 36 na panství Chudenice. Matka Zuzany Málkové provdané Jirkovské (× 19. 11. 1776 Koloveč, č. 273)."),
    274: dict(n="Jan Tomašík", y="", st="doc",
              f=["obyvatel v Čáslavi čp. 71 a Kutné Hoře čp. 533", "× Barbora roz. Brabcová"],
              zam="obyvatel a nádeník v Čáslavi a Kutné Hoře", bydl="Čáslav čp. 71 / Kutná Hora čp. 533", puvod="Čáslav / Kutná Hora",
              r=["caslav_krest_anna_tomasikova_1799", "kutna_hora_oddani_vaclav_jirkovsky_1825", "kutna_hora_krest_frantisek_jirkovsky_1826"],
              note="Přímý předek v 8. generaci (č. 274), obyvatel v Čáslavi čp. 71 (1799), později nádeník v Kutné Hoře čp. 533. Otec Anny Jirkovské roz. Tomašíkové (* 1799, č. 137)."),
    275: dict(n="Barbora Tomašíková", y="", st="doc",
              f=["× Jan Tomašík"],
              roz="Brabcová", bydl="Čáslav čp. 71 / Kutná Hora čp. 533", puvod="Čáslav?",
              r=["caslav_krest_anna_tomasikova_1799", "kutna_hora_krest_frantisek_jirkovsky_1826"],
              note="Přímá předkyně v 8. generaci (č. 275), podle matriky narozených v Čáslavi (1799) Barbora roz. Brabcová, manželka Jana Tomáše (Tomašíka) a matka Anny Jirkovské (* 1799, č. 137). (V pozdějším zápisu z r. 1826 v Kutné Hoře uvedena jako Anna roz. Marianová z Březic — možná druhá manželka či písařská záměna.)"),
    279: dict(n="Marie Franzová", y="", st="doc",
              f=["ze Smíchova"],
              roz="Wolitzká", bydl="Smíchov", puvod="Smíchov",
              r=["sv_frantisek_oddani_frantisek_jirkovsky_1852"],
              note="Přímá předkyně v 8. generaci (č. 279), rozená Wolitzká ze Smíchova. Matka Barbory Franzové (č. 139)."),
    280: dict(n="Vojtěch Tichý", y="před 1765–?", st="doc",
              f=["z Hudčic čp. 8 (panství Březnice)", "otec Josefa Tichého (* cca 1783)"],
              bydl="Hudčice čp. 8", puvod="Hudčice čp. 8",
              r=["koupe_oddani_josef_tichy_1818"],
              note="Obyvatel Hudčic čp. 8 na březnickém panství, otec vysloužilého vojáka Josefa Tichého (oddán 24. 11. 1818 v Koupi čp. 41)."),

    282: dict(n="Pavel Šatava (Havel Šatra)", y="před 1770–?", st="doc",
              f=["podruh a domkař v Koupi čp. 43 (farnost Bělčice)", "× Alžběta Křížková"],
              zam="podruh a domkař", bydl="Koupě čp. 43", puvod="Koupě čp. 43",
              r=["koupe_krest_anna_satavova_1789", "koupe_oddani_josef_tichy_1818", "breznice_krest_frantisek_tichy_1819"],
              note="Přímý předek v 8. generaci (č. 282), podruh (1789) a domkař (1818) v Koupi čp. 43 (farnost Bělčice). Manžel Alžběty roz. Křížkové a otec Anny Tiché roz. Šatavové (* 6. 1. 1789). V březnické matrice 1819 zapsán chybně jako Havel Šatra."),
    283: dict(n="Alžběta Šatavová", y="před 1770–?", st="doc",
              f=["× Pavel Šatava"],
              roz="Křížková (Balková?)", bydl="Koupě čp. 43", puvod="Koupě čp. 43",
              r=["koupe_krest_anna_satavova_1789", "koupe_oddani_josef_tichy_1818", "breznice_krest_frantisek_tichy_1819"],
              note="Přímá předkyně v 8. generaci (č. 283), manželka domkaře Pavla Šatavy v Koupi čp. 43. V oddacím zápisu dcery 1818 v Bělčicích uvedena jako Alžběta rozená Křížková (v březnické matrice 1819 jako Balková z Hutě)."),
    292: dict(n="Karel Boháček", y="před 1745–?", st="doc",
              f=["z Čechtic", "× Anna", "otec sklenáře Jakuba Boháčka (* 21. 7. 1765)"],
              bydl="Čechtice", puvod="Čechtice",
              r=["cechtice_krest_jakub_bohacek_1765"],
              note="Otec čechtického měšťana a sklenáře Jakuba Boháčka (* 21. 7. 1765, Čechtice 04, pag. 445, sn. 226)."),

    293: dict(n="Anna Boháčková", y="před 1747–?", st="doc",
              f=["× Karel Boháček", "matka sklenáře Jakuba Boháčka (* 21. 7. 1765)"],
              bydl="Čechtice", puvod="Čechtice",
              r=["cechtice_krest_jakub_bohacek_1765"],
              note="Manželka Karla Boháčka z Čechtic a matka Jakuba Boháčka (* 21. 7. 1765, Čechtice 04, pag. 445, sn. 226)."),

    294: dict(n="Jan Žebráček", y="", st="doc",
              f=["z Křivsoudova", "× Barbora Jelenková"],
              bydl="Křivsoudov", puvod="Křivsoudov",
              r=["cechtice_krest_josefa_bohackova_1805"],
              note="Přímý předek v 8. generaci (č. 294) z Křivsoudova. Manžel Barbory roz. Jelenkové a otec Anny Kateřiny Boháčkové (č. 147)."),
    295: dict(n="Barbora Žebráčková", y="", st="doc",
              f=["z Křivsoudova", "× Jan Žebráček"],
              roz="Jelenková", bydl="Křivsoudov", puvod="Křivsoudov",
              r=["cechtice_krest_josefa_bohackova_1805"],
              note="Přímá předkyně v 8. generaci (č. 295) z Křivsoudova, rozená Jelenková. Manželka Jana Žebráčka a matka Anny Kateřiny Boháčkové (č. 147)."),
    296: dict(n="Tomáš Grubner", y="", st="doc",
              f=["z Vižiny", "otec Františka Grubnera (* kolem 1769)"],
              bydl="Vižina", puvod="Vižina",
              r=["osov_oddani_frantisek_grubner_1802"],
              note="Přímý předek v 8. generaci (č. 296) z Vižiny na osovském panství. Otec šenkýře Františka Grubnera (* kolem 1769)."),
    298: dict(n="Jan Berger", y="* cca 1743 – † 8. 1. 1803", st="doc",
              f=["* cca 1743", "šenkýř ze Skřiplu čp. 11, rychtář ve Vižině", "× Anna", "† 8. 1. 1803 Skřipel čp. 11 (60 let)", "otec Anny Grubnerové roz. Bergerové (* 28. 10. 1772)"],
              zam="šenkýř ze Skřiplu / rychtář ve Vižině", bydl="Skřipel čp. 11 / Vižina", puvod="Skřipel",
              r=["osov_krest_anna_bergerova_1772", "osov_oddani_frantisek_grubner_1802", "osov_umrti_jan_berger_1803", "osov_krest_antonin_grubner_1810"],
              note="Přímý předek v 8. generaci (č. 298), šenkýř ze Skřiplu čp. 11 (1772–1803) a rychtář ve Vižině, manžel Anny (č. 299). Při křtu dcery Anny (* 28. 10. 1772, Osov 06, pag. 5, sn. 4) zapsáno příjmení jako Frager (v indexu Berger). Zemřel 8. 1. 1803 ve Skřiplu čp. 11 ve věku 60 let na stržení jater (matrika Osov 18, pag. 48, sn. 26)."),
    299: dict(n="Anna Bergerová", y="před 1756–?", st="doc",
              f=["× Jan Berger (Frager)", "matka Anny Grubnerové roz. Bergerové (* 28. 10. 1772 Skřipel čp. 11)"],
              bydl="Skřipel čp. 11", puvod="Skřipel",
              r=["osov_krest_anna_bergerova_1772"],
              note="Přímá předkyně v 8. generaci (č. 299), manželka šenkýře Jana Bergera (psáno Frager) ze Skřiplu čp. 11 a matka Anny Grubnerové roz. Bergerové (* 28. 10. 1772, Osov 06, pag. 5, sn. 4)."),
    300: dict(n="Karel Klauda", y="* cca 1710 – † 12. 4. 1786", st="doc",
              f=["poddaný v Dobříši čp. 53", "× Mariana", "otec Antonína Klaudyho (* 13. 6. 1759)", "† 12. 4. 1786 Dobříš čp. 53 (76 let, na hlavničku)"],
              bydl="Dobříš čp. 53", puvod="Dobříš",
              r=["dobris_krest_antonin_klaudy_1759", "dobris_umrti_karel_klauda_1786"],
              note="Přímý předek v 8. generaci (č. 300), poddaný v Dobříši čp. 53, otec Antonína Klaudyho (* 13. 6. 1759, Dobříš 03, fol. 153, sn. 80). Zemřel 12. 4. 1786 v Dobříši čp. 53 ve věku 76 let na hlavničku (matrika Dobříš 23, pag. 5, sn. 5; v matrice i indexu Dobříš 31 zapsán jako Karel Klouda)."),
    301: dict(n="Mariana Klaudová", y="", st="doc",
              f=["poddaná v Dobříši", "× Karel Klauda", "matka Antonína Klaudyho (* 13. 6. 1759)"],
              bydl="Dobříš", puvod="Dobříš",
              r=["dobris_krest_antonin_klaudy_1759"],
              note="Přímý předek v 8. generaci (č. 301), manželka Karla Klaudy z Dobříše, matka Antonína Klaudyho (* 13. 6. 1759)."),
    302: dict(n="Vojtěch Patrašek", y="* 24. 4. 1735 – ?", st="doc",
              otec=604, matka=605,
              f=["* 24. 4. 1735 Druhlice", "svobodný sedlák v Druhlicích čp. 22 / 50", "× listopad 1766 (Magdalena Kodímová)", "živ 29. 5. 1798; v Druhlicích 1798–1823 nezemřel"],
              zam="svobodník v Druhlicích", bydl="Druhlice čp. 22 / 50", puvod="Druhlice",
              r=["svatepole_krest_vojtech_patrasek_1735", "svatepole_krest_eva_patraskova_1776", "svatepole_krest_rozalie_patraskove_1787", "svatepole_oddani_antonin_klaudy_1798", "dobris_krest_barbora_klaudyova_1815"],
              note="Přímý předek v 8. generaci (č. 302), svobodný sedlák (rusticus liber / mann) v Druhlicích čp. 22 (později čp. 50) u Dobříše. Pokřtěn 24. 4. 1735 ve Svatém Poli jako Vojtěch Jiří Antonín, syn svobodného člověka Štěpána Patraška a Kateřiny. V listopadu 1766 se oženil s Magdalenou roz. Kodímovou (doloženo indexem Svaté Pole 09 a křtem dcery Rozálie 1787); otec Evy Klaudyové roz. Patraškové (* 8. 1. 1776, č. 151). V Druhlicích za roky 1798–1823 (Svaté Pole 07–08) jeho úmrtí není zapsáno."),
    303: dict(n="Magdalena Patrašková", y="* cca 1745 – † 22. 10. 1808", st="doc",
              f=["rozená Kodímová (Kodímka)", "× listopad 1766 (Vojtěch Patrašek)", "† 22. 10. 1808 Druhlice čp. 22 (svobodnice, 63 let)"],
              roz="Kodímová", bydl="Druhlice čp. 22 / 50", puvod="Druhlice",
              r=["svatepole_krest_eva_patraskova_1776", "svatepole_krest_rozalie_patraskove_1787", "druhlice_umrti_magdalena_patraskova_1808"],
              note="Přímá předkyně v 8. generaci (č. 303), rozená Kodímová (Kodímka), manželka svobodného sedláka Vojtěcha Patraška z Druhlic čp. 22 (sňatek v listopadu 1766 dle indexu Svaté Pole 09) a matka Evy Klaudyové roz. Patraškové (* 8. 1. 1776, č. 151). Zemřela 22. 10. 1808 v Druhlicích čp. 22 jako svobodnice ve věku 63 let (* cca 1745)."),
    304: dict(n="Michal Tomíček", y="31. 8. 1759 – 14. 11. 1834", st="doc",
              otec=608, matka=609,
              f=["* 31. 8. 1759 Poniklá", "pekař a výměnkář v Poniklé čp. 91 a 108", "× 28. 11. 1786 Poniklá (Eleonora Šírová)", "† 14. 11. 1834 Poniklá čp. 91 (75 let)"],
              zam="pekař v Poniklé", bydl="Poniklá čp. 91 a 108", puvod="Poniklá čp. 91",
              r=["ponikla_krest_michal_tomicek_1759", "ponikla_oddani_michal_tomicek_1786", "ponikla_krest_michal_tomicek_1796", "ponikla_oddani_michal_tomicek_1818", "ponikla_umrti_michal_tomicek_1834"],
              note="Přímý předek v 8. generaci (č. 304), pekař a výměnkář v Poniklé čp. 91 a 108. Pokřtěn 31. 8. 1759 v Poniklé jako Jan Michal, syn sedláka Jana Tomíčka a Johany (v oddací matrice 1786 uveden přípisem jako 30. 9. 1759). Dne 28. 11. 1786 se v Poniklé oženil s Eleonorou roz. Šírovou z Poniklé čp. 110. Zemřel 14. 11. 1834 v Poniklé čp. 91."),
    305: dict(n="Eleonora Tomíčková", y="* cca 1766 – † 7. 4. 1831", st="doc",
              otec=610, matka=611,
              f=["* cca 1766 Poniklá čp. 110", "dcera Františka Šíra a Marie", "× 28. 11. 1786 Poniklá (Michal Tomíček)", "† 7. 4. 1831 Poniklá čp. 91 (62 let)"],
              roz="Šírová", bydl="Poniklá čp. 91 a 108", puvod="Poniklá čp. 110",
              r=["ponikla_oddani_michal_tomicek_1786", "ponikla_krest_michal_tomicek_1796", "ponikla_oddani_michal_tomicek_1818", "ponikla_umrti_eleonora_tomickova_1831"],
              note="Přímá předkyně v 8. generaci (č. 305), rozená Šírová (dcera Františka Šíra a Marie z Poniklé čp. 110). Dne 28. 11. 1786 se ve věku 20 let v Poniklé provdala za pekaře Michala Tomíčka z čp. 91. Zemřela 7. 4. 1831 v Poniklé čp. 91 ve věku udaném jako 62 let na zápal plic. Matka Michala Tomíčka (* 1796)."),
    306: dict(n="Jerolím Skalský", y="1. 7. 1769 – 17. 12. 1851", st="doc",
              otec=612, matka=613,
              f=["* 1. 7. 1769 Poniklá", "podruh, sedlák a výměnkář v Poniklé čp. 89", "× 6. 2. 1796 Poniklá (Johana Nosková)", "† 17. 12. 1851 Poniklá čp. 89 (82 let)"],
              zam="sedlák v Poniklé", bydl="Poniklá čp. 89", puvod="Poniklá čp. 89",
              r=["ponikla_krest_jerolim_skalsky_1769", "ponikla_oddani_jerolim_skalsky_1796", "ponikla_krest_anna_skalska_1801", "ponikla_oddani_michal_tomicek_1818", "ponikla_krest_josef_tomicek_1824", "ponikla_umrti_johana_skalska_1847", "ponikla_umrti_jerolim_skalsky_1851"],
              note="Přímý předek v 8. generaci (č. 306), podruh, sedlák a výměnkář v Poniklé čp. 89. Pokřtěn 1. 7. 1769 v Poniklé jako vlastní syn Jana Skalského a Alžběty. Dne 6. 2. 1796 se v Poniklé oženil s Johanou roz. Noskovou z Poniklé čp. 28. Zemřel 17. 12. 1851 v Poniklé čp. 89."),
    307: dict(n="Johana Skalská", y="19. 8. 1777 – 31. 10. 1847", st="doc",
              otec=614, matka=615,
              f=["* 19. 8. 1777 Poniklá čp. 28", "dcera sedláka Ignáce Noska a Marie", "× 6. 2. 1796 Poniklá (Jerolím Skalský)", "† 31. 10. 1847 Poniklá čp. 89 (70 let)"],
              roz="Nosková", bydl="Poniklá čp. 89", puvod="Poniklá čp. 28",
              r=["ponikla_krest_johana_noskova_1777", "ponikla_oddani_jerolim_skalsky_1796", "ponikla_krest_anna_skalska_1801", "ponikla_oddani_michal_tomicek_1818", "ponikla_krest_josef_tomicek_1824", "ponikla_umrti_johana_skalska_1847"],
              note="Přímá předkyně v 8. generaci (č. 307), rozená Nosková, pokřtěna 19. 8. 1777 v Poniklé čp. 28 jako Johana Alžběta, dcera Ignáce Noska a Marie (v oddací matrice 1796 uvedena přípisem jako 13. 10. 1777). Dne 6. 2. 1796 se v Poniklé provdala za Jerolíma Skalského z čp. 89. Zemřela 31. 10. 1847 v Poniklé čp. 89."),
    308: dict(n="František Harrer", y="fl. 1770", st="doc",
              f=["obyvatel / měšťan v Novém Kolíně (Incola Neo-Coliniensis, Dni Francisci Harer)", "× Kateřina"],
              bydl="Kolín", puvod="Kolín",
              r=["kolin_krest_josef_harrer_1770"],
              note="Přímý předek v 8. generaci (č. 308), obyvatel/měšťan v Novém Kolíně (psán s titulem Dominus). Manžel Kateřiny a otec Josefa Františka Harrera (* 14. 3. 1770)."),
    309: dict(n="Kateřina Harrerová", y="fl. 1770", st="doc",
              f=["× František Harrer", "manželka Františka Harrera v Kolíně"],
              bydl="Kolín",
              r=["kolin_krest_josef_harrer_1770"],
              note="Přímá předkyně v 8. generaci (č. 309), manželka kolínského obyvatele/měšťana Františka Harrera a matka Josefa Františka Harrera (* 14. 3. 1770)."),
    312: dict(n="Josef Halík", y="", st="doc",
              f=["sedlák v Novém Brázdimě čp. 17", "× Lidmila z Veleně"],
              zam="sedlák v Novém Brázdimě", bydl="Nový Brázdim čp. 17", puvod="Nový Brázdim čp. 17",
              r=["drevcice_oddani_josef_halik_1832"],
              note="Přímý předek v 8. generaci (č. 312), sedlák v Novém Brázdimě čp. 17. Manžel Lidmily z Veleně a otec Josefa Halíka st. (* cca 1813). V únoru 1832 podepsal svolení ke sňatku svého neplnoletého syna v Dřevčicích."),
    313: dict(n="Lidmila Halíková", y="cca 1788–17. 8. 1831", st="doc",
              f=["* cca 1788", "z Veleně (panství Pakoměřice)", "× Josef Halík", "† 17. 8. 1831 Nový Brázdim čp. 17 (ve věku 43 let)"],
              roz="Horčicová?", bydl="Nový Brázdim čp. 17", puvod="Veleň",
              r=["novy_brazdim_umrti_lidmila_halikova_1831", "drevcice_oddani_josef_halik_1832"],
              note="Přímá předkyně v 8. generaci (č. 313), narozena kolem r. 1788, pocházela z Veleně (panství Pakoměřice). Manželka sedláka Josefa Halíka z Nového Brázdima čp. 17 a matka Josefa Halíka st. Zemřela 17. 8. 1831 v Novém Brázdimě čp. 17 ve věku 43 let na úbytě."),
    314: dict(n="Jan Záruba", y="* 17. 5. 1780 – † 2. 3. 1864", st="doc",
              otec=628, matka=629,
              f=["* 17. 5. 1780 Dřevčice čp. 6", "sedlák a rychtář v Dřevčicích čp. 29", "× 13. 2. 1798 Vinoř čp. 24 (Barbora Jindřichová/Šindelková)", "† 2. 3. 1864 Dřevčice čp. 29 (84 let)"],
              zam="sedlák a rychtář v Dřevčicích", bydl="Dřevčice čp. 29", puvod="Dřevčice čp. 6",
              r=["drevcice_krest_jan_zaruba_1780", "vinor_oddani_jan_zaruba_1798", "drevcice_krest_anna_zarubova_1813", "drevcice_krest_anna_zarubova_1808", "drevcice_oddani_josef_halik_1832", "drevcice_umrti_jan_zaruba_1864"],
              note="Přímý předek v 8. generaci (č. 314). Narodil se 17. 5. 1780 v Dřevčicích čp. 6 jako syn sedláka a rychtáře Václava Záruby (č. 628) a Anny roz. Švančarové (č. 629). Dne 13. 2. 1798 se jako 18letý ve Vinoři oženil se 17letou Barborou, dcerou vinořského sedláka Matěje Jindřicha (Šindelky). Působil jako sedlák a rychtář v Dřevčicích čp. 29, kde také 2. 3. 1864 zemřel jako vdovec a výměnkář ve věku 84 let."),
    315: dict(n="Barbora Zárubová", y="* cca 1781 – † 24. 3. 1854", st="doc",
              otec=630,
              f=["* cca 1781 Vinoř čp. 3", "dcera sedláka Matěje Jindřicha (Šindelky) z Vinoře", "× 13. 2. 1798 Vinoř čp. 24 (Jan Záruba)", "† 24. 3. 1854 Dřevčice čp. 29 (72 let)"],
              roz="Jindřichová (Šindelková)", bydl="Dřevčice čp. 29", puvod="Vinoř čp. 3",
              r=["vinor_oddani_jan_zaruba_1798", "drevcice_krest_anna_zarubova_1813", "drevcice_krest_anna_zarubova_1808", "drevcice_oddani_josef_halik_1832", "drevcice_umrti_barbora_zarubova_1854"],
              note="Přímá předkyně v 8. generaci (č. 315), rozená z Vinoře čp. 3. Při sňatku 13. 2. 1798 ve Vinoři (17 let) byla zapsána jako dcera vinořského sedláka Matěje Jindřicha; v dřevčických křestních a oddacích matrikách byla později zapisována jako Šindelková / Tšindylková z Úhonic (zkomolenina Vinoře). Zemřela 24. 3. 1854 v Dřevčicích čp. 29 ve věku 72 let."),
    316: dict(n="Martin Procházka", y="", st="doc",
              f=["zednický mistr v Lenešicích / v Braníku", "× Anna Nováková"],
              zam="zednický mistr v Lenešicích", bydl="Lenešice / Braník", puvod="Lenešice",
              r=["minice_oddani_vaclav_prochazka_1820", "minice_krest_marie_prochazkova_1833"],
              note="Přímý předek v 8. generaci (č. 316), při sňatku syna r. 1820 uváděn z Braníka, r. 1833 jako mistr zednický z Lenešic (u Loun). Manžel Anny roz. Novákové z Velkých Stránčic a otec Václava Procházky z Holubic čp. 4."),
    317: dict(n="Anna Procházková", y="", st="doc",
              f=["z Velkých Stránčic", "evangelického augsburského vyznání (A. C.)", "× Martin Procházka"],
              roz="Nováková", bydl="Lenešice", puvod="Velké Stránčice",
              r=["minice_krest_marie_prochazkova_1833"],
              note="Přímá předkyně v 8. generaci (č. 317), rozená Nováková z Velkých Stránčic, evangelického augsburského vyznání (A. C.). Manželka zednického mistra Martina Procházky z Lenešic a matka Václava Procházky."),
    318: dict(n="Jan Šára", y="7. 5. 1769–26. 1. 1837", st="doc",
              otec=636, matka=637,
              f=["* 7. 5. 1769, Holubice", "× 27. 2. 1786 Anna Štěpánková-Růžková (Minice)", "† 26. 1. 1837, Holubice čp. 4", "sedlák a výminkář v Holubicích čp. 4", "syn Matěje Šáry a Magdaleny roz. Jelínkové"],
              zam="sedlák a výměnkář v Holubicích", bydl="Holubice čp. 4", puvod="Holubice čp. 4",
              r=["minice_krest_jan_sara_1769", "minice_oddani_jan_sara_1786", "minice_krest_barbora_sarova_1797", "minice_oddani_vaclav_prochazka_1820", "minice_krest_marie_prochazkova_1833", "minice_umrti_jan_sara_1837", "minice_umrti_anna_sarova_1843"],
              note="Přímý předek v 8. generaci (č. 318), narozen 7. 5. 1769 v Holubicích jako syn sedláka Matěje Šáry a Magdaleny roz. Jelínkové. Dne 27. 2. 1786 se (psán jako 18letý) v Minicích oženil s Annou roz. Štěpánkovou-Růžkovou z Minic čp. 23; sedlák a výminkář v Holubicích čp. 4, otec Barbory Procházkové roz. Šárové (* 3. 12. 1797). Zemřel 26. 1. 1837 v Holubicích čp. 4 (udáno 70 let, skutečný věk 67 let)."),
    319: dict(n="Anna Šárová", y="21. 7. 1766–19. 10. 1843", st="doc",
              otec=638, matka=639,
              f=["* 21. 7. 1766, Minice", "× 27. 2. 1786 Jan Šára (Minice)", "† 19. 10. 1843, Holubice čp. 4", "dcera šenkýře Františka Štěpánka (Růžky) a Eleonory z Minic"],
              roz="Růžková", bydl="Holubice čp. 4", puvod="Minice čp. 23",
              r=["minice_krest_anna_stepankova_1766", "minice_oddani_jan_sara_1786", "minice_krest_barbora_sarova_1797", "minice_krest_marie_prochazkova_1833", "minice_umrti_anna_sarova_1843"],
              note="Přímá předkyně v 8. generaci (č. 319), narozena 21. 7. 1766 v Minicích (pokřtěna 22. 7. jako Anna Rosalia), dcera šenkýře Františka Štěpánka (příjmím Růžky) a Eleonory. Dne 27. 2. 1786 se ve věku 19 let v Minicích provdala za Jana Šáru z Holubic čp. 4; matka Barbory Procházkové roz. Šárové (* 3. 12. 1797). Zemřela jako vdova a výměnkářka 19. 10. 1843 v Holubicích čp. 4 přesně ve věku 77 let."),

    604: dict(n="Štěpán Patrašek", y="", st="doc",
              f=["svobodný člověk (homo liber) v Druhlicích", "× Kateřina"],
              zam="svobodník v Druhlicích", bydl="Druhlice", puvod="Druhlice",
              r=["svatepole_krest_vojtech_patrasek_1735"],
              note="Přímý předek v 9. generaci (č. 604), svobodný člověk (homo liber) v Druhlicích. Manžel Kateřiny a otec Vojtěcha Patraška (* 24. 4. 1735, č. 302)."),
    605: dict(n="Kateřina Patrašková", y="", st="doc",
              f=["× Štěpán Patrašek"],
              bydl="Druhlice", puvod="Druhlice",
              r=["svatepole_krest_vojtech_patrasek_1735"],
              note="Přímá předkyně v 9. generaci (č. 605), manželka svobodného člověka Štěpána Patraška z Druhlic a matka Vojtěcha Patraška (* 24. 4. 1735, č. 302)."),

    608: dict(n="Jan Tomíček", y="cca 1730 – 16. 5. 1813", st="doc",
              f=["rolník a vejměník v Poniklé čp. 91", "× Johana", "otec pekaře Michala Tomíčka (* 1759)", "† 16. 5. 1813 Poniklá čp. 91 (83 let, souchotiny)"],
              zam="rolník a vejměník v Poniklé", bydl="Poniklá čp. 91", puvod="Poniklá",
              r=["ponikla_krest_michal_tomicek_1759", "ponikla_oddani_michal_tomicek_1786", "ponikla_umrti_jan_tomicek_1813"],
              note="Přímý předek v 9. generaci (č. 608), rolník a vejměník v Poniklé čp. 91. Manžel Johany a otec pekaře Michala Tomíčka (* 1759). Zemřel 16. 5. 1813 v Poniklé čp. 91 ve věku 83 let (* cca 1730) na souchotiny."),
    609: dict(n="Johana Tomíčková", y="před 1741–?", st="doc",
              f=["× Jan Tomíček", "matka Michala Tomíčka (~ 31. 8. 1759)"],
              bydl="Poniklá čp. 91", puvod="Poniklá",
              r=["ponikla_krest_michal_tomicek_1759"],
              note="Přímá předkyně v 9. generaci (č. 609), manželka sedláka Jana Tomíčka v Poniklé a matka Michala Tomíčka (~ 31. 8. 1759)."),
    610: dict(n="František Šír", y="", st="doc",
              f=["z Poniklé čp. 110", "× Marie", "otec Eleonory Tomíčkové roz. Šírové (* cca 1766)"],
              bydl="Poniklá čp. 110", puvod="Poniklá čp. 110",
              r=["ponikla_oddani_michal_tomicek_1786", "ponikla_krest_michal_tomicek_1796"],
              note="Přímý předek v 9. generaci (č. 610) z Poniklé čp. 110 (panství jilemnické). Manžel Marie a otec Eleonory Tomíčkové roz. Šírové (* cca 1766)."),
    611: dict(n="Marie Šírová", y="", st="doc",
              f=["z Poniklé čp. 110", "× František Šír"],
              bydl="Poniklá čp. 110", puvod="Poniklá čp. 110",
              r=["ponikla_oddani_michal_tomicek_1786"],
              note="Přímá předkyně v 9. generaci (č. 611), manželka Františka Šíra z Poniklé čp. 110 a matka Eleonory Tomíčkové roz. Šírové (* cca 1766)."),
    612: dict(n="Jan Skalský", y="cca 1740 – 24. 1. 1820", st="doc",
              f=["sedlák v Poniklé čp. 89", "× Alžběta", "otec Jerolíma Skalského (* 1769)", "† 24. 1. 1820 Poniklá čp. 89 (80 let, souchotiny)"],
              zam="sedlák v Poniklé", bydl="Poniklá čp. 89", puvod="Poniklá čp. 89",
              r=["ponikla_krest_jerolim_skalsky_1769", "ponikla_oddani_jerolim_skalsky_1796", "ponikla_umrti_jan_skalsky_1820"],
              note="Přímý předek v 9. generaci (č. 612), sedlák v Poniklé čp. 89. Manžel Alžběty a otec Jerolíma Skalského (* 1769). Zemřel 24. 1. 1820 v Poniklé čp. 89 ve věku 80 let (* cca 1740) na souchotiny."),
    613: dict(n="Alžběta Skalská", y="před 1751–?", st="doc",
              f=["× Jan Skalský", "matka Jerolíma Skalského (~ 1. 7. 1769)"],
              bydl="Poniklá čp. 89", puvod="Poniklá",
              r=["ponikla_krest_jerolim_skalsky_1769"],
              note="Přímá předkyně v 9. generaci (č. 613), manželka Jana Skalského v Poniklé a matka Jerolíma Skalského (~ 1. 7. 1769)."),
    614: dict(n="Ignác Nosek", y="cca 1748 – 12. 5. 1816", st="doc",
              f=["sedlák v Poniklé čp. 28", "× Marie", "otec Johany Skalské roz. Noskové (* 1777)", "† 12. 5. 1816 Poniklá čp. 28 (68 let)"],
              zam="sedlák v Poniklé", bydl="Poniklá čp. 28", puvod="Poniklá čp. 28",
              r=["ponikla_krest_johana_noskova_1777", "ponikla_oddani_jerolim_skalsky_1796", "ponikla_krest_anna_skalska_1801", "ponikla_oddani_michal_tomicek_1818", "ponikla_krest_josef_tomicek_1824", "ponikla_umrti_ignac_nosek_1816"],
              note="Přímý předek v 9. generaci (č. 614), sedlák v Poniklé čp. 28 (panství harrachovské/jilemnické). Manžel Marie a otec Johany Skalské roz. Noskové (* 1777). Zemřel 12. 5. 1816 v Poniklé čp. 28 ve věku 68 let (* cca 1748)."),
    615: dict(n="Marie Nosková", y="před 1759–?", st="doc",
              f=["× Ignác Nosek", "matka Johany Skalské roz. Noskové (~ 19. 8. 1777)"],
              bydl="Poniklá čp. 28", puvod="Poniklá",
              r=["ponikla_krest_johana_noskova_1777"],
              note="Přímá předkyně v 9. generaci (č. 615), manželka Ignáce Noska v Poniklé čp. 28 a matka Johany Skalské roz. Noskové (~ 19. 8. 1777)."),
    628: dict(n="Václav Záruba", y="* 1. 1. 1758 – ?", st="doc",
              otec=1256, matka=1257,
              f=["* 1. 1. 1758 Dřevčice", "sedlák a rychtář v Dřevčicích čp. 6", "× 23. 2. 1778 Dřevčice čp. 20 (Anna Švančarová)", "otec Jana Záruby (* 17. 5. 1780)"],
              zam="sedlák a rychtář v Dřevčicích", bydl="Dřevčice čp. 6", puvod="Dřevčice",
              r=["drevcice_krest_vaclav_zaruba_1758", "drevcice_oddani_vaclav_zaruba_1778", "drevcice_krest_jan_zaruba_1780", "drevcice_umrti_jan_zaruba_1864"],
              note="Přímý předek v 9. generaci (č. 628), narozen 1. 1. 1758 v Dřevčicích (Dřevčice 01, pag. 20, sn. 12) jako syn domkaře Jana Záruby a Ludmily Novákové. Sedlák a rychtář v Dřevčicích čp. 6. Dne 23. 2. 1778 se v Dřevčicích čp. 20 oženil s Annou Švančarovou; otec Jana Záruby (* 17. 5. 1780)."),
    629: dict(n="Anna Zárubová", y="17. 4. 1760 – 21. 8. 1833", st="doc",
              otec=1258, matka=1259,
              f=["* 17. 4. 1760 Dřevčice (křest 18. 4. 1760 jako Anna Petronilla)", "× 23. 2. 1778 Dřevčice čp. 20 (Václav Záruba)", "matka Jana Záruby (* 17. 5. 1780)", "† 21. 8. 1833 Dřevčice čp. 10 (udáno 72 let, ve skutečnosti 73 let)"],
              roz="Švančarová", bydl="Dřevčice čp. 6 / 10", puvod="Dřevčice čp. 20",
              r=["drevcice_krest_anna_svancarova_1760", "drevcice_oddani_vaclav_zaruba_1778", "drevcice_krest_jan_zaruba_1780", "drevcice_umrti_jan_zaruba_1864", "drevcice_umrti_anna_zarubova_1833"],
              note="Přímá předkyně v 9. generaci (č. 629), narozena 17. 4. 1760 v Dřevčicích (pokřtěna 18. 4. 1760 jako Anna Petronilla, Dřevčice 01, pag. 25, sn. 14) jako dcera ovčáka Matěje Švančara a Anny (roz. Egemové). Dne 23. 2. 1778 se v Dřevčicích čp. 20 provdala za Václava Zárubu; matka Jana Záruby (* 17. 5. 1780). Zemřela jako výměnkářka 21. 8. 1833 v Dřevčicích čp. 10 (udán věk 72 let, ve skutečnosti 73 let, na souchotiny a sešlost věkem)."),
    630: dict(n="Matěj Jindřich (Šindelka)", y="před 1763–?", st="doc",
              f=["sedlák ve Vinoři čp. 3 / čp. 24", "otec Barbory Zárubové (* cca 1781)"],
              zam="sedlák ve Vinoři", bydl="Vinoř", puvod="Vinoř",
              r=["vinor_oddani_jan_zaruba_1798", "drevcice_krest_anna_zarubova_1813", "drevcice_krest_anna_zarubova_1808"],
              note="Přímý předek v 9. generaci (č. 630), sedlák ve Vinoři. Otec Barbory provdané Zárubové (* cca 1781). Při sňatku dcery r. 1798 ve Vinoři zapsán jako Matěj Jindřich, v pozdějších dřevčických zápisech jako Matěj Šindelka / Tšindylka."),
    636: dict(n="Matěj Šára", y="10. 8. 1738 – 10. 4. 1809", st="doc",
              otec=1272, matka=1273,
              f=["* 10. 8. 1738 Holubice", "sedlák a výměnkář v Holubicích čp. 4 / 5", "× 19. 11. 1758 Tursko (Marie Magdalena Jelínková)", "otec Jana Šáry (* 7. 5. 1769)", "† 10. 4. 1809 Holubice čp. 5 (70 let, souchotiny)"],
              zam="sedlák v Holubicích", bydl="Holubice čp. 4 / 5", puvod="Holubice",
              r=["minice_krest_matej_sara_1738", "tursko_oddani_matej_sara_1758", "minice_krest_jan_sara_1769", "minice_umrti_magdalena_sarova_1785", "minice_oddani_jan_sara_1786", "minice_umrti_matej_sara_1809"],
              note="Přímý předek v 9. generaci (č. 636), sedlák v Holubicích čp. 4, na stáří výměnkář v čp. 5. Pokřtěn 10. 8. 1738 v minické farnosti jako syn Jana Šáry a Magdaleny z Holubic (poddaní k Nelahozevsi). Dne 19. 11. 1758 se v Tursku oženil s Marií Magdalenou roz. Jelínkovou z Turska; otec Jana Šáry (* 7. 5. 1769). Zemřel 10. 4. 1809 v Holubicích čp. 5 ve věku 70 let na souchotiny."),
    637: dict(n="Magdalena Šárová", y="4. 4. 1735 – 28. 9. 1785", st="doc",
              otec=1274, matka=1275,
              f=["* 4. 4. 1735 Tursko", "dcera Václava Jelínka a Ludmily z Turska", "× 19. 11. 1758 Tursko (Matěj Šára)", "matka Jana Šáry (* 7. 5. 1769)", "† 28. 9. 1785 Holubice čp. 4 (udáno 49 let)"],
              roz="Jelínková", bydl="Holubice čp. 4", puvod="Tursko",
              r=["tursko_krest_magdalena_jelinkova_1735", "tursko_oddani_matej_sara_1758", "minice_krest_jan_sara_1769", "minice_umrti_magdalena_sarova_1785"],
              note="Přímá předkyně v 9. generaci (č. 637), narozena a pokřtěna 4. 4. 1735 v Tursku (Tursko 01, pag. 112, sn. 59) jako dcera Václava Jelínka a Ludmily. Dne 19. 11. 1758 se v Tursku provdala za sedláka Matěje Šáru z Holubic; matka Jana Šáry (* 7. 5. 1769). Zemřela 28. 9. 1785 v Holubicích čp. 4 (skutečný věk 50 let)."),
    638: dict(n="František Štěpánek (Růžka)", y="cca 1731 – 2. 5. 1795", st="doc",
              f=["šenkýř a řezník v Minicích čp. 14", "× Eleonora", "otec Anny Šárové roz. Růžkové (* 21. 7. 1766)", "† 2. 5. 1795 Minice čp. 14 (64 let, souchotiny)"],
              zam="šenkýř a řezník v Minicích", bydl="Minice čp. 14", puvod="Minice",
              r=["minice_krest_anna_stepankova_1766", "minice_oddani_jan_sara_1786", "minice_umrti_frantisek_stepanek_1795"],
              note="Přímý předek v 9. generaci (č. 638), šenkýř a řezník v Minicích čp. 14 (v matrice oddavků r. 1786 uveden jako František Štěpánek Růžka). Manžel Eleonory a otec Anny Rosalie Šárové (* 21. 7. 1766). Zemřel 2. 5. 1795 v Minicích čp. 14 ve věku 64 let (* cca 1731) na souchotiny."),
    639: dict(n="Eleonora Štěpánková", y="cca 1735 – 15. 1. 1801", st="doc",
              f=["× František Štěpánek (Růžka)", "matka Anny Šárové (* 21. 7. 1766)", "† 15. 1. 1801 Minice čp. 14 (66 let)"],
              bydl="Minice čp. 14", puvod="Minice",
              r=["minice_krest_anna_stepankova_1766", "minice_umrti_eleonora_stepankova_1801"],
              note="Přímá předkyně v 9. generaci (č. 639), manželka minického šenkýře Františka Štěpánka (Růžky) a matka Anny Rosalie Šárové (* 21. 7. 1766). Zemřela jako vdova 15. 1. 1801 v Minicích čp. 14 ve věku 66 let (* cca 1735)."),

    1256: dict(n="Jan Záruba", y="", st="doc",
               f=["domkař v Dřevčicích", "× Ludmila Nováková", "otec Václava Záruby (* 1. 1. 1758)"],
               zam="domkař v Dřevčicích", bydl="Dřevčice", puvod="Dřevčice",
               r=["drevcice_krest_vaclav_zaruba_1758"],
               note="Přímý předek v 10. generaci (č. 1256), domkař v Dřevčicích (císařský poddaný), manžel Ludmily Novákové a otec Václava Záruby (* 1. 1. 1758)."),
    1257: dict(n="Ludmila Zárubová", y="", st="doc",
               f=["× Jan Záruba", "matka Václava Záruby (* 1. 1. 1758)"],
               roz="Nováková", bydl="Dřevčice", puvod="Dřevčice",
               r=["drevcice_krest_vaclav_zaruba_1758"],
               note="Přímá předkyně v 10. generaci (č. 1257), rozená Nováková, manželka Jana Záruby v Dřevčicích a matka Václava Záruby (* 1. 1. 1758)."),
    1258: dict(n="Matěj Švančar", y="", st="doc",
               f=["ovčák v Dřevčicích", "× Anna Egemová", "otec Anny Švančarové (* 17. 4. 1760)"],
               zam="ovčák v Dřevčicích", bydl="Dřevčice", puvod="Dřevčice",
               r=["drevcice_krest_anna_svancarova_1760"],
               note="Přímý předek v 10. generaci (č. 1258), ovčák v Dřevčicích (císařský poddaný), manžel Anny roz. Egemové a otec Anny Petronilly Švančarové (* 17. 4. 1760)."),
    1259: dict(n="Anna Švančarová", y="", st="doc",
               f=["× Matěj Švančar", "matka Anny Švančarové (* 17. 4. 1760)"],
               roz="Egemová", bydl="Dřevčice", puvod="Dřevčice",
               r=["drevcice_krest_anna_svancarova_1760"],
               note="Přímá předkyně v 10. generaci (č. 1259), rozená Egemová, manželka ovčáka Matěje Švančara v Dřevčicích a matka Anny Petronilly Švančarové (* 17. 4. 1760)."),
    1272: dict(n="Jan Šára", y="13. 7. 1689 – ?", st="doc",
               otec=2544, matka=2545,
               f=["* 13. 7. 1689 Holubice (fara Minice)", "podd. k Nelahozevsi v Holubicích", "× Magdalena"],
               bydl="Holubice", puvod="Holubice",
               r=["minice_krest_jan_sara_1689", "minice_krest_matej_sara_1738", "tursko_oddani_matej_sara_1758"],
               note="Přímý předek v 10. generaci (č. 1272), pokřtěn 13. 7. 1689 v Holubicích (Minice 01, pag. 134, sn. 71) jako syn Františka Šáry a Magdaleny (Mandeleny). Obyvatel Holubic poddaný nelahozevskému panství, manžel Magdaleny a otec sedláka Matěje Šáry (* 10. 8. 1738, č. 636)."),
    2544: dict(n="František Šára", y="před 1665–?", st="doc",
               f=["z Holubic (fara Minice)", "× Magdalena (Mandelena)", "otec Jana Šáry (* 13. 7. 1689)"],
               bydl="Holubice", puvod="Holubice",
               r=["minice_krest_jan_sara_1689"],
               note="Přímý předek v 11. generaci (č. 2544), v matrice psán Francz Schara, obyvatel Holubic (fara Minice), manžel Magdaleny (Mandeleny) a otec Jana Šáry (* 13. 7. 1689, Minice 01, pag. 134, sn. 71)."),
    2545: dict(n="Magdalena (Mandelena) Šárová", y="před 1667–?", st="doc",
               f=["× František Šára (Holubice)", "matka Jana Šáry (* 13. 7. 1689)"],
               bydl="Holubice", puvod="Holubice",
               r=["minice_krest_jan_sara_1689"],
               note="Přímá předkyně v 11. generaci (č. 2545), manželka Františka Šáry z Holubic (v matrice 1689 psána Mandelena) a matka Jana Šáry (* 13. 7. 1689, Minice 01, pag. 134, sn. 71)."),
    1273: dict(n="Magdalena Šárová", y="", st="doc",
               f=["× Jan Šára"],
               bydl="Holubice", puvod="Holubice",
               r=["minice_krest_matej_sara_1738"],
               note="Přímá předkyně v 10. generaci (č. 1273), manželka Jana Šáry z Holubic a matka sedláka Matěje Šáry (* 10. 8. 1738, č. 636)."),
    1274: dict(n="Václav Jelínek", y="7. 1. 1703 – před 19. 11. 1758", st="doc",
               otec=2548, matka=2549,
               f=["* 7. 1. 1703 Dobrovíz (fara Hostouň)", "syn dobrovízského souseda Jana Jelínka a Mařeny (Magdaleny)", "× 21. 11. 1732 Tursko (vdova Ludmila Jelínková)", "† před 19. 11. 1758", "otec Marie Magdaleny Šárové roz. Jelínkové (* 4. 4. 1735)"],
               bydl="Tursko", puvod="Dobrovíz",
               r=["dobroviz_krest_vaclav_jelinek_1703", "tursko_oddani_vaclav_jelinek_1732", "tursko_krest_magdalena_jelinkova_1735", "tursko_oddani_matej_sara_1758"],
               note="Přímý předek v 10. generaci (č. 1274), pokřtěn 7. 1. 1703 v Dobrovízi (fara Hostouň, Hostouň 01, fol. 148, sn. 309) jako syn souseda Jana Jelínka a Mařeny (Magdaleny). Dne 21. 11. 1732 se v Tursku (psán z Dobrowicze, se svědkem z Hostouně) oženil s vdovou Ludmilou Jelínkovou z Turska; otec Marie Magdaleny Šárové roz. Jelínkové (* 4. 4. 1735). Při jejím sňatku 19. 11. 1758 již uváděn jako zemřelý."),
    1275: dict(n="Ludmila Jelínková", y="před 1716–?", st="doc",
               f=["vdova z Turska", "× 21. 11. 1732 Tursko (Václav Jelínek)", "matka Marie Magdaleny Šárové roz. Jelínkové (* 4. 4. 1735)"],
               bydl="Tursko", puvod="Tursko",
               r=["tursko_oddani_vaclav_jelinek_1732", "tursko_krest_magdalena_jelinkova_1735"],
               note="Přímá předkyně v 10. generaci (č. 1275), vdova Jelínková z Turska. Dne 21. 11. 1732 se v Tursku provdala za mládence Václava Jelínka z Dobrovíze; matka Marie Magdaleny Šárové roz. Jelínkové (* 4. 4. 1735, Tursko 01, pag. 112, sn. 59)."),
    2548: dict(n="Jan Jelínek", y="před 1680–?", st="doc",
               f=["soused v Dobrovízi (fara Hostouň)", "× Mařena (Magdalena)", "otec Václava Jelínka (* 7. 1. 1703)"],
               zam="soused", bydl="Dobrovíz", puvod="Dobrovíz",
               r=["dobroviz_krest_vaclav_jelinek_1703"],
               note="Přímý předek v 11. generaci (č. 2548), soused v Dobrovízi (fara Hostouň), manžel Mařeny (v rejstříku psána Magdalena) a otec Václava Jelínka (* 7. 1. 1703, Hostouň 01, fol. 148, sn. 309)."),
    2549: dict(n="Mařena (Magdalena) Jelínková", y="před 1682–?", st="doc",
               f=["× Jan Jelínek (Dobrovíz)", "matka Václava Jelínka (* 7. 1. 1703)"],
               bydl="Dobrovíz", puvod="Dobrovíz",
               r=["dobroviz_krest_vaclav_jelinek_1703"],
               note="Přímá předkyně v 11. generaci (č. 2549), manželka dobrovízského souseda Jana Jelínka (v matrice 1703 psána Mařena, v rejstříku Magdalena) a matka Václava Jelínka (* 7. 1. 1703, Hostouň 01, fol. 148, sn. 309)."),

    912: dict(n="Jan Hamřík st.", y="před 1738–?", st="doc",
              f=["svobodník (Libertinus) v Blažkově", "otec Jana Hamříka (#456, × 1778)"],
              zam="svobodník (Libertinus) v Blažkově", bydl="Blažkov", puvod="Blažkov",
              r=["blazkov_oddani_jan_hamrik_1778"],
              note="Svobodník (Libertinus) v Blažkově, otec Jana Hamříka ml. (oddán 1. 9. 1778 s Emerencianou Wenigerovou). Jako jeho manželka je v r. 1780 na sn. 6 uvedena Terezie (k ověření při křtu syna)."),

    914: dict(n="Josef Weniger", y="před 1740–?", st="doc",
              f=["svobodník (Libertinus) v Horní Rožičce", "otec Emerenciany Hamříkové roz. Wenigerové (× 1778)"],
              zam="svobodník (Libertinus) v Horní Rožičce", bydl="Horní Rožička", puvod="Horní Rožička",
              r=["blazkov_oddani_jan_hamrik_1778"],
              note="Svobodník (Libertinus) v Horní Rožičce, otec Emerenciany provdané 1. 9. 1778 za Jana Hamříka z Blažkova."),

    966: dict(n="František Liška", y="† před 1805", st="doc",
              f=["tkadlec v Žiželicích", "† před srpnem 1805"],
              zam="tkadlec v Žiželicích", bydl="Žiželice", puvod="Žiželice",
              r=["zizelice_krest_anna_siskova_1805"],
              note="Přímý předek v 9. generaci (č. 966), tkadlec v Žiželicích. Otec Barbory roz. Liškové provdané Šiškové. Zemřel před srpnem 1805."),
    976: dict(n="Václav Hromada", y="před 1735–?", st="doc",
              otec=1952,
              f=["sedlák ve Vyšehořovicích (podd. ke Kounicům)", "× 28. 2. 1753 Anna Strakovská (Bříství)"],
              zam="sedlák ve Vyšehořovicích", bydl="Vyšehořovice", puvod="Vyšehořovice",
              r=["bristvi_oddani_vaclav_hromada_1753", "vysehorovice_krest_matej_hromada_1763"],
              note="Přímý předek v 9. generaci (č. 976), syn Jana Hromady z Vyšehořovic, sedlák ve Vyšehořovicích na panství Kounice. Dne 28. 2. 1753 se v Bříství oženil s Annou roz. Strakovskou z Vyšehořovic; otec rychtáře Matěje Hromady (* 9. 3. 1763, č. 488)."),
    977: dict(n="Anna Hromadová", y="před 1735–?", st="doc",
              otec=1954,
              roz="Strakovská",
              f=["× 28. 2. 1753 Václav Hromada (Bříství)"],
              bydl="Vyšehořovice", puvod="Vyšehořovice",
              r=["bristvi_oddani_vaclav_hromada_1753", "vysehorovice_krest_matej_hromada_1763"],
              note="Přímá předkyně v 9. generaci (č. 977), dcera † Matěje Strakovského z Vyšehořovic. Dne 28. 2. 1753 se v Bříství provdala za Václava Hromadu; matka rychtáře Matěje Hromady (* 9. 3. 1763, č. 488)."),
    1952: dict(n="Jan Hromada", y="před 1715–?", st="doc",
               f=["podd. ke Kounicům ve Vyšehořovicích", "otec Václava Hromady (× 28. 2. 1753)"],
               bydl="Vyšehořovice", puvod="Vyšehořovice",
               r=["bristvi_oddani_vaclav_hromada_1753"],
               note="Přímý předek v 10. generaci (č. 1952) ve Vyšehořovicích na panství Kounice, otec Václava Hromady (× 28. 2. 1753 v Bříství, Bříství 04, pag. 37, sn. 193)."),
    1954: dict(n="Matěj Strakovský", y="† před 28. 2. 1753", st="doc",
               f=["podd. ke Kounicům ve Vyšehořovicích", "† před 28. 2. 1753", "otec Anny Hromadové roz. Strakovské (× 28. 2. 1753)"],
               bydl="Vyšehořovice", puvod="Vyšehořovice",
               r=["bristvi_oddani_vaclav_hromada_1753"],
               note="Přímý předek v 10. generaci (č. 1954) ve Vyšehořovicích na panství Kounice, otec Anny Hromadové roz. Strakovské. V době dceřina sňatku (28. 2. 1753, Bříství 04, pag. 37, sn. 193) již zesnulý."),

    980: dict(n="Jiřík Jirkovský", y="", st="doc",
              f=["z Vyšehořovic", "× Alžběta"],
              bydl="Vyšehořovice", puvod="Vyšehořovice",
              r=["bristvi_krest_jan_jirkovsky_1750"],
              note="Přímý předek v 9. generaci (č. 980), otec Jana Nepomuckého Jirkovského (~ 16. 5. 1750), manžel Alžběty z Vyšehořovic."),

    981: dict(n="Alžběta Jirkovská", y="", st="doc",
              f=["× Jiřík Jirkovský"],
              bydl="Vyšehořovice", puvod="Vyšehořovice",
              r=["bristvi_krest_jan_jirkovsky_1750"],
              note="Přímá předkyně v 9. generaci (č. 981), manželka Jiříka Jirkovského z Vyšehořovic, matka Jana Nepomuckého Jirkovského (~ 16. 5. 1750)."),

    1022: dict(n="Jan Černý", y="", st="doc",
               f=["baráčník ze Zbraně čp. 10", "otec Magdaleny Daníčkové roz. Černé (* cca 1787)"],
               zam="baráčník ze Zbraně čp. 10", bydl="Zbraň čp. 10", puvod="Zbraň čp. 10",
               r=["zbran_oddani_jiri_danicek_1809"],
               note="Přímý předek v 9. generaci (č. 1022), baráčník ze Zbraně čp. 10. Otec Magdaleny Daníčkové roz. Černé (* cca 1787, č. 511)."),

    484: dict(n="Josef Michl st.", y="† 18. 3. 1828", st="doc",
              f=["baráčník z Lovčic čp. 14, pak vysloužilý kovář a obyvatel ve Vlkově čp. 13", "× Magdalena Ježková", "† 18. 3. 1828 Vlkov čp. 13 (udáno 105 let, pohřben 20. 3. 1828)"],
              zam="baráčník v Lovčicích čp. 14, vysloužilý kovář ve Vlkově", bydl="Lovčice čp. 14 / Vlkov čp. 13", puvod="Lovčice",
              r=["luzec_oddani_josef_michl_1835", "vlkov_umrti_josef_michl_1828"],
              note="Přímý předek v 8. generaci (č. 484), baráčník z Lovčic čp. 14 na chlumeckém panství, později vysloužilý kovář a obyvatel ve Vlkově čp. 13. Zemřel 18. 3. 1828 ve Vlkově čp. 13 (v matrice udán zjevně nadsazený věk 105 let, pohřben 20. 3. 1828; sign. 95-12, sn. 61). Manžel Magdaleny roz. Ježkové a otec kováře Josefa Michla (* cca 1775–1786, č. 242)."),
    485: dict(n="Magdalena Michlová", y="cca 1757 – 25. 9. 1825", st="doc",
              f=["* cca 1757", "× Josef Michl st.", "† 25. 9. 1825 Vlkov čp. 13 (68 let, pohřbena 27. 9. 1825)"],
              roz="Ježková", bydl="Lovčice čp. 14 / Vlkov čp. 13", puvod="Vlkov / Lovčice",
              r=["luzec_oddani_josef_michl_1835", "vlkov_umrti_magdalena_michlova_1825"],
              note="Přímá předkyně v 8. generaci (č. 485), rozená Ježková, manželka Josefa Michla st. a matka kováře Josefa Michla (č. 242). Zemřela 25. 9. 1825 ve Vlkově čp. 13 jako manželka výměnkáře Josefa Michla ve věku 68 let (* cca 1757, pohřbena 27. 9. 1825; sign. 95-12, pag. 61, sn. 60)."),
    486: dict(n="Václav Fiala", y="† před 1835", st="doc",
              f=["sedlák v Lužci nad Cidlinou čp. 12", "† před květnem 1835", "× Magdalena Dušánková"],
              zam="sedlák v Lužci nad Cidlinou čp. 12", bydl="Lužec nad Cidlinou čp. 12", puvod="Lužec nad Cidlinou",
              r=["luzec_oddani_josef_michl_1835"],
              note="Přímý předek v 8. generaci (č. 486), sedlák v Lužci nad Cidlinou čp. 12. Zemřel před 17. 5. 1835. Manžel Magdaleny roz. Dušánkové z Lužce čp. 5 a otec Anny Michlové roz. Fialové (* cca 1813, č. 243)."),
    487: dict(n="Magdalena Fialová", y="", st="doc",
              f=["dcera Jiřího Dušánka, chalupníka v Lužci nad Cidlinou čp. 5", "× Václav Fiala"],
              roz="Dušánková", bydl="Lužec nad Cidlinou čp. 12", puvod="Lužec nad Cidlinou čp. 5",
              r=["luzec_oddani_josef_michl_1835"],
              note="Přímá předkyně v 8. generaci (č. 487), rozená Dušánková, dcera chalupníka Jiřího Dušánka z Lužce nad Cidlinou čp. 5. Manželka sedláka Václava Fialy z Lužce čp. 12 a matka Anny Michlové roz. Fialové (* cca 1813, č. 243)."),

    494: dict(n="Josef Homola", y="", st="doc",
              f=["rychtář v Chrástu (Manderšejdě, farnost Kounice)", "otec Anny Kováříkové roz. Homolové (* cca 1803–1805)"],
              zam="rychtář v Chrástu", bydl="Chrást", puvod="Chrást",
              r=["chrast_oddani_josef_kovarik_1821"],
              note="Přímý předek v 8. generaci (č. 494), rychtář v Chrástu (Manderšejdě, farnost Kounice). Otec Anny Kováříkové roz. Homolové (* cca 1803–1805, č. 247)."),
}



LINES = {
    8: ("Menšíkovi a Jirkovští", "Jihočeská a pražská větev – pradědeček František Xaver Menšík (* 1873 Jistebnice), pekaři v Jistebnici a hrdinové protinacistického odboje Linhartovi."),
    9: ("Pivničkovi a Tomíčkovi", "Pražská a kadaňská větev – babička MUDr. Ludmila Menšíková roz. Pivničková (1909–2007), učitel Jan Emanuel Pivnička a železniční přednosta Antonín Tomíček z Hauenštejnu."),
    10: ("Jarolímovi a Hůlkovi", "Obuvníci ze Žlebů, krejčí z Dolní Krupé a lesníci; dědeček Richard Jarolím (1927–2012)."),
    11: ("Holánkovi a Henzlovi", "Zámečníci a hamerníci ze Starého Ranska a truhláři z Hluboké; babička Zdenka Jarolímová roz. Holánková (* 1928)."),
    12: ("Čákiovi", "Slovenská řeckokatolická větev – pradědeček Juraj (Jiří) Čáki (* 13. 4. 1919 Dúbrava čp. 42), roľník Andrej Čáki (* 1891) a babička Júlia (* 1868) ze Zemplína."),
    13: ("Bubancovi", "Východoslovenská větev – prababička Marie Čákiová roz. Bubancová z podhorské obce Šmigovec pod Vihorlatem (okres Snina)."),
    14: ("Krejzkovi a Sýsovi", "Vysočinská větev – pradědeček MUDr. Miroslav Krejzek (1914–1978, Bystřice nad Pernštejnem / Žamberk), mistr kolářský Otakar Krejzek a hajný Leopold Sýs z Borovníka."),
    15: ("Černí a Měšťánkovi", "Polabská větev – prababička MUDr. Věra Krejzková roz. Černá (1917–2005), mistři kovářští Černí z Poděbrad a mistři tesařští Měšťánkovi z Končic."),
}



# Boční příbuzní: n = „Jméno (roky)“, t = text na stránce předka (plná data sem), vetev = karta ve stromu

# se stejnými poli jako osoba v P (n, y, f, roz, zam, bydl, puvod, pohreb, vztah) + manzel a deti.

SIDE = [

    dict(k=2, n="Jakub Menšík (* 1977)", t="Bratr Jana, * 8. 2. / 10. 2. 1977 Praha, bytem Praha 6 - Dejvice.", r=[],

         vetev=dict(n="Jakub Menšík", y="* 1977", f=["* 8. 2. 1977 Praha (v rodinném stromu též 10. 2. 1977)"], bydl="Praha 6 - Dejvice (Mozambická)", vztah="bratr Jana")),

    dict(k=3, n="Mgr. Lucie Černíková roz. Čákiová", t="Sestra Julie, Mgr., roz. Čákiová (manžel Aleš Černík, CIO v C.S.CARGO; děti David Černík * asi 2004 a Lenka Černíková * asi 2008).", r=[],

         vetev=dict(n="Mgr. Lucie Černíková", y="", roz="Čákiová", bydl="Praha (Stodůlky)", vztah="sestra Julie",

                    manzel=dict(n="Aleš Černík", y="", zam="ředitel IT (CIO)", bydl="Praha"),

                    deti=[dict(n="David Černík", y="* asi 2004", f=["* asi 2004 Praha"], bydl="Praha"),

                          dict(n="Lenka Černíková", y="* asi 2008", f=["* asi 2008 Praha"], bydl="Praha")])),

    dict(k=4, n="Ivan Menšík (asi 1942–2012)", t="Starší bratr Radima Menšíka (strýc Jana), syn Miroslava a Ludmily, * asi 1942 Praha, † 2012 Praha, pohřben v Čtyřkolech; byl ženatý a měl 2 dcery.", r=[],

         vetev=dict(n="Ivan Menšík", y="asi 1942–2012", f=["* asi 1942 Praha", "† 2012 Praha"], bydl="Praha",

                    pohreb="Čtyřkoly", vztah="bratr Radima",

                    manzel=dict(n="manželka Ivana Menšíka", y="", bydl="Praha"),

                    deti=[dict(n="dcera Ivana Menšíka (1. dcera)", y="", bydl="Praha", vztah="sestřenice Jana"),

                          dict(n="dcera Ivana Menšíka (2. dcera)", y="", bydl="Praha", vztah="sestřenice Jana")])),

    dict(k=5, n="Lenka Hájková roz. Jarolímová (* 1962)", t="Mladší sestra Zdeňky (teta Jana), * 21. / 24. 4. 1962 Hradec Králové; manžel Ing. arch. Martin Hájek (* 1960 Smiřice, architekt), syn Ing. arch. Václav Hájek (* 17. 1. / 20. 2. 1983 Hradec Králové, architekt).", r=[],

         vetev=dict(n="Lenka Hájková", y="* 1962", f=["* 24. 4. 1962 Hradec Králové (v rodinném stromu též 21. 4. 1962)"], roz="Jarolímová", bydl="Hradec Králové (Františka Žaloudka 422)", vztah="sestra Zdeňky",

                    manzel=dict(n="Ing. arch. Martin Hájek", y="* 1960", zam="architekt", bydl="Smiřice"),

                    deti=[dict(n="Ing. arch. Václav Hájek", y="* 1983", f=["* 20. 2. 1983 Hradec Králové (v rodinném stromu též 17. 1. 1983)"], zam="architekt", bydl="Hradec Králové (Horova 1184)")])),

    dict(k=7, n="MUDr. Iva Gajdošová († 2013)", t="Lékařka (MUDr.), sestra Evy Čákiové (teta Julie), roz. Krejzková, † 2013 Hradec Králové; dcera Barbora Gajdošová (partner René Štefec, dcera Evelína Štefcová * 2013) a syn Marek Gajdoš.", r=[],

         vetev=dict(n="MUDr. Iva Gajdošová", y="† 2013", f=["† 2013 Hradec Králové"], roz="Krejzková", zam="lékařka", pohreb="Hradec Králové",

                    bydl="Hradec Králové", vztah="sestra Evy",

                    manzel=dict(n="MUDr. Gajdoš", y="", zam="lékař", bydl="Hradec Králové"),

                    deti=[dict(n="Barbora Gajdošová", y="", bydl="Hradec Králové / Praha",

                               manzel=dict(n="René Štefec", y="", zam="kominík", bydl="Praha"),

                               deti=[dict(n="Evelína Štefcová", y="* 2013", bydl="Praha", vztah="dcera")]),

                          dict(n="Marek Gajdoš", y="", bydl="Hradec Králové / Praha", manzel=dict(n="Valadez", y="", puvod="Mexiko", bydl="Praha"))])),

    dict(k=8, n="František Pavel Menšík (* 1901)", t="Starší bratr doc. Miroslava Menšíka (prastrýc Jana), * 1901 Praha, † v dětství Praha. Doložen v policejní konskripci karton 388, obraz 88.", r=[],

         vetev=dict(n="František Pavel Menšík", y="* 1901", f=["* 1901 Praha", "† v dětství Praha"], vztah="bratr Miroslava")),

    dict(k=8, n="Vlastimila Menšíková (* 1902)", t="Sestra doc. Miroslava Menšíka (prateta Jana), * 1902 Praha, dcera Františka a Pavlíny. Doložena v policejní konskripci karton 388, obraz 88.", r=[],

         vetev=dict(n="Vlastimila Menšíková", y="* 1902", f=["* 1902 Praha"], vztah="sestra Miroslava")),

    dict(k=34, n="Pavlína Berta Linhartová roz. Jirkovská (1854–1927)", t="Sestra Aloise Jirkovského, teta Pavlíny Menšíkové roz. Jirkovské a kmotra při jejím křtu. Narozena 24. 8. 1854 v Praze u křižovníků, oddána 20. 5. 1883 u Týna s Janem Linhartem (* 16. 4. 1854 Velké Číčovice, mlynářský chasník a záložník vozatajského pluku). Zemřela 27. 2. 1927 na Král. Vinohradech. Matka slavné odbojové rodiny bratří Linhartových.", r=["tyn_oddani_jan_linhart_1883"],
         vetev=dict(n="Pavlína Berta Linhartová", y="1854–1927", f=["* 24. 8. 1854 Praha (křest u sv. Františka)", "× 20. 5. 1883 Praha (Týnský chrám) Jan Linhart (* 1854 Číčovice)", "† 27. 2. 1927 Praha-Vinohrady"], roz="Jirkovská", vztah="sestra Aloise, teta Pavlíny")),

    dict(k=17, n="Bedřich Linhart (1886–1944)", t="Vlastní bratranec Pavlíny Menšíkové roz. Jirkovské. Narozen 9. 4. 1886 v Michli čp. 14, vrchní kriminální inspektor pražské policie, ruský legionář a klíčový představitel protinacistického odboje (krycí jméno „Polda“; spolupráce s Obranou národa, skupinou Tří králů a sítí ÚVOD). V letech 1939–1941 jako tlumočník v Petschkově paláci varoval ohrožené osoby a vynášel zprávy gestapa; v garáži a autě ukrýval vysílačku Sparta Ic. Zatčen v červenci 1942 a dne 20. 10. 1944 v 16:00 popraven gilotinou v pankrácké sekyrárně.", r=["tyn_oddani_jan_linhart_1883"],
         vetev=dict(n="Bedřich Linhart", y="1886–1944", f=["* 9. 4. 1886 Praha-Michle", "† 20. 10. 1944 Praha-Pankrác (popraven v sekyrárně)"], zam="vrchní kriminální inspektor policie, ruský legionář, protinacistický odbojář (Polda)", vztah="bratranec Pavlíny Menšíkové roz. Jirkovské")),

    dict(k=17, n="Otto Linhart (1895–1980)", t="Vlastní bratranec Pavlíny Menšíkové roz. Jirkovské. Narozen 24. 9. 1895 v Praze u sv. Františka, ruský legionář, poštovní revident na Hlavní poště v Praze a legendární radiotelegrafista ilegální vysílačky Sparta I (ÚVOD). Jako jediný ze čtyř bratří přežil protektorátní pronásledování gestapem v hluboké ilegalitě.", r=[],
         vetev=dict(n="Otto Linhart", y="1895–1980", f=["* 24. 9. 1895 Praha", "† 29. 3. 1980 Praha"], zam="poštovní úředník, ruský legionář, radiotelegrafista vysílačky Sparta I", vztah="bratranec Pavlíny Menšíkové roz. Jirkovské")),

    dict(k=17, n="Václav a Zdeněk Linhartovi", t="Bratři Bedřicha a Otto Linharta, bratranci Pavlíny Menšíkové roz. Jirkovské. Zdeněk Linhart (* 12. 5. 1888 Praha, † 17. 1. 1943 KT Stutthof), řidič tramvaje, poskytoval byt pro vysílání Jindřicha Klečky. Václav Linhart (* 21. 7. 1892 Praha, † 4. 7. 1942 Praha), kamenotiskař a odbojář, při zatýkání gestapem požil cyankáli. Sestry Marie a Ludmila přežily věznění v KT Ravensbrück.", r=[],
         vetev=dict(n="Václav a Zdeněk Linhartovi", y="† 1942, † 1943", f=["Václav: * 21. 7. 1892, † 4. 7. 1942 Praha (cyankáli při zatýkání)", "Zdeněk: * 12. 5. 1888, † 17. 1. 1943 KT Stutthof"], zam="odbojáři (Sparta I)", vztah="bratranci Pavlíny Menšíkové roz. Jirkovské")),

    dict(k=65, n="Václav Horych (* 1795)", t="Bratr Barbory Menšíkové roz. Horychové, měšťan v Jistebnici čp. 86. Narozen 4. 8. 1795 v čp. 136, oddán 18. 2. 1828 v Jistebnici s Marií Šmedlovou (čp. 197). V roce 1865 byl svědkem na svatbě svého synovce Josefa Menšíka ml. a Marie Šmedlové.", r=["jistebnice_oddani_josef_mensik_1828", "jistebnice_oddani_josef_mensik_1865"],

         vetev=dict(n="Václav Horych", y="* 1795", f=["* 4. 8. 1795 Jistebnice čp. 136", "× 18. 2. 1828 Jistebnice Mariana Šmedlová"], zam="měšťan v Jistebnici čp. 86", vztah="bratr Barbory")),

    dict(k=12, n="Michal Čáki (* 1922)", t="Mladší bratr Juraje Čákiho, * 27. 10. 1922 Dúbrava čp. 42 (okres Snina), syn roľníka Andreje Čákiho a Maryi. Doložen ve sčítání lidu 1930 v Dúbravě čp. 42.", r=["dubrava_scitanie_1930_caki_juraj"],
         vetev=dict(n="Michal Čáki", y="* 1922", f=["* 27. 10. 1922 Dúbrava čp. 42"], bydl="Dúbrava čp. 42", vztah="bratr Juraje")),

    dict(k=12, n="Marya Čákiová (* 1925)", t="Sestra Juraje Čákiho, * 28. 5. 1925 Dúbrava čp. 42 (okres Snina), dcera roľníka Andreje Čákiho a Maryi. Doložena ve sčítání lidu 1930 v Dúbravě čp. 42.", r=["dubrava_scitanie_1930_caki_juraj"],
         vetev=dict(n="Marya Čákiová", y="* 1925", f=["* 28. 5. 1925 Dúbrava čp. 42"], bydl="Dúbrava čp. 42", vztah="sestra Juraje")),

    dict(k=12, n="Wasil Čáki (* 1927)", t="Mladší bratr Juraje Čákiho, * 1. 1. 1927 Dúbrava čp. 42 (okres Snina), syn roľníka Andreje Čákiho a Maryi. Doložen ve sčítání lidu 1930 v Dúbravě čp. 42.", r=["dubrava_scitanie_1930_caki_juraj"],
         vetev=dict(n="Wasil Čáki", y="* 1927", f=["* 1. 1. 1927 Dúbrava čp. 42"], bydl="Dúbrava čp. 42", vztah="bratr Juraje")),

    dict(k=12, n="Júlia Čákiová (* 1930)", t="Mladší sestra Juraje Čákiho, * 14. 6. 1930 Dúbrava čp. 42 (okres Snina), dcera roľníka Andreje Čákiho a Maryi (nesla jméno po babičce Júlii Čákiové * 1868). Doložena ve sčítání lidu 1930 v Dúbravě čp. 42.", r=["dubrava_scitanie_1930_caki_juraj"],
         vetev=dict(n="Júlia Čákiová", y="* 1930", f=["* 14. 6. 1930 Dúbrava čp. 42"], bydl="Dúbrava čp. 42", vztah="sestra Juraje")),

    dict(k=12, n="Miroslav Čáky (* po 1930)", t="Nejmladší bratr Juraje Čákiho, narozený po prosinci 1930 v Dúbravě čp. 42 (okres Snina, Zemplín).", r=[],
         vetev=dict(n="Miroslav Čáky", y="* po 1930", f=["* po 1930 Dúbrava čp. 42"], puvod="Dúbrava čp. 42 (Zemplín)", vztah="bratr Juraje (psán Čáky)")),

    dict(k=14, n="Ladislav Krejzek (* 1905)", t="Nejstarší bratr primáře MUDr. Miroslava Krejzka, syn mistra kolářského Otakara Krejzka a Františky roz. Sýsové. Narozen roku 1905, odborný učitel chlapecké měšťanské školy v Bystřici nad Pernštejnem č. p. 451 (učitelské zkoušky v Brně 1925, 1928 a 1931 pro měšťanské školy). Dne 27. 12. 1930 se v Brně u sv. Tomáše oženil s Boženou Cihlářovou (* 30. 7. 1903 Ochoz u Tišnova, † 27. 8. 1949 Bystřice n/P. čp. 451). Dne 12. 6. 1943 byl svědkem na svatbě bratra MUDr. Emila Krejzka v Bystřici nad Pernštejnem.", r=["bystrice_oddani_emil_krejzek_1943", "bystrice_umrti_bozena_krejzkova_1949"],

         vetev=dict(n="Ladislav Krejzek", y="* 1905", f=["* 1905 Bystřice nad Pernštejnem", "× 27. 12. 1930 Brno (u sv. Tomáše) Božena Cihlářová"], zam="odborný učitel měšťanské školy chlapecké v Bystřici nad Pernštejnem č. p. 451", bydl="Bystřice nad Pernštejnem č. p. 451", vztah="nejstarší bratr Miroslava",
                    manzel=dict(n="Božena Krejzková", y="1903–1949", roz="Cihlářová", f=["* 30. 7. 1903 Ochoz u Tišnova", "× 27. 12. 1930 Brno (u sv. Tomáše) Ladislav Krejzek", "† 27. 8. 1949 Bystřice nad Pernštejnem č. p. 451 (pohřbena 30. 8. 1949)"], puvod="Ochoz u Tišnova", bydl="Bystřice nad Pernštejnem č. p. 451"))),

    dict(k=14, n="Otakar Krejzek ml. (* 1907)", t="Starší bratr primáře MUDr. Miroslava Krejzka z Bystřice nad Pernštejnem č. p. 147 / 433, syn mistra kolářského Otakara Krejzka a Františky roz. Sýsové. Narozen roku 1907, v roce 1929 maturoval na c.k. českém ústavu ku vzdělání učitelů v Brně, v roce 1933 složil zkoušku způsobilosti a působil jako učitel na obecné škole ve Velkých Janovicích u Jimramova. Později též záložní důstojník a poručík pěšího pluku 31 v Jihlavě.", r=[],

         vetev=dict(n="Otakar Krejzek ml.", y="* 1907", f=["* 1907 Bystřice nad Pernštejnem", "maturita 1929 na c.k. českém ústavu ku vzdělání učitelů v Brně", "zkouška způsobilosti 1933", "učitel na obecné škole ve Velkých Janovicích u Jimramova"], zam="učitel ve Velkých Janovicích u Jimramova, poručík pěšího pluku 31 v Jihlavě", bydl="Bystřice nad Pernštejnem / Velké Janovice / Jihlava", vztah="bratr Miroslava")),

    dict(k=14, n="Bedřich Krejzek (* 1912)", t="Starší bratr primáře MUDr. Miroslava Krejzka z Bystřice nad Pernštejnem č. p. 147 / 433, syn mistra kolářského Otakara Krejzka a Františky roz. Sýsové. Narozen roku 1912, v roce 1931 maturoval na učitelském ústavu v Brně a působil jako učitel na obecné škole v Cikháji u Žďáru nad Sázavou.", r=[],

         vetev=dict(n="Bedřich Krejzek", y="* 1912", f=["* 1912 Bystřice nad Pernštejnem", "maturita 1931 na učitelském ústavu v Brně", "učitel na obecné škole v Cikháji u Žďáru nad Sázavou"], zam="učitel na obecné škole v Cikháji u Žďáru nad Sázavou", bydl="Bystřice nad Pernštejnem / Cikháj", vztah="bratr Miroslava")),

    dict(k=14, n="MUDr. Emil Krejzek (* 1910)", t="Starší bratr primáře MUDr. Miroslava Krejzka, syn mistra kolářského Otakara Krejzka a Františky roz. Sýsové. Narozen 11. 10. 1910 v Bystřici nad Pernštejnem (křestní matrika tom. XIII, pag. 106), absolvent reálného gymnázia v Tišnově (1925–1929), praktický lékař (MUDr.) v Bystřici nad Pernštejnem č. p. 433 a č. p. 404. Dne 12. 6. 1943 oddán v Bystřici nad Pernštejnem s Miroslavou (Miladou) Šípkovou-Křížovou (* 20. 1. 1914 Olomouc – Nová Ulice). Dne 7. 4. 1949 šel spolu s bratrem MUDr. Miroslavem Krejzkem za svědka na svatbě nejmladšího bratra Václava.", r=["bystrice_oddani_emil_krejzek_1943", "bystrice_oddani_vaclav_krejzek_1949"],

         vetev=dict(n="MUDr. Emil Krejzek", y="* 1910", f=["* 11. 10. 1910 Bystřice nad Pernštejnem č. p. 147", "× 12. 6. 1943 Bystřice nad Pernštejnem Miroslava (Milada) Šípková-Křížová"], zam="praktický lékař (MUDr.) v Bystřici nad Pernštejnem", bydl="Bystřice nad Pernštejnem č. p. 433 a č. p. 404", vztah="bratr Miroslava",
                    manzel=dict(n="Miroslava (Milada) Šípková-Křížová", y="* 1914", f=["* 20. 1. 1914 Olomouc – Nová Ulice"], zam="soukromá úřednice", bydl="Brno / Bystřice nad Pernštejnem"))),

    dict(k=14, n="MUDr. Václav Krejzek (* 1919)", t="Nejmladší bratr primáře MUDr. Miroslava Krejzka, syn mistra kolářského Otakara Krejzka a Františky roz. Sýsové. Narozen 25. 3. 1919 v Bystřici nad Pernštejnem (křestní matrika tom. XII, pag. 224), v letech 1933–1938 student reálného gymnázia v Tišnově, absolvent medicíny a lékař (MUC. / MUDr.) v Bystřici nad Pernštejnem č. p. 433. Dne 7. 4. 1949 oddán na Starém Brně s poštovní úřednicí Naděždou Smetanovou (* 3. 10. 1926 Svitavy) za svědectví bratrů MUDr. Emila Krejzka a MUDr. Miroslava Krejzka.", r=["bystrice_oddani_vaclav_krejzek_1949"],

         vetev=dict(n="MUDr. Václav Krejzek", y="* 1919", f=["* 25. 3. 1919 Bystřice nad Pernštejnem č. p. 147", "× 7. 4. 1949 Staré Brno Naděžda Smetanová"], zam="lékař (MUC. / MUDr.)", bydl="Bystřice nad Pernštejnem č. p. 433", vztah="bratr Miroslava",
                    manzel=dict(n="Naděžda Smetanová", y="* 1926", f=["* 3. 10. 1926 Svitavy"], zam="poštovní úřednice", bydl="Brno"))),

    dict(k=15, n="bratr Věry Černé", t="Bratr Věry Krejzkové roz. Černé, syn Josefa Černého.", r=[],

         vetev=dict(n="bratr Černý", y="", vztah="bratr Věry, syn Josefa")),

    dict(k=21, n="Josefa Haňavcová roz. Jarolímová", t="Sestra Emilie, Žleby čp. 37. Manžel Rudolf Haňavec (* 22. 10. 1896 Žleby čp. 190), dcera Hana Hrachová roz. Haňavcová (Žleby / Rumburk, manžel Jan Hrach, † Rumburk).", r=[],

         vetev=dict(n="Josefa Haňavcová", y="", roz="Jarolímová", bydl="Žleby čp. 37", vztah="sestra Emilie",

                    manzel=dict(n="Rudolf Haňavec", y="* 1896", f=["* 22. 10. 1896 Žleby čp. 190"]),

                    deti=[dict(n="Hana Hrachová", y="", roz="Haňavcová", bydl="Žleby / Rumburk",

                               manzel=dict(n="Jan Hrach", y="", f=["† Rumburk"], bydl="Rumburk"))])),

    dict(k=21, n="Rudolf Jarolím (* 1903)", t="Bratr Emilie, * 1. 10. 1903 Žleby čp. 37. Syn Jaroslav Jarolím (* 10. 6. 1927 Žleby – † 10. 5. 2012 New York).", r=[],

         vetev=dict(n="Rudolf Jarolím", y="* 1903", f=["* 1. 10. 1903 Žleby čp. 37"], vztah="bratr Emilie",

                    deti=[dict(n="Jaroslav Jarolím", y="1927–2012", f=["* 10. 6. 1927 Žleby", "† 10. 5. 2012 New York"],

                               bydl="New York (ze Žlebů)")])),

    dict(k=22, n="Helena Měřínská roz. Holánková (1896–1982)", t="Sestra Julia, * 1896 Staré Ransko čp. 55. Manžel František Měřínský (* 4. 6. 1890 Staré Ransko – † 1951), syn Miloš Měřínský (1924–1998, architekt; manželka Jitka Měřínská * 1942, učitelka), vnučka Jitka Měřínská (* 1979, Brno).", r=[],

         vetev=dict(n="Helena Měřínská", y="1896–1982", f=["* 1896 Staré Ransko čp. 55", "† 1982"], roz="Holánková", vztah="sestra Julia",

                    manzel=dict(n="František Měřínský", y="1890–1951", f=["* 4. 6. 1890 Staré Ransko", "† 1951"]),

                    deti=[dict(n="Miloš Měřínský", y="1924–1998", zam="architekt",

                               manzel=dict(n="Jitka Měřínská", y="* 1942", zam="učitelka"),

                               deti=[dict(n="Jitka Měřínská", y="* 1979", bydl="Brno")])])),

    dict(k=43, n="Ignác Havel (* 1864)", t="Bratr Antonie Havlové, * 9. 7. 1864 Dolní Krupá čp. 42, syn mistra krejčovského Jana Havla a Anny Jeřábkové.", r=[],

         vetev=dict(n="Ignác Havel", y="* 1864", f=["* 9. 7. 1864 Dolní Krupá čp. 42"], vztah="bratr Antonie")),

    dict(k=43, n="Otilie Havlová (* 1876)", t="Sestra Antonie Havlové, * 12. 12. 1876 Slatina nad Úpou, v domácnosti.", r=[],

         vetev=dict(n="Otilie Havlová", y="* 1876", f=["* 12. 12. 1876 Slatina nad Úpou"], zam="v domácnosti", vztah="sestra Antonie")),

]



ISSUES = [

    ("Otcovská větev Menšíků – narození a rodiče doc. RNDr. Miroslava Vladimíra Menšíka (* 3. 8. 1906 Praha, č. 8)", "Vyřešeno z primárních matrik: Miroslav Vladimír Menšík se narodil 3. 8. 1906 v Praze čp. 1717-II a byl pokřtěn 9. 8. 1906 v kostele Nejsv. Trojice v Podskalí (TRP N15, sn. 56). Rodiče František Xaver Menšík (* 8. 7. 1873 Jistebnice) a Pavlína Rosalie roz. Jirkovská (* 2. 11. 1882 Praha) oddáni 8. 5. 1902 u Týna."),

        ("Otcovská větev Menšíků – rodné příjmení a rodiče babičky MUDr. Ludmily Menšíkové (č. 9)", "Vyřešeno z primárních matrik, archiválií a evidence SPH: babička MUDr. Ludmila Menšíková byla rozená Pivničková (1909–2007), dětská lékařka, dcera měšťanského učitele na Hradčanech Jana Emanuela Pivničky (1872–po 1921) a Emmy Marie roz. Tomíčkové (* 1886 Warta). Doloženi i prarodiče Josef Pivnička (* 1844 Čechtice) & Antonie roz. Grubnerová (* 1843 Dobříš) a přednosta stanice Antonín Tomíček & Anna roz. Halíková z Lobče."),

    ("Větev manželky Julie Menšík Čákiové (prarodiče dětí č. 12–15)", "Vyřešeno z rodinných údajů a sčítání lidu 1930: všichni 4 prarodiče Julie jsou identifikováni – Juraj (Jiří) Čáki (* 13. 4. 1919 Dúbrava čp. 42, č. 12, syn roľníka Andreje Čákiho * 1891 a Maryi * 1896, vnuk ... Čákiho † 1926 a Júlie * 1868) & Marie roz. Bubancová ze Šmigovce (č. 13) z otcovy strany, MUDr. Miroslav Krejzek (1914–1978, č. 14) & MUDr. Věra roz. Černá (1917–2005, č. 15) z matčiny strany."),

    ("Původ pradědečka Fridricha Hůlka (č. 20)", "Otevřené: v PDF je uveden jako lesní inženýr s fotografií, ale bez data a místa narození; jeho syn Richard (* 1927 Žleby čp. 17) nesl příjmení matky Jarolím."),

    ("Povolání Matěje Šímy (č. 90) ze Starého Ranska čp. 2", "Vyřešeno z primárních matrik: Matěj Šíma byl havíř a kovolijec ve Starém Ransku čp. 20, 41 a 46 (nikoli 'horolezec' z rodinné tradice); v čp. 2 působil jeho otec, panský dráb Tomáš Šíma (č. 180)."),

    ("Původ a narození pradědečka Otakara Jana Krejzka (* 6. 5. 1877 Blažkov čp. 20, č. 28) a prababičky Františky roz. Sýsové (č. 29)", "Narození a rodokmen Otakara Jana Krejzka plně vyřešeny z evangelických a katolických matrik Novoměstska (sv. 16712, sn. 16): narodil se 6. 5. 1877 v Blažkově čp. 20 v rodině evangelického rolníka a pozdějšího starosty Václava Krejska (* cca 1848) a Marie roz. Hamříkové (* 1849), vnuk sedláka Jana Krejska (* 1796) & Anny Procházkové a svobodníka Františka Hamříka & Anny Falské, pravnuk sedláka Václava Krejska st. († 1832 na choleru). Z oddacích zápisů synů MUDr. Emila (1943) a MUDr. Václava (1949) bylo zjištěno rodné příjmení jeho manželky Františky Sýsové, dcery hajného Leopolda Sýse z Borovníka (č. 58), a doloženi všichni šest synů (Ladislav * 1905, Otakar ml. * 1907, MUDr. Emil * 1910, Bedřich * 1912, MUDr. Miroslav * 1914, MUDr. Václav * 1919). Otevřené zůstává přesné datum a místo narození Františky Sýsové (cca 1880–1885, hajný Leopold Sýs sloužil v Borovníku dočasně) a místo jejich sňatku před r. 1905."),
]



HYPOTEZY = [

]



SAME = {}

