# FIXES.md — Optika Ginter (sajt)

## 2026-12-29 (7) — filteri uz listu, strelica «na vrh» (Ana)
- `lista.js` (katalog i stranice brendova): kad filteri odu sa ekrana, ostaju kao traka u jednom redu ispod zaglavlja; posle izbora lista se vraća na početak. Strelica «na vrh» dole desno. ASSET_V → 54

## 2026-12-29 (6) — okvir se svuda otvara isto (Ana)
- Ranije: sa stranice brenda → stranica modela, iz opšteg kataloga → prozor bez putanje i bez «Još modela». Sada kartica u katalogu vodi na stranicu modela (`CAT_CFG.pages`); «nazad» vraća filtere i mesto (`history.state.cat`)
- Prozor u katalogu ostaje samo za formu rezervacije (`?rez#id`, zatvaranje vraća na stranicu modela) i za nov okvir dok sborka ne napravi stranicu. Stare veze `/okviri/#id` vode na stranicu modela
- Uvećanje fotografije izdvojeno u `zoom.js`, radi i na stranici modela. Sborka kataloga više puta dnevno. ASSET_V → 53

## 2026-12-29 (5) — filter na stranicama brendova (Ana)
- `/okviri/<brend>/`: iznad okvira dugmad Svi / Ženski / Muški / Dečiji sa brojem modela; «Akcija» samo ako je na akciji deo modela. Uniseks se vidi i u ženskim i u muškim, kao u katalogu
- Pravi se sam iz CRM-a (`brand_filter()`, `BF_JS` u build.py); prikazuje se od 6 modela i kad postoje bar dve grupe. Izbor ostaje u adresi (`?pol=`, `?akcija=1`), pri povratku sa modela i pri promeni jezika. ASSET_V → 52

## 2026-12-29 (4) — baner Arnette: tri okvira, crni krug sa popustom (Ana odobrila)
- Tri isečena okvira (0722, 0729, 0727): računar ispod teksta (`.ft-fr3`), telefon levo od lica (`.ft-m3`). Spisak: `frames` u `SALE_BANNERS`, slike `img/baner/<šifra>-ar-480/-880.webp`
- Krug sa procentom: crn sa zlatnim ciframa, bez nagiba, u gornjem levom uglu fotografije (ne uz lice). Isto i krug −10% na baneru Stellest. Koralnu #C9431F na banerima više ne koristiti. ASSET_V → 51

## 2026-12-29 (3) — baner Arnette na akciji −20% (Ana odobrila)
- Početna, drugi slajd: `SALE_BANNERS` u promo_content.py, `_sale_slide()` u build.py, `.ft-sale`/`.ft-pct` u page.html. Procenat i cena «od …» iz CRM-a
- Pojavljuje se sam kad je u katalogu bar 5 Arnette okvira sa akcijskom cenom; nestaje kad se popust skine. Fotografija je kadar iz Arnette videa, dozvola do 31.03.2027 (`until`)

## 2026-12-29 (2) — jedan sistem razmaka, tekst se ne označava na dodir, Stellest na telefonu (Ana)
- Razmaci: promenljive `--sp-sec/--sp-sub/--sp-h/--sp-t/--sp-btn/--sp-row` u `:root` (base.css), telefon i računar. Nove blokove praviti SAMO sa njima, bez brojeva u px. Susedne sekcije iste boje ne udvostručuju razmak. Stranice modela na telefonu ostaju zbijene
- Telefon/tablet: `user-select:none` (dodir više ne označava reč i ne otvara Google traku); polja, telefon i e-mail se kopiraju
- /stellest/: bez pločice «Uvek 10% popusta»; na telefonu bez dugmadi pre informacija (`.only-pc`); «Zakažite termin» → «Pozovite nas», dole «Poručite Stellest naočare»; razmak pre «Garancija»
- `</style>` usred base.css gasio je `.callbar{display:none}`: na računaru se ispod podnožja videla traka «Pozovite». ASSET_V → 50

## 2026-12-28 (2) — utisci niže na početnoj, novi video na strani progresivnih (Ana odobrila)
- Početna: blok sa Google utiscima je posle tima, pre pitanja
- /progresivne-naocare/: novi Varilux video (`varilux-video-2.mp4`, bez zvuka, natpisi na engleskom) umesto starog, premešten iz koraka gore, u blok «kada su potrebne progresivne»; tekst pored: `video_h`/`video_p` u varilux_content.py

## 2026-12-28 — baner Vogue sa fotografijom na modelu (Ana odobrila; dobavljač dozvolio fotografije)
- Početna, slajd Vogue: foto Luxottica VO 5728U + isečen okvir 1171 umesto četiri okvira; naslov sa cenom «od …» (najniža cena novih Vogue okvira, računa se iz CRM-a). Polja `photo`/`photo_frame` u `BRAND_BANNERS`, `_photo_slide()` u build.py, `.hs-s-ft` u page.html
- Dozvola za fotografiju važi do 02.08.2027; slajd nestaje 24.01.2027 (`until`). Fotografije NE stavljati iznad kataloga (Ana)

