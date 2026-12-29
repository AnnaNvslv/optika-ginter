# -*- coding: utf-8 -*-
# Ana, 18.12.2026: slajder akcija na početnoj, blok «Pitanja na ruskom — Telegram»,
# stakla za astigmatizam na /decije-naocare/, forma «Cena stakala po receptu» (/cena-stakala/).
# Pravila: bez naziva brendova stakala; bez italika; ne pominjati konkretne lance optika.

TELEGRAM = "https://t.me/AnnaNvslv"
RX_SLUG = "cena-stakala"

PROMO = {}

PROMO["sr"] = dict(
    # ── slajder ──
    sl_new_k="Novo u salonu", sl_new_h="Novi okviri", sl_new_p="Upravo stigli — pogledajte i isprobajte u salonu.", sl_new_cta="Sve novo u katalogu",
    sl_sale_k="Akcija", sl_sale_h="Sunčane naočare na akciji", sl_sale_p="Do −{pct}% dok traje akcija.", sl_sale_cta="Sunčane na akciji",
    sl_kids_k="Za decu", sl_kids_h="Dečije naočare", sl_kids_steps=["Recept dečijeg oftalmologa", "Okvir od {kids_min} RSD", "Stakla od 2.000 RSD par, izrada od 1 dana"],
    sl_kids_cta="Pošaljite recept — cena porukom", sl_kids_more="Dečiji okviri", sl_prev="Prethodni", sl_next="Sledeći",
    # ── Anna / Telegram ──
    ru_k="Govorimo ruski", ru_h="Pitanja na ruskom — <em>pišite Ani</em>",
    ru_p="Anna je medicinski optičar i optometrista sa više od 18 godina iskustva. Na ruskom i srpskom odgovara na pitanja o naočarima, staklima i kontaktnim sočivima — u Telegramu.",
    ru_ru="Пишите по-русски — Анна ответит в Telegram.",
    ru_btn="Pišite u Telegram", ru_rx="Pošaljite recept — cena porukom →", ru_alt="Anna, medicinski optičar i optometrista",
    # ── astigmatizam (dečije naočare) ──
    ast_k="Astigmatizam", ast_h="Stakla za astigmatizam — <em>bez preplate</em>",
    ast_p="Za recept sa cilindrom često čujete cenu od 15.000 dinara i više. Kod nas su stakla za astigmatizam od 2.000 RSD par bez slojeva i od 3.200 RSD par sa antirefleksnim slojem.",
    ast_rows=[("Cilindar do 2,00 D", "bez slojeva od 2.000 RSD par<br>sa antirefleksnim slojem od 3.200 RSD par"),
              ("Cilindar preko 2,00 D", "od 2.400 RSD po staklu"),
              ("Rok", "stakla sa stanja od 1 dana<br>po porudžbini 3–15 radnih dana")],
    ast_cta="Upišite recept — pošaljemo cenu i rok porukom",
    # ── forma recepta ──
    rx_nav="Cena stakala", rx_title="Cena stakala po receptu — odgovor porukom | Optika Ginter Novi Sad",
    rx_desc="Upišite podatke iz recepta (sfera, cilindar, osa) i pošaljemo vam cene stakala i rok izrade na e-mail ili Viber. Bez poziva. Stakla od 2.000 RSD par.",
    rx_kicker="Cena po receptu", rx_h1="Cena stakala <em>po vašem receptu</em>",
    rx_lead="Upišite podatke iz recepta — pošaljemo vam cene stakala i rok izrade porukom na e-mail ili Viber. Ne zovemo.",
    rx_form_k="Recept", rx_form_h="Podaci <em>iz recepta</em>",
    rx_who="Za koga su naočare", rx_who_o=[("dete", "Za dete"), ("odrasli", "Za odraslu osobu")],
    rx_type="Vrsta naočara", rx_type_o=[("daljina", "Za daljinu"), ("blizina", "Za blizinu / čitanje"), ("progresivne", "Progresivne"), ("ne_znam", "Ne znam")],
    od="Desno oko · OD", os="Levo oko · OS",
    f_sph="Sfera", f_cyl="Cilindar", f_ax="Osa", f_add="Adicija", f_pr="Prizma", f_base="Baza",
    base_o=[("", "—"), ("gore", "gore"), ("dole", "dole"), ("unutra", "unutra"), ("spolja", "spolja")],
    f_pd="Razmak zenica (PD), ako piše", f_prism_show="U receptu piše prizma",
    f_name="Ime", f_reply="Kako da vam odgovorimo", reply_o=[("email", "E-mail"), ("viber", "Viber")],
    f_email="E-mail", f_viber="Broj za Viber", f_phone_ph="06x xxx xxxx",
    f_comment="Napomena (nije obavezno)", f_comment_ph="npr. „imam okvir”, „treba mi i za računar”",
    consent="Izričito pristajem da Optika Ginter obradi podatke iz ovog upita, uključujući podatke iz recepta (podaci o zdravlju), kako bi mi poslala cenu i rok. Ako upit šaljem za dete, potvrđujem da sam roditelj ili staratelj.", privacy="Politika privatnosti",
    btn_send="Pošaljite — cena porukom",
    rx_note="Odgovaramo u radno vreme, obično istog dana. Cena je okvirna; tačnu potvrđujemo kada vidimo recept u salonu.",
    ok_h="Hvala, primili smo recept", ok="Poslaćemo vam cene stakala i rok izrade porukom. Ne zovemo.",
    e_sph="Upišite sferu bar za jedno oko.", e_ax="Uz cilindar upišite i osu (0–180).", e_name="Upišite ime.",
    e_email="Upišite ispravan e-mail.", e_phone="Upišite ispravan broj telefona.", e_consent="Potvrdite saglasnost za obradu podataka.",
    e_rate="Previše upita za kratko vreme. Pokušajte kasnije ili nas pozovite.", e_server="Greška pri slanju. Pozovite nas: ",
    help_k="Kako čitati recept", help_h="Šta <em>gde upisati</em>",
    help=[("OD i OS", "OD (D, R) je desno oko, OS (L) levo oko. Ako u receptu piše OU — isto za oba oka."),
          ("Sfera — SPH, sph", "Glavna dioptrija, uvek sa znakom: minus za miopiju, plus za hipermetropiju. Npr. −1,75."),
          ("Cilindar — CYL, cyl", "Astigmatizam. Ako ga nema u receptu, ostavite prazno. Znak (+ ili −) prepišite kako piše."),
          ("Osa — AX, ax", "Broj od 0 do 180, piše se uz cilindar, ponekad sa znakom °. Bez cilindra osa ne postoji."),
          ("Adicija — ADD", "Dodatak za blizinu kod progresivnih naočara i naočara za čitanje. Kod dece obično nema."),
          ("Prizma — Δ, pr", "Retko. Upisuje se samo ako ju je lekar propisao, zajedno sa bazom: gore, dole, unutra ili spolja."),
          ("Nešto nije jasno?", "Upišite šta umete i u napomenu dopišite ostalo — ili pošaljite fotografiju recepta Ani u Telegram.")],
    help_tg="Fotografija recepta u Telegram →",
)

