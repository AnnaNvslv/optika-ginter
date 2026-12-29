# -*- coding: utf-8 -*-
# Все тексты сайта. Правишь здесь -> python3 build.py

PHONE_DISPLAY = "021 383 2131"
PHONE_TEL = "+381213832131"
EMAIL = "optikaginter@yahoo.com"
INSTAGRAM = "https://www.instagram.com/optika_ginter/"
INSTAGRAM_HANDLE = "@optika_ginter"
ADDRESS = "Trg Republike 25"
CITY = "21000 Novi Sad"
PIB = "111512445"
MB = "65466635"

FRAMES = ["Ray-Ban", "Armani Exchange", "Calvin Klein", "Guess", "Gant", "Timberland", "Vogue", "INVU", "Romeo"]
# pločice okvira na početnoj (3×3); logo: img/brands/<slug>.webp, bez fajla — naziv tekstom
HOME_FRAMES = ["Ray-Ban", "Guess", "Timberland", "Vogue", "Gant", "Ralph Lauren", "Calvin Klein", "Liu Jo", "Armani Exchange"]
LENSES = ["Essilor", "Pol Optic", "Alcon", "Bausch + Lomb", "Johnson & Johnson", "CooperVision"]

C = {}

C["sr"] = dict(
    title="Optika Novi Sad centar — Optika Ginter, Trg Republike 25",
    desc="Optika u centru Novog Sada: besplatno određivanje dioptrije, naočare od 1 dana, progresivna i Stellest stakla, kontaktna sočiva. Trg Republike 25.",
    menu="Meni", nav_about="O nama", nav_services="Usluge i cene", nav_team="Tim", nav_faq="Pitanja", nav_contacts="Kontakt",
    hero_tag="Dobar vid može biti dostupan.",
    btn_book="Zakažite termin", btn_call="Pozovite", scroll="Skrolujte",
    about_kicker="O nama", about_h="Porodična optika u srcu <em>Novog Sada</em>",
    about_p1="Optiku Ginter osnovali su Bojana i Ervin. Posle dugogodišnjeg rada u gradskim optikama odlučili su da otvore svoju — sa jednim ciljem: da Novosađanima ponude kvalitetne naočare po pristupačnoj ceni.",
    about_p2="Radimo od srca i dajemo sve od sebe da naši klijenti budu zadovoljni i da čuvaju vid.",
    stat1_b="2019", stat1="Osnovani", stat2_b="od 1 dana", stat2="Izrada naočara", stat3_b="4", stat3="Jezika: SR · HU · EN · RU",
    quote1="Radimo da biste dobro videli.",
    svc_kicker="Usluge i cene", svc_h="Sve za vaš <em>vid</em>",
    svc_lead="Cene su orijentacione. Tačnu cenu za vaše naočare dobićete u optici, posle određivanja dioptrije.",
    services=[
        ("Određivanje dioptrije", "besplatno", "Određivanje dioptrije je besplatno. Dioptriju određujemo na licu mesta, recept lekara nije potreban. Preporučujemo da zakažete termin, kako bi optometrista bio slobodan i posvetio vam se u potpunosti."),
        ("Izrada naočara sa dioptrijom", "od 1 dana", "Sa staklima sa stanja naočare su gotove od 1 dana. Stakla po porudžbini stižu za 3 do 15 radnih dana. Izrada u našem okviru je besplatna. Ugradnja stakala u vaš okvir: 500 RSD (okvir klijenta preuzimamo bez garancije)."),
        ("Složena korekcija", "", "Astigmatizam, prizmatska korekcija, progresivna stakla — biramo i izrađujemo naočare bilo koje složenosti. Rok isporuke složenih stakala može biti nešto duži."),
        ("Kontaktna sočiva", "od 3.000 RSD", "Air Optix imamo na stanju, a poručujemo sva sočiva dostupna u Srbiji."),
        ("Dečije naočare", "okviri od 3.900 RSD", "Dečije naočare sa dioptrijom i dečije sunčane naočare. Prve dečije naočare izrađujemo po receptu dečijeg oftalmologa. Stakla od 2.000 RSD po paru."),
        ("Sunčane naočare", "akcija: od 4.800 RSD", "INVU, Romeo, a uskoro i Ray-Ban. Izrađujemo i sunčane naočare sa dioptrijom."),
        ("Servis", "besplatno", "Za naše klijente besplatno: zamena silikonskih podmetača i ispravljanje okvira. Garancija na montažu stakala u okvir je 1 mesec."),
    ],
    pay="Plaćanje: gotovina, kartica, čekovi, na rate, uplata na račun firme.",
    why_kicker="Zašto mi", why_h="Zašto <em>Optika Ginter</em>",
    why=[
        ("Kao dragi gost", "Svakog klijenta dočekujemo kao dragog gosta i imamo vremena za vas."),
        ("Bez velikih marži", "Kvalitetne naočare po cenama nižim od optičkih lanaca."),
        ("Izrađujemo sami", "Naočare izrađujemo sami i kontrolišemo kvalitet u svakom koraku."),
        ("Klijent na prvom mestu", "Sporne situacije uvek rešavamo u korist klijenta. Zato nam se vraćaju iz godine u godinu."),
    ],
    team_kicker="Tim", team_h="Ljudi iza <em>Optike Ginter</em>",
    team=[
        ("bojana", "Bojana Ginter", "Suosnivač · medicinski optičar i optometrista", "Idejni inspirator optike i iskusan majstor — glava, ruke i srce Optike Ginter."),
        ("ervin", "Ervin Ginter", "Suosnivač · medicinski optičar i optometrista", "Veliko iskustvo u izboru naočara i složenoj korekciji: astigmatizam, prizmatska korekcija, progresivna stakla. Govori srpski, mađarski i engleski."),
        ("anna", "Anna Novoselova", "Medicinski optičar i optometrista", "Iskustvo u optici više od 18 godina. Govori srpski i ruski. Pitanje možete postaviti u Telegramu."),
    ],
    team_q="„Kvalitetan vid može biti dostupan. Radimo da biste dobro videli.”",
    ph_photo="Fotografija uskoro",
    brands_kicker="Brendovi", brands_h="Originalni <em>brendovi</em>", brands_lead="Okviri i sočiva vodećih svetskih proizvođača. Samo originalni proizvodi.", about_more="Upoznajte naš tim",
    brands_frames="Okviri", brands_lenses="Stakla i sočiva",
    faq_kicker="Česta pitanja", faq_h="Pitajte <em>nas</em>",
    faq=[
        ("Da li možete da mi odredite dioptriju ili mi treba recept lekara?", "Dioptriju uvek možemo da odredimo kod nas, recept lekara nije obavezan. Preporučujemo da zakažete termin, kako bi optometrista bio slobodan i posvetio vam se u potpunosti."),
        ("Šta ako imam složenu dioptriju?", "Nije problem — biramo i izrađujemo naočare bilo koje složenosti."),
        ("Za koliko dana su naočare gotove?", "Sa staklima sa stanja naočare su gotove od 1 dana. Stakla po porudžbini stižu za 3 do 15 radnih dana."),
        ("Koliko košta izrada?", "Izrada u našem okviru je besplatna."),
        ("Možete li ugraditi stakla u moj okvir?", "Da, ugradnja stakala u vaš okvir košta 500 RSD. Okvir klijenta preuzimamo bez garancije."),
        ("Da li proveravate vid deci?", "Prve dečije naočare izrađujemo po receptu dečijeg oftalmologa."),
        ("Da li postoji garancija?", "Garancija na montažu stakala u okvir je 1 mesec. Servis je za naše klijente besplatan: zamena silikonskih podmetača i ispravljanje okvira."),
        ("Sa kojim staklima radite?", "Radimo sa staklima Pol Optic (Nemačka) i Essilor (Francuska)."),
        ("Mogu li da poručim kontaktna sočiva?", "Da, poručujemo sva kontaktna sočiva koja su dostupna u Srbiji."),
    ],
    c_kicker="Kontakt", c_h="Posetite <em>nas</em>",
    c_addr="Adresa", c_entry="Ulaz sa Trga Republike", c_phone="Telefon", c_hours="Radno vreme",
    hours_wd="Pon–Pet 09–20", hours_we="Sub 09–14 · Ned zatvoreno",
    c_book_note="Preporučujemo da zakažete termin telefonom.",
    f_nav="Navigacija", f_company="Podaci o firmi", f_est="Osn. 2019 · Novi Sad",
    map_title="Mapa — Optika Ginter, Trg Republike 25, Novi Sad",
)