## 2026-12-26 (6) — ruski font, bez crtica i brojeva, Pol Optic, ime sajta za Google (Ana odobrila)
- Ruska verzija: Cabin nema ćirilicu → Commissioner (`--sans`, učitava se samo na /ru/). ASSET_V → 49
- Uklonjene kratke zlatne crtice ispod H1 (`.sub-rule`), u listama koraka (`.st-list`) i na 404; brojevi 1–4 kod kontaktnih sočiva. Prvi ekran početne NIJE menjan (Ana)
- «POL» → «Pol Optic» (brendovi i FAQ)
- Početna /: schema WebSite sa imenom «Optika Ginter»

## 2026-12-26 (5) — utisci sa Google-a na početnoj (Ana odobrila)
- Blok posle «O nama»: ocena, 3 skraćena citata, link na sve recenzije (`REVIEWS`, `GOOGLE_RATING` u content.py, `reviews_block` u build.py)

## 2026-12-26 (4) — dugme «Pozovite» na telefonu na svim stranicama (Ana)
- `.callbar` prebačen u base.css i sub.html; pojavljuje se posle prvog skrola, sklanja se dok se kuca u formu; na stranicama modela ostaje njihova traka (`.fp-bar`). ASSET_V → 48

## 2026-12-26 (3) — bez ponavljanja: forma recepta, objašnjenje i tabela cena samo na /cena-stakala/ (Ana)
- /decije-naocare/ i /izrada-naocara/: kratke cene (`price_short`) + dugmad na `cena-stakala/?za=dete|odrasli#recept` i `cena-stakala/#cene`; stari linkovi `#recept` na tim stranicama vode na cene sa dugmadima
- FAQ «kako da saznam cenu» vodi na formu

## 2026-12-26 (2) — politika privatnosti i pristanak za recept (Ana odobrila)
- Politika (4 jezika): dodat upit za cenu stakala, podaci o zdravlju i izričit pristanak (ZZPL čl. 17), deca do 15 godina, Telegram bez ličnih podataka, brisanje posle 12 meseci, sva prava i rok 30 dana, Google mapa/fontovi
- Kvačica u formi recepta: izričit pristanak + roditelj/staratelj (`consent` u promo_content.py)
- Edge `lens-inquiry` v5 i `reserve-frame` v4: u Telegram samo obaveštenje i link na CRM. NE vraćati ime, kontakt i recept u poruku. Brisanje: pg_cron «privacy-cleanup»
- Rukovalac u politici: pun naziv radnje (dala Ana)

## 2026-12-26 — provera celog sajta: ispravke (Ana)
- Promena jezika: strana ostaje na elementu koji korisnik gleda (ranije procenat visine; na stranicama brendova i modela skakala je na vrh). Pamti i otvoreno pitanje. `lpEls`/`langScroll` u page.html i sub.html — držati isti kod u oba fajla
- Katalog: cena u zapisu jezika stranice (en 3,900; hu/ru 3 900), ranije svuda 3.900 — `money` u catalog.js. Telefon 360 px: katalog više ne izlazi iz ekrana
- Dugme menija na telefonu: zona dodira 50×45 px (bilo 26×9)
- Rok svuda «od 1 dana / po porudžbini 3–15 radnih dana» (odluka 16.12): FAQ na početnoj, stranice brendova i modela, 4 jezika
- Kontaktna sočiva: uklonjeno «pošaljite porudžbinu na sajtu» dok online porudžbina ne radi
- Varilux: fotografija bez isečenog logotipa Essilor (`p-vx2-*`), ispravljen alt; «kvalitet»; Stellest: oznaka fusnote ²; EN «Eye refraction», decimalna tačka; sitne jezičke ispravke HU/RU
- CRM: ćirilična slova u nazivima/opisima (0011, 0150, 0483, 1159), opis 0963; stare adrese preusmerene (`OLD_URLS`). ASSET_V → 47

## 2026-12-25 (9) — katalog: listanje uvećanih fotografija (Ana)
- Fotografija preko celog ekrana lista se prstom, strelicama i tastaturom; dole broj «2 / 3». Dok je fotografija uvećana, prst je pomera, ne lista. Kartica ispod ostaje na istoj fotografiji (`lbGo` u catalog.js). ASSET_V → 46

## 2026-12-25 (8) — katalog: dugme «Nazad» korak po korak (Ana)
- Uvećana fotografija → kartica okvira → katalog (isto mesto na strani); ranije je «Nazad» odmah izbacivalo iz kartice. `history.pushState` u `openFrame`/`openZoom`, `syncHistory()` u catalog.js. ASSET_V → 45

## 2026-12-25 (7) — katalog: bez skoka i brži filteri (Ana odobrila)
- Skok pri učitavanju (CLS 0,27 → 0): mesto za okvire ostaje rezervisano i dok piše «učitavanje» (`.cat-grid.is-loading`); ranije je `:empty` prestajao da važi čim se pojavi poruka
- Kartice van ekrana se ne crtaju dok se ne dođe do njih (`content-visibility:auto`)
- Iz baze se uzima opis samo na jeziku stranice (+ srpski kao rezerva). ASSET_V → 44

## 2026-12-25 (6) — SEO: cena stakala; Stellest okviri od 3.900 (Ana odobrila)
- `/cena-stakala/`: novi title sa cenom i novi description, 4 jezika (`rx_title`, `rx_desc` u promo_content.py). Pri promeni cena ispraviti ručno
- `/stellest/`: dečiji okviri «od 3.900 RSD» (bilo 4.500), 4 jezika
- Title progresivnih i Stellest NE menjati do 16.01.2027: promenjeni su 16.12, čeka se poređenje u Search Console