PROMO["hu"] = dict(
    sl_new_k="Újdonság", sl_new_h="Új keretek", sl_new_p="Most érkeztek — nézze meg és próbálja fel az üzletben.", sl_new_cta="Minden újdonság",
    sl_sale_k="Akció", sl_sale_h="Napszemüvegek akcióban", sl_sale_p="Akár −{pct}% az akció idején.", sl_sale_cta="Akciós napszemüvegek",
    sl_kids_k="Gyerekeknek", sl_kids_h="Gyerekszemüveg", sl_kids_steps=["Gyermekszemész receptje", "Keret {kids_min} RSD-től", "Lencsék 2000 RSD/pártól, elkészítés 1 naptól"],
    sl_kids_cta="Küldje el a receptet — árat üzenetben", sl_kids_more="Gyerekkeretek", sl_prev="Előző", sl_next="Következő",
    ru_k="Beszélünk oroszul", ru_h="Kérdések oroszul — <em>írjon Annának</em>",
    ru_p="Anna látszerész és optometrista, több mint 18 év tapasztalattal. Oroszul és szerbül válaszol a szemüveggel, lencsékkel és kontaktlencsékkel kapcsolatos kérdésekre — Telegramon.",
    ru_ru="Пишите по-русски — Анна ответит в Telegram.",
    ru_btn="Írjon Telegramon", ru_rx="Küldje el a receptet — árat üzenetben →", ru_alt="Anna, látszerész és optometrista",
    ast_k="Asztigmia", ast_h="Lencsék asztigmiára — <em>túlfizetés nélkül</em>",
    ast_p="Cilinderes receptre gyakran 15 000 dináros vagy magasabb árat hallani. Nálunk az asztigmiás lencsék bevonat nélkül 2000 RSD/pártól, tükröződésmentes bevonattal 3200 RSD/pártól kaphatók.",
    ast_rows=[("Cilinder 2,00 D-ig", "bevonat nélkül 2000 RSD/pártól<br>tükröződésmentes bevonattal 3200 RSD/pártól"),
              ("Cilinder 2,00 D felett", "2400 RSD/lencsétől"),
              ("Határidő", "raktári lencsék 1 naptól<br>rendelésre 3–15 munkanap")],
    ast_cta="Írja be a receptet — árat és határidőt üzenetben küldünk",
    rx_nav="Lencseár", rx_title="Lencseár recept alapján — válasz üzenetben | Optika Ginter Újvidék",
    rx_desc="Írja be a recept adatait (szféra, cilinder, tengely), és e-mailben vagy Viberen elküldjük a lencsék árát és az elkészítés idejét. Hívás nélkül.",
    rx_kicker="Ár recept alapján", rx_h1="Lencseár <em>az Ön receptje alapján</em>",
    rx_lead="Írja be a recept adatait — a lencsék árát és az elkészítés idejét üzenetben küldjük e-mailre vagy Viberre. Nem telefonálunk.",
    rx_form_k="Recept", rx_form_h="Adatok <em>a receptből</em>",
    rx_who="Kinek készül a szemüveg", rx_who_o=[("dete", "Gyereknek"), ("odrasli", "Felnőttnek")],
    rx_type="Szemüveg típusa", rx_type_o=[("daljina", "Távolra"), ("blizina", "Közelre / olvasáshoz"), ("progresivne", "Progresszív"), ("ne_znam", "Nem tudom")],
    od="Jobb szem · OD", os="Bal szem · OS",
    f_sph="Szféra", f_cyl="Cilinder", f_ax="Tengely", f_add="Addíció", f_pr="Prizma", f_base="Bázis",
    base_o=[("", "—"), ("gore", "fel"), ("dole", "le"), ("unutra", "be"), ("spolja", "ki")],
    f_pd="Pupillatávolság (PD), ha szerepel", f_prism_show="A receptben prizma is szerepel",
    f_name="Név", f_reply="Hogyan válaszoljunk", reply_o=[("email", "E-mail"), ("viber", "Viber")],
    f_email="E-mail", f_viber="Viber-szám", f_phone_ph="06x xxx xxxx",
    f_comment="Megjegyzés (nem kötelező)", f_comment_ph="pl. «van keretem», «számítógéphez is kell»",
    consent="Kifejezetten hozzájárulok, hogy az Optika Ginter kezelje a kérésben megadott adataimat, beleértve a recept adatait (egészségügyi adatok), hogy elküldje az árat és a határidőt. Ha gyermek részére küldöm, megerősítem, hogy a szülője vagy gyámja vagyok.", privacy="Adatvédelmi szabályzat",
    btn_send="Küldés — árat üzenetben",
    rx_note="Munkaidőben válaszolunk, általában még aznap. Az ár tájékoztató jellegű; a pontosat a recept megtekintése után az üzletben erősítjük meg.",
    ok_h="Köszönjük, megkaptuk a receptet", ok="A lencsék árát és az elkészítés idejét üzenetben küldjük. Nem telefonálunk.",
    e_sph="Legalább egy szemhez adja meg a szférát.", e_ax="A cilinder mellé a tengelyt is adja meg (0–180).", e_name="Adja meg a nevét.",
    e_email="Adjon meg érvényes e-mail-címet.", e_phone="Adjon meg érvényes telefonszámot.", e_consent="Erősítse meg a hozzájárulást az adatkezeléshez.",
    e_rate="Túl sok kérés rövid idő alatt. Próbálja később, vagy hívjon minket.", e_server="Hiba a küldéskor. Hívjon minket: ",
    help_k="A recept olvasása", help_h="Mit <em>hova írjon</em>",
    help=[("OD és OS", "Az OD (D, R) a jobb szem, az OS (L) a bal szem. Ha OU szerepel — mindkét szemre ugyanaz."),
          ("Szféra — SPH, sph", "A fő dioptria, mindig előjellel: mínusz myopiánál, plusz hypermetropiánál. Pl. −1,75."),
          ("Cilinder — CYL, cyl", "Asztigmia. Ha nincs a receptben, hagyja üresen. Az előjelet (+ vagy −) úgy írja, ahogy szerepel."),
          ("Tengely — AX, ax", "0 és 180 közötti szám a cilinder mellett, néha ° jellel. Cilinder nélkül nincs tengely."),
          ("Addíció — ADD", "Közeli többlet progresszív és olvasószemüveghez. Gyerekeknél általában nincs."),
          ("Prizma — Δ, pr", "Ritka. Csak akkor írja be, ha az orvos előírta, a bázissal együtt: fel, le, be vagy ki."),
          ("Valami nem világos?", "Írja be, amit tud, a többit a megjegyzésbe — vagy küldje el a recept fotóját Annának Telegramon.")],
    help_tg="Recept fotója Telegramon →",
)