C["hu"] = dict(
    title="Optika Ginter — optika Újvidék központjában | Trg Republike 25",
    desc="Családi optika Újvidék központjában: ingyenes dioptria-meghatározás, szemüveg akár 1 nap alatt, kontaktlencse, napszemüveg. Trg Republike 25.",
    menu="Menü", nav_about="Rólunk", nav_services="Szolgáltatások és árak", nav_team="Csapat", nav_faq="Kérdések", nav_contacts="Kapcsolat",
    hero_tag="A jó látás lehet megfizethető.",
    btn_book="Időpontfoglalás", btn_call="Hívás", scroll="Görgessen",
    about_kicker="Rólunk", about_h="Családi optika <em>Újvidék</em> szívében",
    about_p1="Az Optika Gintert Bojana és Ervin alapította. Hosszú évekig dolgoztak városi optikákban, majd saját üzletet nyitottak egy céllal: minőségi szemüveget kínálni az újvidékieknek megfizethető áron.",
    about_p2="Szívből dolgozunk, és mindent megteszünk azért, hogy ügyfeleink elégedettek legyenek és vigyázzanak a látásukra.",
    stat1_b="2019", stat1="Alapítva", stat2_b="1 nap", stat2="Szemüveg akár", stat3_b="4", stat3="Nyelv: SR · HU · EN · RU",
    quote1="Azért dolgozunk, hogy Ön jól lásson.",
    svc_kicker="Szolgáltatások és árak", svc_h="Minden a <em>látásáért</em>",
    svc_lead="Az árak tájékoztató jellegűek. Szemüvege pontos árát a dioptria ellenőrzése után, az üzletben kapja meg.",
    services=[
        ("Dioptria ellenőrzése", "ingyenes", "A dioptriát helyben ellenőrizzük, orvosi recept nem szükséges. Javasoljuk az időpontfoglalást, hogy az optometrista teljes figyelmét Önnek szentelhesse."),
        ("Szemüvegkészítés", "akár 1 nap", "Raktári lencsékkel a szemüveg 1 naptól elkészül. A rendelésre gyártott lencsék 3–15 munkanap alatt érkeznek. A mi keretünkbe ingyen készítjük. Lencsebeillesztés az Ön keretébe: 500 RSD (az ügyfél keretét garancia nélkül vállaljuk)."),
        ("Összetett korrekció", "", "Asztigmia, prizmás korrekció, progresszív lencsék — bármilyen összetettségű szemüveget kiválasztunk és elkészítünk. Az összetett lencsék szállítási ideje kicsit hosszabb lehet."),
        ("Kontaktlencse", "3.000 RSD-tól", "Air Optix raktáron, és minden Szerbiában elérhető lencsét megrendelünk."),
        ("Gyermekszemüveg", "keretek 3.900 RSD-tól", "Az első gyermekszemüveget gyermekszemész receptje alapján készítjük. Lencsék 2.000 RSD-tól páronként."),
        ("Napszemüveg", "akció: 4.800 RSD-tól", "INVU, Romeo, hamarosan Ray-Ban."),
        ("Szerviz", "ingyenes", "Ügyfeleinknek ingyenes: orrpárnacsere és keretigazítás. A lencse keretbe szerelésére 1 hónap garanciát adunk."),
    ],
    pay="Fizetés: készpénz, kártya, csekk, részletfizetés, átutalás cégszámlára.",
    why_kicker="Miért mi", why_h="Miért az <em>Optika Ginter</em>",
    why=[
        ("Kedves vendégként", "Minden ügyfelünket kedves vendégként fogadjuk, és van időnk Önre."),
        ("Nagy árrés nélkül", "Minőségi szemüvegek az optikai láncoknál alacsonyabb áron."),
        ("Magunk készítjük", "A szemüvegeket magunk készítjük, és minden lépésnél ellenőrizzük a minőséget."),
        ("Az ügyfél az első", "A vitás helyzeteket mindig az ügyfél javára oldjuk meg. Ezért térnek vissza hozzánk évről évre."),
    ],
    team_kicker="Csapat", team_h="Az <em>Optika Ginter</em> csapata",
    team=[
        ("bojana", "Bojana Ginter", "Társalapító · látszerész és optometrista", "Az optika ötletgazdája és tapasztalt mester — az Optika Ginter feje, keze és szíve."),
        ("ervin", "Ervin Ginter", "Társalapító · látszerész és optometrista", "Nagy tapasztalat a szemüvegválasztásban és az összetett korrekcióban: asztigmia, prizmás korrekció, progresszív lencsék. Szerbül, magyarul és angolul beszél."),
        ("anna", "Anna Novoselova", "Látszerész és optometrista", "Több mint 18 év tapasztalat az optikában. Szerbül és oroszul beszél. Kérdését Telegramon is felteheti."),
    ],
    team_q="„A minőségi látás lehet megfizethető. Azért dolgozunk, hogy Ön jól lásson.”",
    ph_photo="Fotó hamarosan",
    brands_kicker="Márkák", brands_h="Eredeti <em>márkák</em>", brands_lead="Vezető világmárkák keretei és lencséi. Csak eredeti termékek.", about_more="Ismerje meg csapatunkat",
    brands_frames="Keretek", brands_lenses="Lencsék",
    faq_kicker="Gyakori kérdések", faq_h="Kérdezzen <em>minket</em>",
    faq=[
        ("Ellenőrizhetem Önöknél a dioptriát, vagy orvosi recept kell?", "A dioptriát nálunk bármikor ellenőrizheti, orvosi recept nem kötelező. Javasoljuk az időpontfoglalást, hogy az optometrista teljes figyelmét Önnek szentelhesse."),
        ("Mi van, ha összetett a dioptriám?", "Nem probléma — bármilyen összetettségű szemüveget kiválasztunk és elkészítünk."),
        ("Hány nap alatt készül el a szemüveg?", "Raktári lencsékkel a szemüveg 1 naptól elkészül. A rendelésre gyártott lencsék 3–15 munkanap alatt érkeznek."),
        ("Mennyibe kerül az elkészítés?", "A mi keretünkbe ingyen készítjük el a szemüveget."),
        ("Be tudják tenni a lencsét az én keretembe?", "Igen, a lencsebeillesztés az Ön keretébe 500 RSD. Az ügyfél keretét garancia nélkül vállaljuk."),
        ("Ellenőrzik a gyerekek látását?", "Az első gyermekszemüveget gyermekszemész receptje alapján készítjük."),
        ("Van garancia?", "A lencse keretbe szerelésére 1 hónap garancia jár. Ügyfeleinknek a szerviz ingyenes: orrpárnacsere és keretigazítás."),
        ("Milyen lencsékkel dolgoznak?", "Pol Optic (Németország) és Essilor (Franciaország) lencsékkel dolgozunk."),
        ("Rendelhetek kontaktlencsét?", "Igen, minden Szerbiában elérhető kontaktlencsét megrendelünk."),
    ],
    c_kicker="Kapcsolat", c_h="Látogasson <em>el hozzánk</em>",
    c_addr="Cím", c_entry="Bejárat a Köztársaság tér felől", c_phone="Telefon", c_hours="Nyitvatartás",
    hours_wd="H–P 09–20", hours_we="Szo 09–14 · V zárva",
    c_book_note="Javasoljuk, hogy telefonon foglaljon időpontot.",
    f_nav="Navigáció", f_company="Cégadatok", f_est="Alapítva 2019 · Újvidék",
    map_title="Térkép — Optika Ginter, Trg Republike 25, Újvidék",
)