## 2026-12-25 (5) — karusel i telefon (Ana)
- Strelice: SVG umesto znakova ← →, uvek crni krug sa zlatnom ivicom (ranije su menjale boju i pomerale se). Slajd traje 4 s (bilo 7), prelaz 0,5 s
- Redosled (`SLIDE_ORDER` u promo_content.py): Ray-Ban, cena stakala, dečiji okviri, Stellest, Vogue, na kraju sunčane na akciji
- Telefon, početna: umesto velikog logotipa uzana traka sa nazivom, sloganom i dva dugmeta; niži slajdovi; usluge kao spisak; tim — slika levo, tekst desno; manji razmaci (ceo sajt)
- Telefon, stranica okvira: fotografija 4:3, manji razmaci, «još modela» u jednom redu koji se lista prstom
- Računar, niski ekrani: dugme na slajdovima više ne ulazi u strelice. ASSET_V → 43

## 2026-12-25 (4) — baner Stellest: logotipi više nisu isečeni (Ana)
- Na širokim niskim ekranima (npr. 1885×903) fotografija je sekla logotipe. Pozadina produžena udesno (`img/baner/stellest-1600.webp`), veličina teksta i pločice zavisi i od visine ekrana. Provera: 20 veličina ekrana × 4 jezika × 3 banera
- Telefoni 320 px: okviri Ray-Ban/Vogue više ne izlaze iz slajda. ASSET_V → 42

## 2026-12-25 (3) — baner Stellest, treći slajd (Ana)
- Fotografija Essilor (dečak), žuta pločica: cena jednog stakla iz `ST_PRICE["clear"]` −10%, precrtana preporučena cena, krug «−10%»; dugme vodi na /stellest/ istog jezika. HTML: `_stellest_slide()`; tekstovi `_STB`; izgled `.hs-s-st`, `.st-*`; fotografije `img/baner/stellest-*.webp`. ASSET_V → 41

## 2026-12-25 (2) — baner Vogue; uklonjen slajd «Novi okviri» sa karticama (Ana)
- Drugi slajd: Vogue, 4 okvira, isti izgled kao Ray-Ban. Baneri brendova su sada spisak `BRAND_BANNERS` u `promo_content.py` (brend, šifre fotografija, opis, rok `until`); novi baner = novi red + fotografije u `img/baner/`
- Stari slajd sa karticama novih okvira uklonjen iz `hero_slides()`. ASSET_V → 40

## 2026-12-25 — baner Ray-Ban, prvi slajd na početnoj (Ana odobrila svetlu varijantu)
- Novi prvi slajd «Novi Ray-Ban okviri su već u salonu!» (4 jezika): isečene fotografije tri okvira na svetloj pozadini, bez kartica i cena; dugme vodi na /okviri/ray-ban/ istog jezika
- Fotografije: `img/baner/<šifra>-480|1180.webp` (providna pozadina); tekstovi i rok: `RB_BANNER` i `_RB` u `promo_content.py`; izgled: `.hs-s-rb` / `.rb-*` u `page.html`; HTML: `_rb_slide()` u `build.py`
- Slajd nestaje sam posle 24.01.2027 (`until`). ASSET_V → 39

## 2026-12-24 — nacrt prenet na glavni sajt (Ana odobrila)
- Pojednostavljen sajt (grana `nacrt`) spojen u main, 4 jezika: početna 6 blokova (uklonjena fotografija sa citatom «Radimo da biste dobro videli»), kartice usluga, brendovi u jednom redu, kraći FAQ, bez natpisa velikim slovima iznad naslova, «Katalog» u meniju, jedinstvena tabela cena stakala (`draft_content.py`), fotografije Essilor i salona na stranicama usluga, Varilux/Stellest kraći
- `/nacrt/` obrisan. Clarity i traka kolačića ostaju. ASSET_V → 38

## 2026-12-18 (10) — pristanak na kolačiće (Ana)
- Clarity se učitava tek posle «Prihvatam» na traci kolačića (4 jezika, crno/zlatno, dugmad iste veličine); izbor u localStorage `ginter_kolacici` (da/ne); `?kolacici` briše izbor i ponovo pokazuje traku. Cloudflare Web Analytics (bez kolačića) radi kao ranije
- Privatnost: Clarity samo uz pristanak + link «podešavanja kolačića» (4 jezika)
- /nacrt/ (generator nije u repou) nema Clarity — ne treba traka

## 2026-12-18 (9) — Microsoft Clarity (Ana)
- Clarity (projekat `zuzodvkke1`): zapisi poseta i toplotne mape; učitava se u `CF_BEACON` uz Cloudflare Web Analytics, isto se isključuje sa `?interno`
- Privatnost: odeljak «Statistika posete sajta» (Cloudflare + Clarity, kolačići Clarity-ja, forme se ne snimaju), 4 jezika, datum 18.12.2026
- Ubačeno direktno u postojeće HTML (Supabase nije bio dostupan za pun build)