PROMO["en"] = dict(
    sl_new_k="New in store", sl_new_h="New frames", sl_new_p="Just arrived — take a look and try them on in our shop.", sl_new_cta="All new frames",
    sl_sale_k="Sale", sl_sale_h="Sunglasses on sale", sl_sale_p="Up to −{pct}% while the sale lasts.", sl_sale_cta="Sunglasses on sale",
    sl_kids_k="For children", sl_kids_h="Children's glasses", sl_kids_steps=["A paediatric ophthalmologist's prescription", "Frames from {kids_min} RSD", "Lenses from 2,000 RSD a pair, ready from 1 day"],
    sl_kids_cta="Send your prescription — price by message", sl_kids_more="Children's frames", sl_prev="Previous", sl_next="Next",
    ru_k="We speak Russian", ru_h="Questions in Russian — <em>message Anna</em>",
    ru_p="Anna is a dispensing optician and optometrist with more than 18 years of experience. She answers questions about glasses, lenses and contact lenses in Russian and Serbian — on Telegram.",
    ru_ru="Пишите по-русски — Анна ответит в Telegram.",
    ru_btn="Message on Telegram", ru_rx="Send your prescription — price by message →", ru_alt="Anna, dispensing optician and optometrist",
    ast_k="Astigmatism", ast_h="Lenses for astigmatism — <em>without overpaying</em>",
    ast_p="For a prescription with a cylinder you will often hear 15,000 dinars or more. With us, lenses for astigmatism start at 2,000 RSD a pair uncoated and 3,200 RSD a pair with an anti-reflective coating.",
    ast_rows=[("Cylinder up to 2.00 D", "uncoated from 2,000 RSD a pair<br>anti-reflective from 3,200 RSD a pair"),
              ("Cylinder over 2.00 D", "from 2,400 RSD per lens"),
              ("Lead time", "stock lenses from 1 day<br>made to order 3–15 working days")],
    ast_cta="Enter your prescription — we'll send the price and lead time by message",
    rx_nav="Lens prices", rx_title="Lens price for your prescription — reply by message | Optika Ginter Novi Sad",
    rx_desc="Enter your prescription (sphere, cylinder, axis) and we'll send lens prices and lead time by e-mail or Viber. No phone calls. Lenses from 2,000 RSD a pair.",
    rx_kicker="Price by prescription", rx_h1="Lens price <em>for your prescription</em>",
    rx_lead="Enter the details from your prescription — we'll send lens prices and the lead time by e-mail or Viber. We won't call.",
    rx_form_k="Prescription", rx_form_h="Details <em>from your prescription</em>",
    rx_who="Who the glasses are for", rx_who_o=[("dete", "A child"), ("odrasli", "An adult")],
    rx_type="Type of glasses", rx_type_o=[("daljina", "Distance"), ("blizina", "Near / reading"), ("progresivne", "Progressive"), ("ne_znam", "Not sure")],
    od="Right eye · OD", os="Left eye · OS",
    f_sph="Sphere", f_cyl="Cylinder", f_ax="Axis", f_add="Addition", f_pr="Prism", f_base="Base",
    base_o=[("", "—"), ("gore", "up"), ("dole", "down"), ("unutra", "in"), ("spolja", "out")],
    f_pd="Pupillary distance (PD), if given", f_prism_show="My prescription includes a prism",
    f_name="Name", f_reply="How should we reply", reply_o=[("email", "E-mail"), ("viber", "Viber")],
    f_email="E-mail", f_viber="Viber number", f_phone_ph="+381 6x xxx xxxx",
    f_comment="Note (optional)", f_comment_ph="e.g. “I have a frame”, “I also need them for the computer”",
    consent="I explicitly consent to Optika Ginter processing the data in this request, including my prescription details (health data), to send me the price and lead time. If the request is for a child, I confirm that I am the parent or guardian.", privacy="Privacy policy",
    btn_send="Send — price by message",
    rx_note="We reply during opening hours, usually the same day. The price is indicative; we confirm the exact one once we see the prescription in the shop.",
    ok_h="Thank you, we've received your prescription", ok="We'll send lens prices and the lead time by message. We won't call.",
    e_sph="Enter the sphere for at least one eye.", e_ax="With a cylinder, please enter the axis too (0–180).", e_name="Please enter your name.",
    e_email="Please enter a valid e-mail.", e_phone="Please enter a valid phone number.", e_consent="Please confirm consent to data processing.",
    e_rate="Too many requests in a short time. Try again later or call us.", e_server="Sending failed. Call us: ",
    help_k="Reading a prescription", help_h="What <em>goes where</em>",
    help=[("OD and OS", "OD (D, R) is the right eye, OS (L) the left eye. OU means the same for both eyes."),
          ("Sphere — SPH, sph", "The main dioptre, always with a sign: minus for myopia, plus for hypermetropia. E.g. −1.75."),
          ("Cylinder — CYL, cyl", "Astigmatism. If there is none on the prescription, leave it empty. Copy the sign (+ or −) as written."),
          ("Axis — AX, ax", "A number from 0 to 180 next to the cylinder, sometimes with °. No cylinder, no axis."),
          ("Addition — ADD", "Extra power for near, for progressive and reading glasses. Children usually have none."),
          ("Prism — Δ, pr", "Rare. Enter it only if the doctor prescribed it, with its base: up, down, in or out."),
          ("Not sure about something?", "Fill in what you can and add the rest in the note — or send a photo of the prescription to Anna on Telegram.")],
    help_tg="Photo of the prescription on Telegram →",
)