C["en"] = dict(
    title="Optika Ginter — optician in central Novi Sad | Trg Republike 25",
    desc="Family-run optician in central Novi Sad: free eye refraction, glasses ready from 1 day, contact lenses, sunglasses. Trg Republike 25.",
    menu="Menu", nav_about="About", nav_services="Services & prices", nav_team="Team", nav_faq="FAQ", nav_contacts="Contact",
    hero_tag="Good vision can be affordable.",
    btn_book="Book an appointment", btn_call="Call", scroll="Scroll",
    about_kicker="About", about_h="A family optician in the heart of <em>Novi Sad</em>",
    about_p1="Optika Ginter was founded by Bojana and Ervin. After many years working in the city's optical stores, they opened their own with one goal: to give people in Novi Sad quality glasses at a fair price.",
    about_p2="We put our hearts into our work and do everything we can so our clients leave happy and take good care of their eyes.",
    stat1_b="2019", stat1="Founded", stat2_b="1 day", stat2="Glasses ready in", stat3_b="4", stat3="Languages: SR · HU · EN · RU",
    quote1="We work so that you see well.",
    svc_kicker="Services & prices", svc_h="Everything for your <em>eyes</em>",
    svc_lead="Prices are a guide. You get the exact price for your glasses in store, after your prescription check.",
    services=[
        ("Prescription check", "free", "We check your prescription on the spot — no doctor's prescription needed. We recommend booking ahead so the optometrist can give you their full attention."),
        ("Glasses made to order", "from 1 day", "With stock lenses, glasses are ready from 1 day. Lenses made to order arrive in 3 to 15 working days. Fitting into one of our frames is free. Fitting lenses into your own frame: 500 RSD (client frames are accepted without warranty)."),
        ("Complex prescriptions", "", "Astigmatism, prismatic correction, progressive lenses — we select and make glasses of any complexity. Delivery of complex lenses can take a little longer."),
        ("Contact lenses", "from 3,000 RSD", "Air Optix in stock, and we order any lens available in Serbia."),
        ("Children's glasses", "frames from 3,900 RSD", "We make a child's first glasses from a paediatric ophthalmologist's prescription. Lenses from 2,000 RSD per pair."),
        ("Sunglasses", "sale: from 4,800 RSD", "INVU, Romeo, and Ray-Ban coming soon."),
        ("Service & repairs", "free", "Free for our clients: nose pad replacement and frame adjustment. Lens fitting comes with a 1-month warranty."),
    ],
    pay="Payment: cash, card, cheques, instalments, bank transfer to our company account.",
    why_kicker="Why us", why_h="Why <em>Optika Ginter</em>",
    why=[
        ("Like a welcome guest", "We greet every client like a welcome guest and take our time with you."),
        ("No big mark-ups", "Quality glasses at prices below the optical chains."),
        ("Made by us", "We make the glasses ourselves and check the quality at every step."),
        ("Clients come first", "When there's a problem, we always settle it in the client's favour. That's why people come back year after year."),
    ],
    team_kicker="Team", team_h="The people behind <em>Optika Ginter</em>",
    team=[
        ("bojana", "Bojana Ginter", "Co-founder · dispensing optician & optometrist", "The inspiration behind the store and an experienced master — the head, hands and heart of Optika Ginter."),
        ("ervin", "Ervin Ginter", "Co-founder · dispensing optician & optometrist", "Extensive experience in fitting glasses and complex correction: astigmatism, prismatic correction, progressive lenses. Speaks Serbian, Hungarian and English."),
        ("anna", "Anna Novoselova", "Dispensing optician & optometrist", "More than 18 years of experience in optics. Speaks Serbian and Russian. You can ask her a question on Telegram."),
    ],
    team_q="“Good vision can be affordable. We work so that you see well.”",
    ph_photo="Photo coming soon",
    brands_kicker="Brands", brands_h="Genuine <em>brands</em>", brands_lead="Frames and lenses from the world’s leading makers. Only original products.", about_more="Meet our team",
    brands_frames="Frames", brands_lenses="Lenses",
    faq_kicker="FAQ", faq_h="Ask <em>us</em>",
    faq=[
        ("Can I have my prescription checked with you, or do I need a doctor's prescription?", "You can always have your prescription checked with us — a doctor's prescription isn't required. We recommend booking ahead so the optometrist can give you their full attention."),
        ("What if my prescription is complex?", "No problem — we select and make glasses of any complexity."),
        ("How long does it take to make glasses?", "With stock lenses, glasses are ready from 1 day. Lenses made to order arrive in 3 to 15 working days."),
        ("How much does fitting cost?", "Fitting lenses into one of our frames is free."),
        ("Can you put lenses into my own frame?", "Yes, fitting lenses into your frame costs 500 RSD. Client frames are accepted without warranty."),
        ("Do you check children's eyes?", "We make a child's first glasses from a paediatric ophthalmologist's prescription."),
        ("Is there a warranty?", "Lens fitting comes with a 1-month warranty. Service is free for our clients: nose pad replacement and frame adjustment."),
        ("Which lenses do you work with?", "We work with Pol Optic (Germany) and Essilor (France) lenses."),
        ("Can I order contact lenses?", "Yes, we order any contact lenses available in Serbia."),
    ],
    c_kicker="Contact", c_h="Visit <em>us</em>",
    c_addr="Address", c_entry="Entrance from Trg Republike", c_phone="Phone", c_hours="Opening hours",
    hours_wd="Mon–Fri 9:00–20:00", hours_we="Sat 9:00–14:00 · Sun closed",
    c_book_note="We recommend booking an appointment by phone.",
    f_nav="Navigation", f_company="Company details", f_est="Est. 2019 · Novi Sad",
    map_title="Map — Optika Ginter, Trg Republike 25, Novi Sad",
)