## 2026-12-18 (8) — bez kratkih zlatnih crtica; tekst o staklima; Essilor (Ana)
- Kratke zlatne crtice (`.why-mark`) iznad naslova uklonjene na celom sajtu (base.css, na kraju); BRENDBUK ažuriran
- Izrada naočara: «od povoljnih stakala bez slojeva do vrhunskih … za složenu korekciju»; «Stakla Essilor (Francuska) — od 9.200 RSD par, garancija 2 godine» (4 jezika). ASSET_V → 37

## 2026-12-18 (7) — jezik u linkovima, osa neobavezna, greške u formi (Ana)
- Slajder na početnoj (HU/EN/RU) vodio na srpske stranice — linkovi sada relativni prema početnoj tog jezika (`hero_slides(lang, root, lp)`); logo na početnoj HU/EN/RU vodi na istu jezičku početnu. Provera svih 1.252 stranice: 0 linkova na drugi jezik (osim prekidača jezika)
- Forma: AX više nije obavezan uz CYL (sajt + Edge `lens-inquiry` v4); greška — crvena ivica polja, poruka odmah ispod, skrol do polja. ASSET_V → 36

## 2026-12-18 (6) — forma recepta: potvrda i Telegram (Ana)
- Posle slanja: «Hvala, vaš recept je primljen. Javićemo vam se uskoro.» + «U međuvremenu pogledajte okvire…» + dugme «Katalog okvira» (4 jezika). ASSET_V → 35
- Edge `lens-inquiry` v3: «⛔ NE ZVATI» na vrhu poruke; link «Otvori chat» za WhatsApp (wa.me) i Telegram (t.me); broj u obliku +381…; posle poruke bot šalje karticu kontakta (Add to contacts → Viber/WhatsApp)

## 2026-12-18 (5) — slajder v3: marketinški tekstovi i fotografije salona (Ana)
- Redosled: akcija sunčanih (ako postoji) → novi okviri → dečiji okviri od X RSD → «Saznajte cenu naočara od kuće» (kartica sa primerom recepta i cenama, link na /cena-stakala/)
- Kratki naslovi sa cenom/popustom, jedna rečenica ispod; tekstovi u `promo_content.py` (_SL), 4 jezika
- Pozadine: img/hs-new (zid sa okvirima, Ginter), hs-sun (sunčane), hs-wall (zid sa ogledalom, Ginter), hs-salon (deca — čeka fotografiju dečije vitrine). Obrisane hs-guess, hs-frames. ASSET_V → 34

## 2026-12-18 (4) — provera celog sajta
- 52 stranice × telefon/tablet/računar: bez horizontalnog skrola, bez JS grešaka, svih 264 internih linkova rade
- Forma recepta: kvačica «Ne zovite» se sada krije kad je izabran «Poziv» (`[hidden]` vs `.rconsent{display:flex}`)
- HU description za /cena-stakala/ skraćen ispod 160 znakova
- Footer: dodati Izrada naočara, Cena stakala, Dečije naočare. ASSET_V → 33

## 2026-12-18 (3) — tim, kontakt, meni «Usluge», stranica izrade, novi slajder (Ana)
- Tim: Bojana Ginter (bez obuke za kontaktna sočiva; «glava, ruke i srce»), Ervin Ginter (suosnivač · medicinski optičar), Anna Novoselova
- Kontakt: Email i Instagram (sa ikonom) odvojeno; pored «Zakažite termin» dugme «Pišite u Telegram»
- Nova stranica `/izrada-naocara/` (INFO u info_content.py, 4 jezika, u sitemap-u) + forma recepta
- Meni «Usluge»: izrada, cena stakala, Varilux, dečije, Stellest, sunčane, kontaktna sočiva (`SVC_SUB`)
- Slajder: zamućena fotografija u pozadini (img/hs-*.webp: Guess vitrina, okviri, salon), velike kartice, okrugle strelice, široke trake sa napretkom 7 s; telefon — 2 kartice. ASSET_V → 32

## 2026-12-18 (2) — izmene forme recepta i početne (Ana)
- Forma: SPH / CYL / AX (umesto sfera, cilindar, osa); liste se otvaraju na sredini — gore plusevi, «—», 0 (plan), dole minusi; uklonjen PD
- Odgovor: E-mail / Viber / Telegram / WhatsApp / Poziv + kvačica «Ne zovite me — samo poruka»; uklonjeno «ne zovemo» iz tekstova
- «Šta gde upisati»: bez kratkih zlatnih crtica, manji razmaci; Telegram kao link u tekstu; stranica /cena-stakala/ bez dugmadi u zaglavlju, manji razmaci
- Astigmatizam: bez «15.000 i više» — «stakla sa cilindrom koštaju isto kao obična»
- Uklonjen veliki blok «Pitanja na ruskom»; u timu kod Ane: novi tekst + link «Pišite u Telegram»
- Link na /cena-stakala/: hero na početnoj («Saznajte cenu stakala» pored kataloga) + meni «Usluge»
- Baza: `lens_inquiries.reply_via` + telegram/whatsapp/poziv, kolona `no_call`; Edge `lens-inquiry` v2. ASSET_V → 31