PROMO["ru"] = dict(
    sl_new_k="Новое в салоне", sl_new_h="Новые оправы", sl_new_p="Только что поступили — посмотрите и примерьте в салоне.", sl_new_cta="Все новинки",
    sl_sale_k="Акция", sl_sale_h="Солнцезащитные очки по акции", sl_sale_p="До −{pct}%, пока действует акция.", sl_sale_cta="Солнцезащитные по акции",
    sl_kids_k="Для детей", sl_kids_h="Детские очки", sl_kids_steps=["Рецепт детского офтальмолога", "Оправа от {kids_min} RSD", "Линзы от 2 000 RSD пара, изготовление от 1 дня"],
    sl_kids_cta="Пришлите рецепт — цена в сообщении", sl_kids_more="Детские оправы", sl_prev="Назад", sl_next="Дальше",
    ru_k="Говорим по-русски", ru_h="Вопросы на русском — <em>пишите Анне</em>",
    ru_p="Анна — медицинский оптик и оптометрист, опыт более 18 лет. Ответит на вопросы об очках, линзах для очков и контактных линзах на русском — в Telegram.",
    ru_ru="",
    ru_btn="Написать в Telegram", ru_rx="Пришлите рецепт — цена в сообщении →", ru_alt="Анна, медицинский оптик и оптометрист",
    ast_k="Астигматизм", ast_h="Линзы при астигматизме — <em>без переплаты</em>",
    ast_p="За рецепт с цилиндром нередко называют цену от 15 000 динаров и выше. У нас линзы для астигматизма — от 2 000 RSD за пару без покрытий и от 3 200 RSD за пару с антибликовым покрытием.",
    ast_rows=[("Цилиндр до 2,00 D", "без покрытий от 2 000 RSD пара<br>с антибликовым покрытием от 3 200 RSD пара"),
              ("Цилиндр больше 2,00 D", "от 2 400 RSD за линзу"),
              ("Срок", "линзы со склада от 1 дня<br>под заказ 3–15 рабочих дней")],
    ast_cta="Впишите рецепт — пришлём цену и срок сообщением",
    rx_nav="Цена линз", rx_title="Цена линз по рецепту — ответ сообщением | Optika Ginter Нови-Сад",
    rx_desc="Впишите данные рецепта (сфера, цилиндр, ось) — пришлём цены линз и срок изготовления на e-mail или в Viber. Без звонков. Линзы от 2 000 RSD пара.",
    rx_kicker="Цена по рецепту", rx_h1="Цена линз <em>по вашему рецепту</em>",
    rx_lead="Впишите данные из рецепта — пришлём цены линз и срок изготовления сообщением на e-mail или в Viber. Звонить не будем.",
    rx_form_k="Рецепт", rx_form_h="Данные <em>из рецепта</em>",
    rx_who="Для кого очки", rx_who_o=[("dete", "Для ребёнка"), ("odrasli", "Для взрослого")],
    rx_type="Какие очки", rx_type_o=[("daljina", "Для дали"), ("blizina", "Для близи / чтения"), ("progresivne", "Прогрессивные"), ("ne_znam", "Не знаю")],
    od="Правый глаз · OD", os="Левый глаз · OS",
    f_sph="Сфера", f_cyl="Цилиндр", f_ax="Ось", f_add="Аддидация", f_pr="Призма", f_base="База",
    base_o=[("", "—"), ("gore", "вверх"), ("dole", "вниз"), ("unutra", "к носу"), ("spolja", "к виску")],
    f_pd="Межзрачковое расстояние (PD), если указано", f_prism_show="В рецепте есть призма",
    f_name="Имя", f_reply="Куда ответить", reply_o=[("email", "E-mail"), ("viber", "Viber")],
    f_email="E-mail", f_viber="Номер Viber", f_phone_ph="+381 6x xxx xxxx",
    f_comment="Комментарий (необязательно)", f_comment_ph="например: «оправа есть», «нужны и для компьютера»",
    consent="Я прямо соглашаюсь, чтобы Optika Ginter обработала данные этого запроса, включая данные рецепта (сведения о здоровье), чтобы прислать мне цену и срок. Если запрос для ребёнка, подтверждаю, что я родитель или опекун.", privacy="Политика конфиденциальности",
    btn_send="Отправить — цена в сообщении",
    rx_note="Отвечаем в рабочее время, обычно в тот же день. Цена ориентировочная; точную подтверждаем, когда увидим рецепт в салоне.",
    ok_h="Спасибо, рецепт получен", ok="Пришлём цены линз и срок изготовления сообщением. Звонить не будем.",
    e_sph="Впишите сферу хотя бы для одного глаза.", e_ax="При цилиндре впишите и ось (0–180).", e_name="Впишите имя.",
    e_email="Впишите корректный e-mail.", e_phone="Впишите корректный номер телефона.", e_consent="Подтвердите согласие на обработку данных.",
    e_rate="Слишком много запросов за короткое время. Попробуйте позже или позвоните нам.", e_server="Ошибка отправки. Позвоните нам: ",
    help_k="Как читать рецепт", help_h="Что <em>куда вписать</em>",
    help=[("OD и OS", "OD (D, R) — правый глаз, OS (L) — левый. Если написано OU — одинаково для обоих глаз."),
          ("Сфера — SPH, sph", "Основная диоптрия, всегда со знаком: минус при миопии, плюс при гиперметропии. Например, −1,75."),
          ("Цилиндр — CYL, cyl", "Астигматизм. Если в рецепте его нет — оставьте пустым. Знак (+ или −) перепишите как есть."),
          ("Ось — AX, ax", "Число от 0 до 180 рядом с цилиндром, иногда со знаком °. Без цилиндра оси нет."),
          ("Аддидация — ADD", "Добавка для близи в прогрессивных очках и очках для чтения. У детей обычно нет."),
          ("Призма — Δ, pr", "Редко. Вписывайте, только если её назначил врач, вместе с базой: вверх, вниз, к носу или к виску."),
          ("Что-то непонятно?", "Впишите, что получается, остальное — в комментарий. Или пришлите фото рецепта Анне в Telegram.")],
    help_tg="Фото рецепта в Telegram →",
)

