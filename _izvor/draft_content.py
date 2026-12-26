# -*- coding: utf-8 -*-
# NACRT (Ana, 18.12.2026): pojednostavljen sajt — kraći FAQ, jedinstvena tabela cena stakala, kartice usluga na početnoj.
LENS_H = {"sr": "Cene stakala", "hu": "Lencseárak", "en": "Lens prices", "ru": "Цены на линзы"}
LENS_ROWS = {
 "sr": [("Stakla bez slojeva", "od 2.000 RSD par"), ("Sa antirefleksnim slojem", "od 3.200 RSD par"), ("Cilindar preko 2,00 D", "od 2.400 RSD po staklu"),
        ("Essilor (Francuska)", "od 9.200 RSD par · garancija 2 godine"), ("Rok", "sa stanja od 1 dana · po porudžbini 3–15 radnih dana")],
 "hu": [("Bevonat nélküli lencsék", "2000 RSD/pártól"), ("Tükröződésmentes bevonattal", "3200 RSD/pártól"), ("Cilinder 2,00 D felett", "2400 RSD/lencsétől"),
        ("Essilor (Franciaország)", "9200 RSD/pártól · 2 év garancia"), ("Határidő", "raktárról 1 naptól · rendelésre 3–15 munkanap")],
 "en": [("Uncoated lenses", "from 2,000 RSD a pair"), ("Anti-reflective", "from 3,200 RSD a pair"), ("Cylinder over 2.00 D", "from 2,400 RSD per lens"),
        ("Essilor (France)", "from 9,200 RSD a pair · 2-year warranty"), ("Lead time", "stock from 1 day · to order 3–15 working days")],
 "ru": [("Линзы без покрытий", "от 2 000 RSD пара"), ("С антибликовым покрытием", "от 3 200 RSD пара"), ("Цилиндр больше 2,00 D", "от 2 400 RSD за линзу"),
        ("Essilor (Франция)", "от 9 200 RSD пара · гарантия 2 года"), ("Срок", "со склада от 1 дня · под заказ 3–15 рабочих дней")],
}
LENS_NOTE = {"sr": "Stakla sa cilindrom do 2,00 D koštaju isto kao obična.", "hu": "A 2,00 D-ig terjedő cilinderes lencsék ugyanannyiba kerülnek, mint a hagyományosak.",
             "en": "Lenses with a cylinder up to 2.00 D cost the same as regular ones.", "ru": "Линзы с цилиндром до 2,00 D стоят столько же, сколько обычные."}
FRAME_KIDS = {"sr": "Dečiji okvir", "hu": "Gyerekkeret", "en": "Kids' frame", "ru": "Детская оправа"}
MAKE_ROW = {"sr": ("Izrada", "besplatna uz okvir iz našeg salona"), "hu": ("Elkészítés", "ingyenes az üzletünkben vásárolt kerettel"),
            "en": ("Making the glasses", "free with a frame from our shop"), "ru": ("Изготовление", "бесплатно с оправой из нашего салона")}
# Dugmad ispod kratkih cena (dečije, izrada): forma na /cena-stakala/#recept, tabela na /cena-stakala/#cene
PRICE_BTNS = {"sr": ("Cena po vašem receptu", "Sve cene stakala"), "hu": ("Ár az Ön receptjére", "Összes lencseár"),
              "en": ("Price by prescription", "All lens prices"), "ru": ("Цена по вашему рецепту", "Все цены на линзы")}
RX_LINK = {"sr": "Cena za vaš recept — porukom →", "hu": "Ár az Ön receptjére — üzenetben →", "en": "Price for your prescription — by message →", "ru": "Цена по вашему рецепту — сообщением →"}

# Kartice usluga na početnoj: (ključ URL-a, cena/kratko)
SVC_CARDS = {
 "sr": [("MAKE_URL", "od 1 dana"), ("RX_URL", "odgovor porukom"), ("VX_URL", "od 12.500 RSD po staklu"), ("KIDS_URL", "okviri od 3.900 RSD"),
        ("STELLEST_URL", "uvek −10%"), ("SUN_URL", ""), ("KS_URL", "od 3.000 RSD"), ("#contacts", "besplatno")],
 "hu": [("MAKE_URL", "1 naptól"), ("RX_URL", "válasz üzenetben"), ("VX_URL", "12 500 RSD/lencsétől"), ("KIDS_URL", "keretek 3900 RSD-től"),
        ("STELLEST_URL", "mindig −10%"), ("SUN_URL", ""), ("KS_URL", "3000 RSD-től"), ("#contacts", "ingyenes")],
 "en": [("MAKE_URL", "from 1 day"), ("RX_URL", "reply by message"), ("VX_URL", "from 12,500 RSD per lens"), ("KIDS_URL", "frames from 3,900 RSD"),
        ("STELLEST_URL", "always −10%"), ("SUN_URL", ""), ("KS_URL", "from 3,000 RSD"), ("#contacts", "free")],
 "ru": [("MAKE_URL", "от 1 дня"), ("RX_URL", "ответ сообщением"), ("VX_URL", "от 12 500 RSD за линзу"), ("KIDS_URL", "оправы от 3 900 RSD"),
        ("STELLEST_URL", "всегда −10%"), ("SUN_URL", ""), ("KS_URL", "от 3 000 RSD"), ("#contacts", "бесплатно")],
}
EYE_TEST = {"sr": "Određivanje dioptrije", "hu": "Dioptria-meghatározás", "en": "Eye refraction", "ru": "Определение диоптрий"}
BRANDS_LBL = {"sr": "Originalni brendovi", "hu": "Eredeti márkák", "en": "Genuine brands", "ru": "Оригинальные бренды"}