## 2026-12-18 — slajder akcija, Telegram, astigmatizam, forma «cena po receptu» (Ana)
- Početna: desna fotografija u hero → slajder iz kataloga (`hero_slides` u build.py, tekstovi `promo_content.py`): «Novo» (oznaka Novo, pa poslednji dodati, 4 okvira), «Akcija sunčanih» (samo dok sunčani imaju akcijsku cenu u CRM-u — skine se popust → slajd nestaje sam pri sledećoj sborci), «Deca» (2 okvira + kako poručiti). Menja se na 7 s, strelice/tačke/swipe
- Katalog razume `?vrsta=suncani`, `?akcija=1`, `?sort=new` (linkovi iz slajdera)
- Blok «Pitanja na ruskom — pišite Ani» (#telegram) sa fotografijom i dugmetom na t.me/AnnaNvslv (4 jezika)
- `/decije-naocare/`: blok «Stakla za astigmatizam» (cilindar do 2,00 D od 2.000/3.200 RSD par, preko 2,00 D od 2.400 po staklu; rok 1 dan / 3–15 r. dana) + forma recepta; FAQ rok 3–14 → 3–15
- Nova stranica `/cena-stakala/` (4 jezika, u sitemap-u): forma recepta OD/OS — sfera, cilindar, osa, adicija, prizma+baza (prikaz po potrebi), PD; odgovor na e-mail ili Viber, bez poziva; objašnjenja «šta gde upisati»
- Forma → Edge funkcija `lens-inquiry` → tabela `lens_inquiries` (RLS staff_only) + Telegram Ani. U CRM-u još nema prikaza — upiti su u bazi i u Telegramu
- `assets/recept.js`; ASSET_V 28 → 30

## 2026-12-16 — SEO: title/description po podacima iz Search Console (Ana)
- Progresivne i Stellest: cena odmah u title (12.500 / 17.640 RSD po staklu), 4 jezika. Pri promeni cena ispraviti i title/desc u `varilux_content.py` i `stellest_content.py` (upisane su ručno)
- Description na glavnim stranicama skraćen na ~150 znakova, da se ne seče u rezultatima
- «provera vida / provera dioptrije» → «određivanje dioptrije» (i HU/EN/RU): progresivne, kontaktna sočiva, početna
- Stranice modela: kraći title (bez «Novi Sad» na kraju); razmak između brenda i modela u H1 i karticama («Pavli 6373», ranije «Pavli6373»)

## 2026-12-16 — prelaz sa starih adresa (404 u Search Console)
- `OLD_URLS` u `build.py`: `/okviri/az/…` → `/okviri/az-kids/…`, stari Ray-Ban RB7199 5204 → nova kartica (4 jezika). Kad se promeni adresa modela ili brenda, dodati ovde

## 2026-12-16 — dečiji okviri «od 3.900», sočiva bez obećanja obuke (Ana)
- Dečiji okviri: «od 3.900 RSD» na početnoj i na `/decije-naocare/` (`KIDS_FROM` u `build.py` + `content.py`)
- Kontaktna sočiva: ponovo uklonjeno obećanje da učimo stavljanje i skidanje sočiva (4 jezika) — ne vraćati

## 2026-12-16 — početna: sunčane naočare «akcija: od 4.800 RSD» (Ana)
- Upisano ručno u `content.py` (4 jezika). Kad se akcija INVU završi ili se modeli prodaju — vratiti redovnu cenu (bilo: od 7.000 RSD)

## 2026-12-16 — stranica modela na telefonu: rezervacija bez traženja forme (Ana)
- Telefon (do 759px): naziv i cena iznad fotografija, fotografije se listaju u stranu, dugmad «Rezervišite» / «Pozovite» uvek na dnu ekrana (`.fp-bar`); prodat okvir — «Poručite». Računar: izgled isti
- Dugme vodi na `/okviri/?rez#<id>`: kartica se otvara odmah na formi, sa malom fotografijom, nazivom i cenom (`.rsum`, `openFrame(id, push, rez)`); `?rez` se odmah briše iz adrese
- ASSET_V 26 → 28 (28: fokus na «×» bez pomeranja kartice)

## 2026-12-04 — oštre sličice u katalogu (Ana: pregledi mutni/zrnasti)
- Uzrok: pregled u listi se smanjivao u pregledaču (canvas) iz originala
- Sada `build.py` (`make_thumbs`) za prvu fotografiju svakog okvira pravi `/img/k/<id>/<ime>-480.webp` i `-960.webp` (Lanczos + blago izoštravanje, WebP 88); postojeće se ne prave ponovo, sličice obrisanih okvira se brišu (samo kad podaci dolaze iz Supabase-a)
- Lista u `/okviri/` (catalog.js `thumbSrc`) i statičke stranice (`thumb_attrs`): `srcset` 480w/960w; ako sličice još nema (nov okvir do noćne sborke u 04:20) — original kao ranije (`softThumb`). Otvorena kartica — originali bez promena
- Workflow: `pip install pillow`; ASSET_V → 25

## 2026-12-04 — plašna «Deca» na dečijim okvirima (Ana)
- Zlatna plašna «Deca / Gyerek / Kids / Дети» za `gender = deciji` — NE na fotografiji (prekrivala je okvir), već desno u tekstu ispod fotografije, pored naziva brenda (katalog `/okviri/`, stranice brendova); ostaje i kod prodatih
- Kartica okvira i stranica modela: plašna desno gore u bloku sa tekstom + kicker «Optički okvir · Deca»
- `kidsTag()` u catalog.js, `l_kids` u catalog_content.py, `.flabel-kids` (float desno) u catalog.css; ASSET_V 22 → 24

## 2026-12-04 — «Dečije naočare»: okviri na stanju, nove cene i tekstovi (Ana)
- Novi blok «Dečiji okviri u salonu»: do 8 dečijih okvira na stanju (brendovi naizmenično) sa linkovima na stranice modela + «Svi dečiji okviri (N)» (`kids_frames_section` u build.py)
- Cene: stakla bez slojeva od 2.000 / sa antirefleksnim slojem od 3.200 RSD par; složena korekcija (cilindar > 2,00 D) od 2.400 RSD po staklu; izrada od 1 dana. Bez naziva brendova stakala (osim Stellest)
- Za decu: naočare po receptu dečijeg oftalmologa (bez «besplatno određivanje dioptrije» na ovoj stranici); stakla po receptu 3–14 radnih dana; popravke besplatne, ako ne može — porudžbina okvira i premeštanje stakala; uklonjena «kompletne naočare od …» i nabrajanje brendova okvira

## 2026-12-03 — prodati okviri: «nema na stanju — moguće poručiti»; lager iz programa
- Prodati, a objavljeni okviri više ne nestaju: u katalogu uvek na kraju (i posle sortiranja po ceni), bleđa fotografija, oznaka «Nema na stanju — moguće poručiti»; u kartici forma «Porudžbina» / dugme «Poručite» (tekstovi `l_sold`, `o_*` u catalog_content.py, 4 jezika)
- Edge funkcija `reserve-frame` (v3): za prodat okvir upisuje `frame_reservations.kind = 'porudzbina'` i šalje u Telegram «PORUDŽBINA PRODATOG OKVIRA»
- RLS `frames.public_read`: anon vidi objavljene (i prodate) okvire
- Statičke stranice: prodati na kraju liste brenda; stranica modela — kicker «Nema na stanju…», dugme «Poručite», schema `BackOrder`; broj modela i cene na stranici brenda — samo okviri na stanju; `products.xml` i `local-inventory.xml` — samo okviri na stanju
- Lager: edge funkcija `lager-sync` + skripta `ginter-lager.ps1` na računaru u salonu (svaki dan 14:00, samo čita `D:\2026\BAZE\roba.dbf`; skripta sadrži tajni token i NIJE u ovom repozitorijumu). Razlike se rešavaju u CRM-u (Katalog → Razlike sa lagerom)

## 2026-12-03 — SEO каталога: страницы брендов и моделей, автосборка, фид, исключение своих устройств
- Проблема: каталог `/okviri/` грузится JavaScript-ом из Supabase, ссылки на модели через `#id` — Google не видел ни одной оправы
- Новые статические страницы на 4 языках: `/okviri/<бренд>/` (H1, текст с числом моделей и диапазоном цен, сетка, ссылки на другие бренды; schema BreadcrumbList + ItemList) и `/okviri/<бренд>/<модель>-<id6>/` (фото, цена, описание, характеристики, «Где примерить», ещё модели бренда; schema Product + Offer + BreadcrumbList). Кнопка «Rezervišite model» → `/okviri/#id` (открывает карточку с формой брони в каталоге)
- `/okviri/`: блок «Brendovi u katalogu» со ссылками; плитки брендов на главной ведут на страницы брендов (если бренд есть в каталоге)
- `sitemap.xml` — все страницы брендов и моделей; `/products.xml` — фид для Google Merchant Center (бесплатные товарные объявления)
- Данные: `build.py` берёт опубликованные оправы из Supabase (REST, публичный ключ) и сохраняет снимок `_izvor/frames.json`; без сети — из снимка; `FRAMES_JSON=путь` — тест. Проданные/снятые модели исчезают при следующей сборке
- GitHub Actions `.github/workflows/katalog.yml`: каждый день в 04:20 (и после изменений в `_izvor/` на main) — сборка → коммит в main → push в gh-pages (без force)
- Cloudflare Web Analytics: свои устройства не считаются — один раз открыть сайт с `?interno` (пишет `ginter_interno` в localStorage), вернуть подсчёт — `?javno`
- Stellest SR title: «Stellest stakla za decu — cena, 10% popusta | Optika Ginter Novi Sad»
- Код: `_izvor/frames_seo_content.py` (тексты 4 языка), раздел «Statičke stranice brendova i modela» в `build.py`, стили `fp-*` в `catalog.css`; ASSET_V 20 → 21

## 2026-12-01 — плашки на фото оправы не закрывают оправу
- Сверху слева только «Новинка»; внизу слева «Антивандальная», внизу справа «Акция −N%» / «Уценка» (`.flabels-b`); в карточке справа отступ под кнопку лупы. ASSET_V 19 → 20

## 2026-12-01 — смена языка без потери места; плашка «Антивандальная» внизу
- Переключатель языка: пользователь остаётся там же — та же позиция прокрутки, фильтры каталога и открытая карточка оправы (через `sessionStorage.langPos` + перенос `?brend=` и `#id`); код в `page.html` / `sub.html`, восстановление фильтров в `catalog.js` (`CAT_STATE`, `LANG_POS`, `langScroll`)
- Плашка «Антивандальная» перенесена в нижний левый угол фото (`.flabel-av`), чтобы не стояла вместе с «Новинкой»

## 2026-12-01 — каталог: «Антивандальная», комплект, прорезиненный пластик
- Фильтр пола уже работал как нужно: Женские/Мужские = + унисекс, Унисекс = только унисекс (проверено, без изменений)
- Плашка «Antivandal» (4 языка) на фото оправы — в общем каталоге и в карточке (`is_antivandal`)
- Карточка: строка «В комплекте: регулируемая резинка, стопперы на заушники» (`has_strap`, `has_stoppers`) и «Антивандальная: да»
- Перевод материала «gumirana plastika» (HU/EN/RU) в `VALUE_DICT`
- ASSET_V 18 → 19

## 2026-11-09 — меню «Услуги»: страницы линз, Varilux, Stellest в шапке
- Десктоп: пункт «Usluge i cene» в шапке стал выпадающим (при наведении): Kontaktna sočiva · Varilux · Stellest, у каждого подпись мелкими заглавными; клик по самому пункту — к блоку услуг на главной; на этих страницах пункт подсвечен золотом
- Телефон: в меню под «Usluge i cene» — три подпункта поменьше, с подписью справа
- Код: `svc_nav()` и `SVC_SUB` в `build.py` (подписи на 4 языках), плейсхолдеры `{{NAV_SVC}}` / `{{NAV_SVC_M}}` в `page.html` и `sub.html`, стили «meni Usluge» в `base.css`

## 2026-11-09 — контактные линзы: «Как это работает» шагами
- Вместо списка условий — 4 шага на золотой линии с ромбами, с цифрами 1–4 (по просьбе Анны — исключение из правила брендбука «без нумерации»): Заказ → Подтверждение → Поставка → Получение; на телефоне и в черновике рядом с формой — вертикально
- Ниже «Оплата»: две плитки — «Стандартные линзы» (при получении) и «Торические и редкие» (предоплата, постоянным — без, золотая рамка) + строка «спасибо за понимание… доставки почтой нет»

## 2026-11-09 — контактные линзы: условия оплаты
- Убраны обещания научить надевать/снимать линзы (страница линз и «Usluge i cene» на главной, 4 языка)
- Условия: заказ подтверждаем звонком, у поставщика заказываем только после подтверждения; стандартные линзы — оплата при получении; торические и редкие — полная предоплата в салоне, кроме клиентов, которые уже заказывали линзы у нас. То же в FAQ «Платить заранее?», в карточке «Торические» и в предупреждении формы
- План для CRM: отметка «не забрал заказ» по номеру телефона → следующий заказ только по предоплате

## 2026-11-09 — контактные линзы: публичная SEO-страница «в разработке», ссылки, 404
- `/kontaktna-sociva/` (4 языка) теперь публичная: SEO-title/description, H1 «Kontaktna sočiva u Novom Sadu», блок «Online porudžbina je u izradi» с телефоном, ассортимент (однодневные, 2-недельные/месячные, торические, первые линзы), условия, FAQ (6 вопросов); schema: Service + FAQPage + BreadcrumbList
- Полный черновик (карточки + форма) переехал на `/kontaktna-sociva-nacrt/` — скрыт (noindex, без ссылок и sitemap)
- Ссылки: в «Usluge i cene» → «Kontaktna sočiva» ссылка «Poručite sočiva →»; плитки Alcon, Bausch + Lomb, Johnson & Johnson, CooperVision в «Brendovi» → страница; пункт в подвале всех страниц; sitemap
- Новая `404.html` в корне: чёрная, золотой логотип, крупное «404», кнопки Главная / Каталог оправ / Позвонить; язык по адресу (/hu/, /en/, /ru/), noindex

## 2026-11-09 — заказ контактных линз: черновик страницы (скрыта)
- Новая страница `/kontaktna-sociva/` (SR/HU/EN/RU): карточки линз, форма предзаказа, условия (предзаказ без предоплаты, проверка у поставщика, самовывоз из салона, оплата наличными/картой)
- Форма: линза; для OD/OS — количество упаковок, SPH и BC обязательны; для торических ещё CYL и AX + предупреждение «срок до 8 недель»; имя и телефон обязательны, e-mail и комментарий — нет
- СКРЫТА: `KS_DRAFT = True` в `_izvor/kontaktna_content.py` → noindex, нет в sitemap, нет ссылок с сайта, чёрная плашка «черновик». Линзы в `KS_LENSES` — примеры, цены пустые («Cena uskoro»)
- Отправка → Edge Function `order-contact-lenses` (ещё НЕ создана; сейчас форма покажет ошибку с телефоном)
- Файлы: `_izvor/kontaktna_content.py`, `_izvor/kontakt.js` (→ `assets/kontakt.js`), функция `ks_page` в `build.py`

## 2026-11-06 — каталог: порядок показа, «Новинка», сортировка
- Порядок «Рекомендуем» (по умолчанию) берётся из `frames.sort_order`, который считает функция `arrange_frames()` в Supabase: избранные (`is_featured`, от дорогой к дешёвой, без повтора бренда подряд) → новинки → основной ассортимент (бренды по очереди, порядок брендов меняется каждый день) → эконом до 5 000 RSD → уценка. Каждую ночь в 03:15 пересчёт (pg_cron), плюс кнопка в CRM
- Плашка «Novo / Új / New / Новинка» (светлая с золотой рамкой) до даты `frames.new_until`; вместе со скидкой — две плашки столбиком
- Сортировка для покупателя: Рекомендуем / Сначала новинки / Цена ↑ / Цена ↓ (на телефоне — отдельная строка)
- Данные: CALVIN CLEIN → CALVIN KLEIN, ARMANI (AX…) → ARMANI EXCHANGE — теперь плитки этих брендов на главной открывают каталог с моделями
- ASSET_V → 17

## 2026-11-06 — бренды: ссылки в каталог, место под логотипы
- Плитки оправ на главной ведут в каталог с фильтром: `okviri/?brend=Ray-Ban` (регистр не важен); выбор бренда в каталоге меняет `?brend=` в адресе
- Если моделей бренда онлайн нет — сообщение «ещё не в онлайн-каталоге, весь ассортимент в салоне» (cat_brand_empty, 4 языка)
- Логотипы: файл `img/brands/<slug>.svg|png|webp` → на плитке логотип (серый, при наведении цветной), иначе название
- Выбранный бренд подсвечен в фильтре (чёрная рамка, как у кнопок)
- ASSET_V → 7

## 2026-11-06 — домен optikaginter.rs
- Добавлен `CNAME` (optikaginter.rs) в main и gh-pages — GitHub Pages обслуживает сайт на новом домене, optometrist.rs/optika-ginter/ перенаправляется
- Ссылки (canonical, hreflang, sitemap, robots, og:image) уже были на optikaginter.rs; CORS `reserve-frame` уже разрешает optikaginter.rs и www
- BRENDBUK: обновлён адрес

## 2026-11-05 — переводы каталога на 4 языка
- Проверены все тексты сайта (content.py, catalog_content.py, privatnost): ключи на HU/EN/RU есть везде, сербских остатков на страницах нет
- Значения из CRM: в `VALUE_DICT` добавлены pudra, tr90, krem, žuta, narandžasta, tirkizna, teget, bakarna, rozegold, kristalna, mat, sjajna, tamno/svetlo и формы на -o (zlatno, crno…); составные цвета переводятся по частям («zlatno-crna» → «золотисто-чёрный», «tamno plava» → «тёмно-синий»)
- Причина уценки берётся из `frames.discount_reason_hu/_en/_ru` (заполняются в Ginter CRM), иначе — перевод через словарь
- ASSET_V → 6

## 2026-11-05 — каталог: ссылки с главной, фильтр по цене, % скидки, оговорки
- Главная: ссылка «Каталог оправ →» под кнопкой записи (hero), кнопка «Посмотрите оправы онлайн» на фото-разделителе, «Весь каталог оправ →» под плитками брендов (ключи home_cat1–3)
- Каталог: фильтр по цене 900–3 900 / 4 000–9 900 / 10 000–15 000 / от 15 000 (по цене со скидкой); заметка «Каталог только формируется…» (cat_note)
- Скидка: процент и на «Уценке», метка −N% рядом с ценой
- Карточка: под кнопкой брони — «свяжется сотрудник… резервируем на 2 дня» (r_hold), внизу — «цвет на фото может отличаться» (r_color); r_ok тоже про 2 дня
- Все тексты на 4 языках; ASSET_V → 5

## 2026-10-28 — Katalog: правки карточек
- Фото оправы в открытой карточке открывается на весь экран с увеличением: тап/клик — ×2.5 в точку, колесо мыши, щипок двумя пальцами, перетаскивание; Esc/× — закрыть
- Модель (номер) — второй строкой под брендом, мелким шрифтом (в списке и в открытой карточке)
- Метка скидки — чёрная плашка со светлым золотом поверх фото, крупнее; цена со скидкой жирнее
- Открытая карточка: шире (1240px), фото занимает 3/5 ширины, на мобильном — от края до края
- Список: фото без полей и боковых полос (object-fit: cover)
- Фото в списке: миниатюра строится в canvas — ступенчатое уменьшение вдвое (усреднение гасит зерно), рендер в ~1.25× размера плитки, мягкое размытие 0.6px; CSS-blur убран. В открытой карточке и при увеличении — оригинал 1600px
- Фильтр «Akcija» учитывает и уценку (любая sale_price < price); ASSET_V → 4 (сброс кэша старого catalog.js)

## 2026-10-28 — Katalog okvira i politika privatnosti
- Новые страницы на 4 языках: `/okviri/` (каталог оправ) и `/privatnost/` (политика конфиденциальности); ссылки в меню и футере, sitemap обновлён
- Каталог читает опубликованные оправы из Ginter CRM (Supabase, таблица `frames`, только публичные поля). Фильтры: optički / sunčani, ženski / muški / dečiji, akcija, brend. Карточка оправы: фото, цена (со скидкой), описание на языке страницы, параметры, форма «Rezervišite» (ime, prezime, telefon, согласие) → Edge Function `reserve-frame` → бронь в CRM + Telegram Анне
- Общие файлы вынесены в `assets/` (site.css, catalog.css, catalog.js, favicon.svg, logos.svg — спрайт логотипов), страницы стали ~28 KB вместо ~350 KB
- Исходники: `_izvor/build.py` (сборка), `_izvor/sub.html`, `_izvor/catalog_content.py` (тексты каталога и политики), `_izvor/catalog.css`, `_izvor/catalog.js`
- Публикация: main → gh-pages (fast-forward)