# ── Izmene 18.12.2026 (Ana): SPH/CYL/AX, više načina odgovora, bez «ne zovemo», kontakt Telegram u timu ──
PROMO['sr'].update({'rx_title': 'Cena stakala za naočare od 2.000 RSD par | Optika Ginter', 'rx_desc': 'Sa antirefleksnim slojem od 3.200, Essilor od 9.200 RSD par. Cilindar do 2,00 D bez doplate. Pošaljite recept, cena stiže porukom.', 'rx_lead': 'Upišite podatke iz recepta — pošaljemo vam cene stakala i rok izrade na način koji vam odgovara.', 'f_sph': 'SPH', 'f_cyl': 'CYL', 'f_ax': 'AX', 'f_add': 'ADD', 'plan': '0 (plan)', 'f_reply': 'Kako da vam odgovorimo', 'reply_o': [('email', 'E-mail'), ('viber', 'Viber'), ('telegram', 'Telegram'), ('whatsapp', 'WhatsApp'), ('poziv', 'Poziv')], 'c_lab': {'email': 'E-mail', 'viber': 'Broj za Viber', 'telegram': 'Telegram: @korisničko ime ili broj', 'whatsapp': 'Broj za WhatsApp', 'poziv': 'Broj telefona'}, 'no_call': 'Ne zovite me — samo poruka', 'ok': 'Poslaćemo vam cene stakala i rok izrade na način koji ste izabrali.', 'e_contact': 'Upišite kontakt za odgovor.', 'ast_p': 'Stakla sa cilindrom kod nas koštaju isto kao obična: od 2.000 RSD par bez slojeva i od 3.200 RSD par sa antirefleksnim slojem.', 'help': [('OD i OS', 'OD (D, R) je desno oko, OS (L) levo oko. Ako u receptu piše OU — isto za oba oka.'), ('SPH, sph — sfera', 'Glavna dioptrija, uvek sa znakom: minus za miopiju, plus za hipermetropiju. Npr. −1,75. Nula ili „plan” — bez dioptrije.'), ('CYL, cyl — cilindar', 'Astigmatizam. Ako ga nema u receptu, ostavite prazno. Znak (+ ili −) prepišite kako piše.'), ('AX, ax — osa', 'Broj od 0 do 180, piše se uz cilindar, ponekad sa znakom °. Bez cilindra osa ne postoji.'), ('ADD — adicija', 'Dodatak za blizinu kod progresivnih naočara i naočara za čitanje. Kod dece obično nema.'), ('Prizma — Δ, pr', 'Retko. Upisuje se samo ako ju je lekar propisao, zajedno sa bazom: gore, dole, unutra ili spolja.'), ('Nešto nije jasno?', 'Upišite šta umete, ostalo u napomenu — ili <a class="link-in" href="{tg}" target="_blank" rel="noopener">pošaljite fotografiju recepta u Telegram</a>.')], 'hero_rx': 'Saznajte cenu stakala', 'rx_sub': 'cena po vašem receptu', 'team_tg': 'Pišite u Telegram'})
PROMO['hu'].update({'rx_title': 'Szemüveglencse ára 2000 RSD-tól páronként | Optika Ginter', 'rx_desc': 'Tükröződésmentes réteggel 3200, Essilor 9200 RSD-tól páronként. Cilinder 2,00 D-ig felár nélkül. Küldje el a receptet, az árat üzenetben írjuk meg.', 'rx_lead': 'Írja be a recept adatait — a lencsék árát és az elkészítés idejét az Önnek kényelmes módon küldjük el.', 'f_sph': 'SPH', 'f_cyl': 'CYL', 'f_ax': 'AX', 'f_add': 'ADD', 'plan': '0 (plano)', 'f_reply': 'Hogyan válaszoljunk', 'reply_o': [('email', 'E-mail'), ('viber', 'Viber'), ('telegram', 'Telegram'), ('whatsapp', 'WhatsApp'), ('poziv', 'Hívás')], 'c_lab': {'email': 'E-mail', 'viber': 'Viber-szám', 'telegram': 'Telegram: @felhasználónév vagy szám', 'whatsapp': 'WhatsApp-szám', 'poziv': 'Telefonszám'}, 'no_call': 'Ne hívjanak — csak üzenet', 'ok': 'A lencsék árát és az elkészítés idejét a választott módon küldjük el.', 'e_contact': 'Adja meg az elérhetőséget a válaszhoz.', 'ast_p': 'A cilinderes lencsék nálunk ugyanannyiba kerülnek, mint a hagyományosak: bevonat nélkül 2000 RSD/pártól, tükröződésmentes bevonattal 3200 RSD/pártól.', 'help': [('OD és OS', 'Az OD (D, R) a jobb szem, az OS (L) a bal szem. Ha OU szerepel — mindkét szemre ugyanaz.'), ('SPH, sph — szféra', 'A fő dioptria, mindig előjellel: mínusz myopiánál, plusz hypermetropiánál. Pl. −1,75. Nulla vagy „plano” — dioptria nélkül.'), ('CYL, cyl — cilinder', 'Asztigmia. Ha nincs a receptben, hagyja üresen. Az előjelet (+ vagy −) úgy írja, ahogy szerepel.'), ('AX, ax — tengely', '0 és 180 közötti szám a cilinder mellett, néha ° jellel. Cilinder nélkül nincs tengely.'), ('ADD — addíció', 'Közeli többlet progresszív és olvasószemüveghez. Gyerekeknél általában nincs.'), ('Prizma — Δ, pr', 'Ritka. Csak akkor írja be, ha az orvos előírta, a bázissal együtt: fel, le, be vagy ki.'), ('Valami nem világos?', 'Írja be, amit tud, a többit a megjegyzésbe — vagy <a class="link-in" href="{tg}" target="_blank" rel="noopener">küldje el a recept fotóját Telegramon</a>.')], 'hero_rx': 'Lencseár lekérése', 'rx_sub': 'ár az Ön receptje alapján', 'team_tg': 'Írjon Telegramon'})
PROMO['en'].update({'rx_title': 'Eyeglass lens prices from 2,000 RSD a pair | Optika Ginter', 'rx_desc': 'Anti-reflective from 3,200, Essilor from 9,200 RSD a pair. Cylinder up to 2.00 D at no extra cost. Send your prescription, get the price by message.', 'rx_lead': "Enter the details from your prescription — we'll send lens prices and the lead time whichever way suits you.", 'f_sph': 'SPH', 'f_cyl': 'CYL', 'f_ax': 'AX', 'f_add': 'ADD', 'plan': '0 (plano)', 'f_reply': 'How should we reply', 'reply_o': [('email', 'E-mail'), ('viber', 'Viber'), ('telegram', 'Telegram'), ('whatsapp', 'WhatsApp'), ('poziv', 'Call')], 'c_lab': {'email': 'E-mail', 'viber': 'Viber number', 'telegram': 'Telegram: @username or number', 'whatsapp': 'WhatsApp number', 'poziv': 'Phone number'}, 'no_call': "Please don't call — message only", 'ok': "We'll send lens prices and the lead time the way you chose.", 'e_contact': 'Please enter how we can reach you.', 'ast_p': 'Lenses with a cylinder cost the same as regular lenses with us: from 2,000 RSD a pair uncoated and from 3,200 RSD a pair with an anti-reflective coating.', 'help': [('OD and OS', 'OD (D, R) is the right eye, OS (L) the left eye. OU means the same for both eyes.'), ('SPH, sph — sphere', 'The main dioptre, always with a sign: minus for myopia, plus for hypermetropia. E.g. −1.75. Zero or “plano” — no dioptre.'), ('CYL, cyl — cylinder', 'Astigmatism. If there is none on the prescription, leave it empty. Copy the sign (+ or −) as written.'), ('AX, ax — axis', 'A number from 0 to 180 next to the cylinder, sometimes with °. No cylinder, no axis.'), ('ADD — addition', 'Extra power for near, for progressive and reading glasses. Children usually have none.'), ('Prism — Δ, pr', 'Rare. Enter it only if the doctor prescribed it, with its base: up, down, in or out.'), ('Not sure about something?', 'Fill in what you can and add the rest in the note — or <a class="link-in" href="{tg}" target="_blank" rel="noopener">send a photo of the prescription on Telegram</a>.')], 'hero_rx': 'Get a lens price', 'rx_sub': 'price for your prescription', 'team_tg': 'Message on Telegram'})
PROMO['ru'].update({'rx_title': 'Цены на линзы для очков от 2 000 RSD за пару | Optika Ginter', 'rx_desc': 'С антибликом от 3 200, Essilor от 9 200 RSD за пару. Цилиндр до 2,00 D без доплаты. Пришлите рецепт, цену ответим сообщением.', 'rx_lead': 'Впишите данные из рецепта — пришлём цены линз и срок изготовления удобным вам способом.', 'f_sph': 'SPH', 'f_cyl': 'CYL', 'f_ax': 'AX', 'f_add': 'ADD', 'plan': '0 (план)', 'f_reply': 'Куда ответить', 'reply_o': [('email', 'E-mail'), ('viber', 'Viber'), ('telegram', 'Telegram'), ('whatsapp', 'WhatsApp'), ('poziv', 'Звонок')], 'c_lab': {'email': 'E-mail', 'viber': 'Номер Viber', 'telegram': 'Telegram: @имя или номер', 'whatsapp': 'Номер WhatsApp', 'poziv': 'Номер телефона'}, 'no_call': 'Не звоните — только сообщение', 'ok': 'Пришлём цены линз и срок изготовления выбранным способом.', 'e_contact': 'Укажите, куда вам ответить.', 'ast_p': 'Линзы с цилиндром у нас стоят столько же, сколько обычные: от 2 000 RSD за пару без покрытий и от 3 200 RSD за пару с антибликовым покрытием.', 'help': [('OD и OS', 'OD (D, R) — правый глаз, OS (L) — левый. Если написано OU — одинаково для обоих глаз.'), ('SPH, sph — сфера', 'Основная диоптрия, всегда со знаком: минус при миопии, плюс при гиперметропии. Например, −1,75. Ноль или «план» — без диоптрий.'), ('CYL, cyl — цилиндр', 'Астигматизм. Если в рецепте его нет — оставьте пустым. Знак (+ или −) перепишите как есть.'), ('AX, ax — ось', 'Число от 0 до 180 рядом с цилиндром, иногда со знаком °. Без цилиндра оси нет.'), ('ADD — аддидация', 'Добавка для близи в прогрессивных очках и очках для чтения. У детей обычно нет.'), ('Призма — Δ, pr', 'Редко. Вписывайте, только если её назначил врач, вместе с базой: вверх, вниз, к носу или к виску.'), ('Что-то непонятно?', 'Впишите, что получается, остальное — в комментарий. Или <a class="link-in" href="{tg}" target="_blank" rel="noopener">пришлите фото рецепта в Telegram</a>.')], 'hero_rx': 'Узнать цену линз', 'rx_sub': 'цена по вашему рецепту', 'team_tg': 'Написать в Telegram'})
for _l in PROMO:
    PROMO[_l]['help'] = [(a, b.replace('{tg}', TELEGRAM)) for a, b in PROMO[_l]['help']]