C["ru"] = dict(
    title="Оптика в Нови-Саде, говорим по-русски | Optika Ginter",
    desc="Бесплатно определим диоптрии, сделаем очки от 1 дня, подберём контактные линзы. Оптометрист говорит по-русски. Центр Нови-Сада, Trg Republike 25.",
    menu="Меню", nav_about="О нас", nav_services="Услуги и цены", nav_team="Команда", nav_faq="Вопросы", nav_contacts="Контакты",
    hero_tag="Хорошее зрение может быть доступным.",
    btn_book="Записаться", btn_call="Позвонить", scroll="Листайте",
    about_kicker="О нас", about_h="Семейная оптика в сердце <em>Нови-Сада</em>",
    about_p1="Optika Ginter основали Бояна и Эрвин. После многих лет работы в городских оптиках они открыли свою — с одной целью: дать жителям Нови-Сада качественные очки по доступной цене.",
    about_p2="Мы работаем от души и делаем всё, чтобы клиенты оставались довольны и берегли зрение.",
    stat1_b="2019", stat1="Год основания", stat2_b="от 1 дня", stat2="Изготовление очков", stat3_b="4", stat3="Языка: SR · HU · EN · RU",
    quote1="Мы трудимся, чтобы вы хорошо видели.",
    svc_kicker="Услуги и цены", svc_h="Всё для вашего <em>зрения</em>",
    svc_lead="Цены ориентировочные. Точную стоимость очков назовём в оптике, после уточнения диоптрий.",
    services=[
        ("Уточнение диоптрий", "бесплатно", "Уточняем диоптрии на месте, рецепт врача не нужен. Советуем записаться заранее, чтобы оптометрист был свободен и полностью уделил вам время."),
        ("Изготовление очков", "от 1 дня", "С линзами со склада очки готовы от 1 дня. Линзы под заказ приходят за 3–15 рабочих дней. Изготовление в нашу оправу — бесплатно. Вставка линз в вашу оправу — 500 RSD (оправу клиента берём в работу без гарантии)."),
        ("Сложная коррекция", "", "Астигматизм, призматическая коррекция, прогрессивные линзы — подбираем и изготавливаем очки любой сложности. Сложные линзы могут ехать немного дольше."),
        ("Контактные линзы", "от 3 000 RSD", "Air Optix в наличии, закажем любые линзы, которые есть в Сербии."),
        ("Детские очки", "оправы от 3 900 RSD", "Первые детские очки делаем по рецепту детского офтальмолога. Линзы от 2 000 RSD за пару."),
        ("Солнцезащитные очки", "акция: от 4 800 RSD", "INVU, Romeo, скоро — Ray-Ban."),
        ("Сервис", "бесплатно", "Для наших клиентов бесплатно: замена носоупоров и выправка оправы. Гарантия на крепление линз в оправе — 1 месяц."),
    ],
    pay="Оплата: наличные, карта, чеки, рассрочка, перевод на счёт фирмы.",
    why_kicker="Почему мы", why_h="Почему <em>Optika Ginter</em>",
    why=[
        ("Как дорогого гостя", "Встречаем каждого клиента как дорогого гостя и не торопим."),
        ("Без огромных наценок", "Качественные очки по ценам ниже сетевых оптик."),
        ("Делаем сами", "Изготавливаем очки сами и контролируем качество на каждом шаге."),
        ("Клиент — главное", "Спорные ситуации всегда решаем в пользу клиента. Поэтому к нам возвращаются из года в год."),
    ],
    team_kicker="Команда", team_h="Люди <em>Optika Ginter</em>",
    team=[
        ("bojana", "Бояна Гинтер", "Сооснователь · медицинский оптик и оптометрист", "Идейный вдохновитель оптики, опытный мастер — голова, руки и сердце Optika Ginter."),
        ("ervin", "Эрвин Гинтер", "Сооснователь · медицинский оптик и оптометрист", "Большой опыт в подборе очков и сложной коррекции: астигматизм, призматическая коррекция, прогрессивные линзы. Говорит на сербском, венгерском и английском."),
        ("anna", "Анна Новоселова", "Медицинский оптик и оптометрист", "Опыт работы в оптике более 18 лет. Говорит на сербском и русском. Задать вопрос можно, написав в Telegram."),
    ],
    team_q="«Качественное зрение может быть доступным. Мы трудимся, чтобы вы хорошо видели.»",
    ph_photo="Фото скоро",
    brands_kicker="Бренды", brands_h="Оригинальные <em>бренды</em>", brands_lead="Оправы и линзы ведущих мировых производителей. Только оригинальная продукция.", about_more="Познакомиться с командой",
    brands_frames="Оправы", brands_lenses="Линзы",
    faq_kicker="Частые вопросы", faq_h="Спросите <em>нас</em>",
    faq=[
        ("Можно уточнить диоптрии у вас или нужен рецепт врача?", "Уточнить диоптрии у нас можно всегда, рецепт врача не обязателен. Советуем записаться заранее, чтобы оптометрист был свободен и полностью уделил вам время."),
        ("А если у меня сложное зрение?", "Не проблема — подбираем и изготавливаем очки любой сложности."),
        ("Сколько времени делаются очки?", "С линзами со склада очки готовы от 1 дня. Линзы под заказ приходят за 3–15 рабочих дней."),
        ("Сколько стоит работа?", "Изготовление в нашу оправу — бесплатно."),
        ("Можно вставить линзы в мою оправу?", "Да, вставка линз в вашу оправу — 500 RSD. Оправу клиента берём в работу без гарантии."),
        ("Проверяете зрение детям?", "Первые детские очки делаем по рецепту детского офтальмолога."),
        ("Есть ли гарантия?", "Гарантия на крепление линз в оправе — 1 месяц. Сервис для наших клиентов бесплатный: замена носоупоров, выправка оправы."),
        ("С какими линзами вы работаете?", "Работаем с линзами Pol Optic (Германия) и Essilor (Франция)."),
        ("Можно заказать контактные линзы?", "Да, закажем любые контактные линзы, которые есть в Сербии."),
    ],
    c_kicker="Контакты", c_h="Приходите <em>к нам</em>",
    c_addr="Адрес", c_entry="Вход с площади Республики", c_phone="Телефон", c_hours="Часы работы",
    hours_wd="Пн–Пт 09–20", hours_we="Сб 09–14 · Вс выходной",
    c_book_note="Советуем записаться заранее по телефону.",
    f_nav="Навигация", f_company="Реквизиты", f_est="Осн. 2019 · Нови-Сад",
    map_title="Карта — Optika Ginter, Trg Republike 25, Нови-Сад",
)