# ── Slajder v3 (Ana, 18.12.2026): kratko, jedna kuka po slajdu; redosled akcija → novo → deca → cena po receptu ──
_SL = {
 "sr": dict(sl_sale_k="Akcija", sl_sale_h="Sunčane naočare do −{pct}%", sl_sale_p="Broj modela je ograničen.", sl_sale_cta="Izaberite sa popustom",
            sl_new_k="Novo", sl_new_h="Novi okviri su stigli", sl_new_p="Isprobajte ih prvi.", sl_new_cta="Pogledajte novitete",
            sl_kids_k="Za decu", sl_kids_h="Dečiji okviri od {kids_min} RSD", sl_kids_p="Stakla od 2.000 RSD par · gotovo od 1 dana", sl_kids_cta="Izaberite dečiji okvir", sl_kids_more="Cena po receptu",
            sl_rx_k="Bez poziva i čekanja", sl_rx_h="Saznajte cenu naočara od kuće", sl_rx_p="Upišite recept — cenu stakala i rok šaljemo na Viber, Telegram ili e-mail.", sl_rx_cta="Saznajte cenu",
            sl_rx_rows=[("Stakla", "od 2.000 RSD par"), ("Sa antirefleksnim slojem", "od 3.200 RSD par"), ("Gotovo", "od 1 dana")]),
 "hu": dict(sl_sale_k="Akció", sl_sale_h="Napszemüvegek akár −{pct}%", sl_sale_p="Korlátozott számú modell.", sl_sale_cta="Válasszon kedvezménnyel",
            sl_new_k="Újdonság", sl_new_h="Megérkeztek az új keretek", sl_new_p="Próbálja fel elsőként.", sl_new_cta="Újdonságok",
            sl_kids_k="Gyerekeknek", sl_kids_h="Gyerekkeretek {kids_min} RSD-től", sl_kids_p="Lencsék 2000 RSD/pártól · elkészítés 1 naptól", sl_kids_cta="Gyerekkeret választása", sl_kids_more="Ár recept alapján",
            sl_rx_k="Hívás és sorban állás nélkül", sl_rx_h="Tudja meg a szemüveg árát otthonról", sl_rx_p="Írja be a receptet — a lencsék árát és határidejét Viberen, Telegramon vagy e-mailben küldjük.", sl_rx_cta="Ár lekérése",
            sl_rx_rows=[("Lencsék", "2000 RSD/pártól"), ("Tükröződésmentes bevonattal", "3200 RSD/pártól"), ("Elkészítés", "1 naptól")]),
 "en": dict(sl_sale_k="Sale", sl_sale_h="Sunglasses up to −{pct}%", sl_sale_p="Limited number of models.", sl_sale_cta="Shop the sale",
            sl_new_k="New in", sl_new_h="New frames just arrived", sl_new_p="Be the first to try them on.", sl_new_cta="See what's new",
            sl_kids_k="For kids", sl_kids_h="Kids' frames from {kids_min} RSD", sl_kids_p="Lenses from 2,000 RSD a pair · ready from 1 day", sl_kids_cta="Choose a kids' frame", sl_kids_more="Price for your prescription",
            sl_rx_k="No calls, no queues", sl_rx_h="Get your glasses price from home", sl_rx_p="Enter your prescription — we'll send the lens price and lead time via Viber, Telegram or e-mail.", sl_rx_cta="Get a price",
            sl_rx_rows=[("Lenses", "from 2,000 RSD a pair"), ("Anti-reflective", "from 3,200 RSD a pair"), ("Ready", "from 1 day")]),
 "ru": dict(sl_sale_k="Акция", sl_sale_h="Солнцезащитные очки до −{pct}%", sl_sale_p="Количество моделей ограничено.", sl_sale_cta="Выбрать со скидкой",
            sl_new_k="Новинки", sl_new_h="Новые оправы уже в салоне", sl_new_p="Примерьте первыми.", sl_new_cta="Смотреть новинки",
            sl_kids_k="Для детей", sl_kids_h="Детские оправы от {kids_min} RSD", sl_kids_p="Линзы от 2 000 RSD за пару · готово от 1 дня", sl_kids_cta="Выбрать детскую оправу", sl_kids_more="Цена по рецепту",
            sl_rx_k="Без звонков и очередей", sl_rx_h="Узнайте цену очков, не выходя из дома", sl_rx_p="Впишите рецепт — пришлём цену линз и срок в Viber, Telegram или на почту.", sl_rx_cta="Узнать цену",
            sl_rx_rows=[("Линзы", "от 2 000 RSD пара"), ("С антибликовым покрытием", "от 3 200 RSD пара"), ("Готово", "от 1 дня")]),
}
for _l in PROMO: PROMO[_l].update(_SL[_l])

# ── Posle slanja recepta (Ana, 18.12.2026) ──
_OK = {
 "sr": dict(ok_h="Hvala, vaš recept je primljen", ok="Javićemo vam se uskoro.", ok_cat_p="U međuvremenu pogledajte okvire koje imamo u salonu.", ok_cat="Katalog okvira"),
 "hu": dict(ok_h="Köszönjük, megkaptuk a receptjét", ok="Hamarosan jelentkezünk.", ok_cat_p="Addig is nézze meg az üzletünkben kapható kereteket.", ok_cat="Keretkatalógus"),
 "en": dict(ok_h="Thank you, we've received your prescription", ok="We'll get in touch with you shortly.", ok_cat_p="Meanwhile, take a look at the frames we have in our shop.", ok_cat="Frame catalogue"),
 "ru": dict(ok_h="Спасибо, ваш рецепт получен", ok="Мы свяжемся с вами в ближайшее время.", ok_cat_p="А пока можете посмотреть оправы, которые есть в нашей оптике.", ok_cat="Каталог оправ"),
}
for _l in PROMO: PROMO[_l].update(_OK[_l])

_AX = {"sr": "Osa je broj od 0 do 180.", "hu": "A tengely 0 és 180 közötti szám.", "en": "The axis is a number from 0 to 180.", "ru": "Ось — число от 0 до 180."}
for _l in PROMO: PROMO[_l]["e_ax"] = _AX[_l]