# ── Utisci sa Google-a na početnoj (Ana, 26.12.2026) ─────────────────────────────
# Pravi citati iz recenzija, skraćeni, bez imena autora. Ne izmišljati i ne dodavati recenzije o obuci za sočiva.
# Ocenu menjati ručno kada se promeni u profilu. Schema aggregateRating se NE dodaje (Google zabranjuje za sopstvenu ocenu).
GOOGLE_RATING = "4.9"
GOOGLE_REVIEWS_URL = "https://search.google.com/local/reviews?placeid=ChIJpyiiWYcRW0cRrlyoHzgjfsc"
REVIEWS = {
 "sr": dict(h="Šta kažu <em>naši klijenti</em>", g="ocena na Google-u", all="Sve recenzije na Google-u →", o="Recenzija sa Google-a", t="Recenzija sa Google-a, prevod", q=("„", "”"),
   items=[("Ani nije bio cilj da mi uvali nešto skuplje, nego da zaista bolje vidim.", 1), ("Veliko hvala zaposlenima na strpljenju i profesionalnosti.", 1), ("Najbolji u Novom Sadu. Porodični posao broj jedan.", 1)]),
 "hu": dict(h="Mit mondanak <em>ügyfeleink</em>", g="értékelés a Google-on", all="Összes Google-vélemény →", o="Google-vélemény", t="Google-vélemény, fordítás", q=("„", "”"),
   items=[("Annának nem az volt a célja, hogy valami drágábbat sózzon rám, hanem hogy tényleg jobban lássak.", 1), ("Nagyon köszönjük a munkatársaknak a türelmet és a szakértelmet.", 1), ("A legjobb Újvidéken. Az első számú családi vállalkozás.", 1)]),
 "en": dict(h="What <em>our customers</em> say", g="rating on Google", all="All Google reviews →", o="Google review", t="Google review, translated", q=("“", "”"),
   items=[("Anna wasn’t trying to push something more expensive on me, but to genuinely make my vision better.", 1), ("A huge thank you to the staff for their patience and professionalism.", 0), ("Best in Novi Sad. Family business #1", 0)]),
 "ru": dict(h="Что говорят <em>наши клиенты</em>", g="оценка в Google", all="Все отзывы в Google →", o="Отзыв в Google", t="Отзыв в Google, перевод", q=("«", "»"),
   items=[("У Анны не было задачи впарить что-то подороже, а действительно сделать зрение лучше.", 0), ("Спасибо сотрудникам за терпение и профессионализм.", 1), ("Лучшие в Нови-Саде. Семейный бизнес номер один.", 1)]),
}