# ── Baneri brendova (Ana, 25.12.2026) — prvi slajdovi na početnoj: isečene fotografije okvira, bez kartica ──
# until — posle ovog datuma slajd nestaje sam (kad ističe oznaka «Novo»).
# imgs — (šifra = img/baner/<šifra>-480|1180.webp, klasa položaja u page.html, da li je veliki okvir); redosled opisa u alt je isti
# Redosled na početnoj: Ray-Ban → Arnette na akciji → cena stakala → dečiji okviri → Stellest → Vogue → sunčane na akciji (dok akcija traje)
SLIDE_ORDER = ["rayban", "arnette", "rx", "kids", "st", "vogue", "sale"]
BRAND_BANNERS = [
    dict(key="rayban", brand="Ray-Ban", slug="ray-ban", until="2027-01-24", imgs=[("1163", "a", 0), ("1164", "b", 0), ("1156", "c", 1)], alt=dict(
        sr=("svetlobraon ovalni okvir", "metalni okvir sa zelenim drškama", "havana okvir"),
        hu=("világosbarna ovális keret", "fémkeret zöld szárakkal", "havanna színű keret"),
        en=("light brown oval frame", "metal frame with green temples", "havana frame"),
        ru=("светло-коричневая овальная оправа", "металлическая оправа с зелёными заушниками", "оправа цвета гавана"))),
    dict(key="vogue", brand="Vogue", slug="vogue", until="2027-01-24",
         # foto Luxottica (FW26): dozvola do 02.08.2027 — until nikad posle tog datuma; model na slici VO 5728U
         photo="vogue-foto", photo_frame="1171", imgs=[("1150", "d", 0), ("1166", "e", 0), ("1171", "f", 1), ("1167", "g", 0)], alt=dict(
        sr=("okvir bez rama sa zlatnim karikama", "metalni okvir cat-eye oblika", "crni ovalni okvir", "okrugli metalni okvir"),
        hu=("keret nélküli szemüveg arany láncszemekkel", "cat-eye fémkeret", "fekete ovális keret", "kerek fémkeret"),
        en=("rimless frame with gold links", "metal cat-eye frame", "black oval frame", "round metal frame"),
        ru=("оправа без ободка с золотистыми звеньями", "металлическая оправа «кошачий глаз»", "чёрная овальная оправа", "круглая металлическая оправа"))),
]
_BB = {  # naslov: reč pre brenda, reč posle brenda, drugi red; {b} = brend
    "sr": dict(bb_h=("Novi", "okviri", "su već u salonu!"), bb_cta="Pogledajte {b}", bb_addr="Trg Republike 25, Novi Sad"),
    "hu": dict(bb_h=("Az új", "keretek", "már az üzletünkben!"), bb_cta="{b} keretek", bb_addr="Trg Republike 25, Újvidék"),
    "en": dict(bb_h=("New", "frames", "are now in store!"), bb_cta="View {b}", bb_addr="Trg Republike 25, Novi Sad"),
    "ru": dict(bb_h=("Новые оправы", "", "уже в салоне!"), bb_cta="Смотреть {b}", bb_addr="Trg Republike 25, Нови-Сад"),
}
for _l, _d in _BB.items(): PROMO[_l].update(_d)

# ── Baner brenda sa fotografijom na modelu (Ana, 28.12.2026): polje photo u BRAND_BANNERS; {p} = najniža cena novih okvira iz CRM-a ──
_BF = {
    "sr": dict(bf_h=("Novi", "okviri", "od {p}"), bf_p="Probajte ih u centru Novog Sada. Određivanje dioptrije je besplatno.", bf_alt="Devojka u naočarima {b}", bf_fr="{b} VO 5728U, crni ovalni okvir"),
    "hu": dict(bf_h=("Új", "keretek", "{p}-tól"), bf_p="Próbálja fel őket Újvidék központjában. A dioptria meghatározása ingyenes.", bf_alt="Nő {b} szemüvegben", bf_fr="{b} VO 5728U, fekete ovális keret"),
    "en": dict(bf_h=("New", "frames", "from {p}"), bf_p="Try them on in the centre of Novi Sad. Determining your prescription is free.", bf_alt="Woman wearing {b} glasses", bf_fr="{b} VO 5728U, black oval frame"),
    "ru": dict(bf_h=("Новые оправы", "", "от {p}"), bf_p="Примерьте в центре Нови-Сада. Определим диоптрии бесплатно.", bf_alt="Девушка в очках {b}", bf_fr="{b} VO 5728U, чёрная овальная оправа"),
}
for _l, _d in _BF.items(): PROMO[_l].update(_d)

# ── Baner brenda na akciji (Ana, 29.12.2026): Arnette −20%. {d} = procenat, {p} = najniža akcijska cena, oba iz CRM-a.
# Slajd se pojavljuje sam kad je u katalogu bar `min` neprodatih okvira brenda sa akcijskom cenom, i nestaje kad se popust skine.
# foto: kadar iz Arnette videa (Luxottica FW26), dozvola do 31.03.2027 — until nikad posle tog datuma
# Materijal: na drškama piše «including bio-nylon» (bio-najlon ≠ reciklirana plastika), deo modela je «recycled» — zato oba; ne pisati da su SVI okviri od reciklirane plastike
SALE_BANNERS = [dict(key="arnette", brand="Arnette", slug="arnette", until="2027-03-30", photo="arnette-foto", frame="0729", frames=("0722", "0729", "0727"), min=5)]
_BS = {
    "sr": dict(bs_h=("{b} okviri", "uz {d}% popusta"), bs_from="Od {p}.", bs_p="Okviri sa bio-najlonom i recikliranom plastikom. Određivanje dioptrije je besplatno.", bs_alt="Mladić u naočarima {b}", bs_fr="{b} 7237U, okvir od plastike"),
    "hu": dict(bs_h=("{b} keretek", "{d}% kedvezménnyel"), bs_from="Már {p}-tól.", bs_p="Bio-nejlon és újrahasznosított műanyag felhasználásával. A dioptria meghatározása ingyenes.", bs_alt="Fiatal férfi {b} szemüvegben", bs_fr="{b} 7237U, műanyag keret"),
    "en": dict(bs_h=("{b} frames", "{d}% off"), bs_from="From {p}.", bs_p="Made with bio-nylon and recycled plastic. Determining your prescription is free.", bs_alt="Young man wearing {b} glasses", bs_fr="{b} 7237U, plastic frame"),
    "ru": dict(bs_h=("Оправы {b}", "со скидкой {d}%"), bs_from="От {p}.", bs_p="С био-нейлоном и переработанным пластиком. Определим диоптрии бесплатно.", bs_alt="Молодой человек в очках {b}", bs_fr="{b} 7237U, пластиковая оправа"),
}
for _l, _d in _BS.items(): PROMO[_l].update(_d)

# ── Baner Stellest (Ana, 25.12.2026) — posle baner brendova; cena iz stellest_content.ST_PRICE, uvek −10% ──
_STB = {
    "sr": dict(stb_h=("", "stakla", "za decu sa miopijom"), stb_u="za jedno staklo", stb_cta="Saznajte više", stb_alt="Dečak u naočarima sa Stellest staklima"),
    "hu": dict(stb_h=("", "lencsék", "myopiás gyerekeknek"), stb_u="egy lencse ára", stb_cta="Részletek", stb_alt="Kisfiú Stellest lencsés szemüvegben"),
    "en": dict(stb_h=("", "lenses", "for kids with myopia"), stb_u="per lens", stb_cta="Learn more", stb_alt="Boy wearing glasses with Stellest lenses"),
    "ru": dict(stb_h=("Линзы", "", "для детей с миопией"), stb_u="за одну линзу", stb_cta="Подробнее", stb_alt="Мальчик в очках с линзами Stellest"),
}
for _l, _d in _STB.items(): PROMO[_l].update(_d)
