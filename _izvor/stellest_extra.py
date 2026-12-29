# -*- coding: utf-8 -*-
# Dopune stranice /stellest/ (29.12.2026). Izvori: Essilor Srbija katalog 2026 (str. 58–59), Essilor B2C leaflet.
STX = {}
STX["sr"] = dict(
  risk="Kod kratkovidosti od −8,00 D rizik od oštećenja vida je 10 puta veći nego kod −4,00 D.³",
  ch_h="Što ranije počne, to više poraste", ch_a="počela sa 7 godina", ch_b="počela sa 11 godina", ch_x="godine deteta", ch_y="dioptrija",
  ch_alt="Grafikon: kratkovidost od −1,00 D sa 7 godina dostiže oko −6,00 D do 16. godine, a ona koja počne sa 11 godina oko −3,00 D",
  ch_note="Prosečan tok bez kontrole miopije.⁴ Kod svakog deteta može biti drugačije.",
  res_k="Rezultati", res_h="Šta je pokazala <em>studija</em>",
  res=[("67%","sporiji napredak kratkovidosti u proseku, posle 2 godine.¹"),("9 od 10","dece: posle prve godine oko je raslo slično ili sporije nego kod dece koja nisu kratkovida.²"),("7 dana","najviše toliko je trebalo deci da se potpuno priviknu.²")],
  col_h="Boje za sunce, kategorija 3", cols=["Braon","Siva","Sivo-ljubičasta","Plavo-ljubičasta","Ljubičasta"],
  col_note="Zatamnjena Stellest stakla se izrađuju do −6,00 D, sa cilindrom do 4,00 D.",
  n2="² Dvogodišnje kliničko ispitivanje: 54 kratkovide dece sa Stellest staklima i 50 dece sa staklima jednake jačine. Rezultati se zasnivaju na 32 dece koja su nosila Stellest najmanje 12 sati dnevno svaki dan. Bao J. et al. Br J Ophthalmol. 2021. doi:10.1136/bjophthalmol-2020-318367. Essilor® i Stellest® su zaštićeni žigovi Essilor International.",
  n3="³ Beijing Eye Study, Ophthalmology 117, 1763–1768; Vongphanit J. et al. Ophthalmology 2002;109:704–711.", n4="⁴ A less myopic future: what are the prospects? Clin Exp Optom 98(6), 494–496.")
STX["ru"] = dict(
  risk="При миопии −8,00 D риск ухудшения зрения в 10 раз выше, чем при −4,00 D.³",
  ch_h="Чем раньше началась, тем сильнее вырастет", ch_a="началась в 7 лет", ch_b="началась в 11 лет", ch_x="возраст ребёнка", ch_y="диоптрии",
  ch_alt="График: миопия −1,00 D в 7 лет к 16 годам доходит примерно до −6,00 D, а начавшаяся в 11 лет — примерно до −3,00 D",
  ch_note="Средняя динамика без контроля миопии.⁴ У каждого ребёнка может быть по-своему.",
  res_k="Результаты", res_h="Что показало <em>исследование</em>",
  res=[("67%","в среднем настолько медленнее растёт миопия, за 2 года.¹"),("9 из 10","детей: после первого года глаз рос так же или медленнее, чем у детей без миопии.²"),("7 дней","максимум столько понадобилось детям, чтобы полностью привыкнуть.²")],
  col_h="Цвета для солнца, категория 3", cols=["Коричневый","Серый","Серо-фиолетовый","Сине-фиолетовый","Фиолетовый"],
  col_note="Солнцезащитные Stellest делают до −6,00 D, с цилиндром до 4,00 D.",
  n2="² Двухлетнее клиническое исследование: 54 ребёнка с миопией в линзах Stellest и 50 в однофокальных. Результаты основаны на 32 детях, которые носили Stellest не менее 12 часов в день каждый день. Bao J. et al. Br J Ophthalmol. 2021. doi:10.1136/bjophthalmol-2020-318367. Essilor® и Stellest® — товарные знаки Essilor International.",
  n3="³ Beijing Eye Study, Ophthalmology 117, 1763–1768; Vongphanit J. et al. Ophthalmology 2002;109:704–711.", n4="⁴ A less myopic future: what are the prospects? Clin Exp Optom 98(6), 494–496.")

A = [-1,-1.8,-2.7,-3.4,-4.1,-4.7,-5.1,-5.4,-5.7,-6]   # 7–16 godina
B = [-1,-1.5,-2,-2.3,-2.6,-2.9]                       # 11–16 godina
def chart(x):
    X = lambda a: 52 + (a-7)*44; Y = lambda d: 24 - d*44
    grid = "".join(f'<line x1="52" x2="448" y1="{Y(-d)}" y2="{Y(-d)}" stroke="#DED2B8"/><text x="42" y="{Y(-d)+4}" text-anchor="end">{"−" if d else ""}{d}</text>' for d in (0,2,4,6))
    ticks = "".join(f'<text x="{X(a)}" y="312" text-anchor="middle">{a}</text>' for a in (7,9,11,13,15,16))
    pl = lambda s, a0: " ".join(f"{X(a0+i):.0f},{Y(d):.0f}" for i, d in enumerate(s))
    return f'''<svg viewBox="0 0 520 352" role="img" aria-label="{x['ch_alt']}">{grid}{ticks}
<text x="250" y="342" text-anchor="middle">{x['ch_x']}</text>
<polyline points="{pl(A,7)}" fill="none" stroke="#C9431F" stroke-width="3"/><polyline points="{pl(B,11)}" fill="none" stroke="#93713D" stroke-width="3"/>
<circle cx="{X(7)}" cy="{Y(-1)}" r="5" fill="#C9431F"/><circle cx="{X(11)}" cy="{Y(-1)}" r="5" fill="#93713D"/><circle cx="{X(16)}" cy="{Y(-6)}" r="5" fill="#C9431F"/><circle cx="{X(16)}" cy="{Y(-2.9)}" r="5" fill="#93713D"/>
<text class="v" x="{X(16)+11}" y="{Y(-6)+7}" fill="#C9431F">−6</text><text class="v" x="{X(16)+11}" y="{Y(-2.9)+7}" fill="#93713D">−3</text>
<text class="s" x="{X(8.1)}" y="{Y(-4.9)}" fill="#C9431F" text-anchor="middle">{x['ch_a']}</text><text class="s" x="{X(13.6)}" y="{Y(-1.05)}" fill="#93713D" text-anchor="middle">{x['ch_b']}</text></svg>'''
LC = ["#5A4034","#50535C","#4F3E49","#3B2C66","#57365A"]
def colors(x):
    return "".join(f'<li><svg viewBox="0 0 100 92" aria-hidden="true"><path d="M8 34C10 10 32 4 54 4c26 0 40 12 40 34 0 28-18 50-44 50C24 88 5 62 8 34Z" fill="{c}"/><path d="M20 30C26 16 40 12 54 12" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-linecap="round"/></svg><span>{n}</span></li>' for c, n in zip(LC, x["cols"]))
CSS = """<style>
.sx-h2{ font-size:clamp(28px,4vw,48px)!important; margin-top:var(--sp-sub); }
.sx-chart{ background:var(--white); padding:26px 26px 20px; border:1px solid var(--line); }
.sx-chart h3{ font-size:24px; margin-bottom:14px; } .sx-chart svg{ width:100%; height:auto; display:block; }
.sx-chart text{ font-family:Cabin,Commissioner,sans-serif; font-size:14px; fill:#6d6656; } .sx-chart text.v{ font-size:24px; font-family:var(--serif); } .sx-chart text.s{ font-size:15px; font-weight:600; }
@media(max-width:599px){ .sx-chart{ padding:20px 16px 16px; } .sx-chart text{ font-size:21px; } .sx-chart text.s{ font-size:22px; } .sx-chart text.v{ font-size:32px; } }
.sx-chart text[fill="#C9431F"]{ fill:#C9431F; } .sx-chart text[fill="#93713D"]{ fill:#93713D; }
.sx-chart p{ font-size:13.5px; color:var(--ink-soft); margin-top:12px; }
.sx-how{ display:grid; gap:44px; align-items:center; margin-top:var(--sp-h); } @media(min-width:960px){ .sx-how{ grid-template-columns:1.1fr .9fr; gap:84px; } }
.sx-how .st-list{ margin-top:0; }
.sx-how .st-list li b,.sx-two .st-list li b{ font-size:22px; }
.sx-eyes{ display:grid; gap:24px; margin-top:var(--sp-h); } @media(min-width:760px){ .sx-eyes{ grid-template-columns:1fr 1fr; gap:32px; } }
.sx-eye{ background:#fff; border:1px solid var(--line); padding:28px; } .sx-eye h3{ font-size:28px; margin:18px 0 8px; } .sx-eye p{ color:var(--ink-soft); font-size:16px; }
.sx-pic{ position:relative; } .sx-pic img{ width:100%; height:auto; display:block; } .sx-pic span{ position:absolute; right:26.5%; width:34%; text-align:right; font-weight:600; font-size:clamp(11.5px,1.15vw,15px); line-height:1.25; color:var(--ink); } .sx-pic .a{ top:12%; } .sx-pic .b{ top:13.5%; }
.sx-res{ display:grid; margin-top:var(--sp-h); border-top:1px solid var(--gold); } .sx-res div{ padding:var(--sp-row) 0; border-bottom:1px solid var(--line); }
@media(min-width:760px){ .sx-res{ grid-template-columns:repeat(3,1fr); } .sx-res div{ padding:34px 36px 10px 0; border-bottom:none; } .sx-res div+div{ padding-left:36px; border-left:1px solid var(--line); } }
.sx-res b{ display:block; font-family:var(--serif); font-weight:400; font-size:clamp(48px,6vw,76px); line-height:1.05; color:var(--gold-deep); } .sx-res p{ color:var(--ink-soft); font-size:16px; margin-top:10px; }
.sx-two{ display:grid; gap:var(--sp-h); align-items:center; } @media(min-width:960px){ .sx-two{ grid-template-columns:.8fr 1.2fr; gap:90px; } }
.sx-two .st-list{ margin-top:var(--sp-h); }
.sx-cols{ margin-top:var(--sp-h); } .sx-cols h3{ font-size:24px; } .sx-cols ul{ list-style:none; display:flex; flex-wrap:wrap; gap:20px 34px; margin:var(--sp-t) 0 0; padding:0; } .sx-cols li{ width:92px; text-align:center; font-size:13.5px; color:var(--ink-soft); } .sx-cols svg{ width:76px; display:block; margin:0 auto 8px; }
@media(max-width:759px){ .sx-eye{ padding:20px; } }
@media(max-width:599px){ .sx-cols ul{ gap:16px 10px; } .sx-cols li{ width:30%; } }
</style>"""

STX["sr"]["faq_add"] = [("Za koju decu su Stellest stakla?", "Za decu kojoj je kratkovidost tek otkrivena i za decu kod koje već napreduje. Izrađuju se do −12,00 D i sa cilindrom do 4,00 D, zavisno od prečnika stakla. Materijal Airwear® 1.59 je otporan na udarce i štiti od 100% UV zraka.")]
STX["ru"]["faq_add"] = [("Каким детям подходят линзы Stellest?", "Детям с впервые выявленной миопией и тем, у кого она уже прогрессирует. Линзы делают до −12,00 D и с цилиндром до 4,00 D, в зависимости от диаметра. Материал Airwear® 1.59 ударопрочный и блокирует 100% УФ.")]

STX["sr"]["eyes"] = [
 ("stellest-korekcija.webp","a","Korekcija","Slika na mrežnjači: oštar vid","Centralna zona ima dioptriju deteta i fokusira svetlo tačno na mrežnjaču. Dete vidi jasno kao sa običnim naočarama."),
 ("stellest-kontrola.webp","b","Kontrola","Volumen signala","Oko centra je 1021 mikrosočivo u 11 prstenova (H.A.L.T. tehnologija). Ona stvaraju signal ispred mrežnjače koji usporava izduživanje oka, a time i rast kratkovidosti.")]
STX["ru"]["eyes"] = [
 ("stellest-korekcija.webp","a","Коррекция","Фокус на сетчатке: чёткое зрение","Центральная зона с диоптриями ребёнка фокусирует свет точно на сетчатке. Ребёнок видит так же чётко, как в обычных очках."),
 ("stellest-kontrola.webp","b","Контроль","Объём сигнала","Вокруг центра 1021 микролинза в 11 кольцах (технология H.A.L.T.). Они создают сигнал перед сетчаткой, который замедляет удлинение глаза, а значит, и рост миопии.")]

BJO = "Bao J. et al. Br J Ophthalmol. 2021. doi:10.1136/bjophthalmol-2020-318367."
STX["hu"] = dict(
  risk="−8,00 D rövidlátásnál a látáskárosodás kockázata 10-szer nagyobb, mint −4,00 D-nél.³",
  ch_h="Minél korábban kezdődik, annál nagyobbra nő", ch_a="7 évesen kezdődött", ch_b="11 évesen kezdődött", ch_x="a gyermek életkora",
  ch_alt="Grafikon: a 7 évesen −1,00 D-s rövidlátás 16 éves korra kb. −6,00 D-t ér el, a 11 évesen kezdődő kb. −3,00 D-t",
  ch_note="Átlagos lefolyás myopia-kontroll nélkül.⁴ Minden gyermeknél más lehet.",
  res_k="Eredmények", res_h="Mit mutatott a <em>vizsgálat</em>",
  res=[("67%","átlagosan ennyivel lassabban romlik a rövidlátás, 2 év alatt.¹"),("10-ből 9","gyermeknél az első év után a szem ugyanúgy vagy lassabban nőtt, mint a nem rövidlátó gyerekeknél.²"),("7 nap","legfeljebb ennyi kellett a gyerekeknek a teljes megszokáshoz.²")],
  col_h="Napszemüveg-színek, 3. kategória", cols=["Barna","Szürke","Szürke-lila","Kék-lila","Lila"],
  col_note="A színezett Stellest lencsék −6,00 D-ig, 4,00 D cilinderig készülnek.",
  n2="² Kétéves klinikai vizsgálat: 54 rövidlátó gyermek Stellest lencsével és 50 hagyományos lencsével. Az eredmények 32 gyermek adatain alapulnak, akik a Stellest lencsét minden nap legalább 12 órát viselték. " + BJO + " Az Essilor® és a Stellest® az Essilor International védjegyei.",
  n3=STX["sr"]["n3"], n4=STX["sr"]["n4"],
  faq_add=[("Mely gyerekeknek való a Stellest lencse?", "Azoknak, akiknél most állapították meg a rövidlátást, és azoknak is, akiknél már romlik. −12,00 D-ig és 4,00 D cilinderig készül, a lencse átmérőjétől függően. Az Airwear® 1.59 anyag ütésálló, és 100%-ban véd az UV-sugárzástól.")],
  eyes=[("stellest-korekcija.webp","a","Korrekció","Kép a retinán: éles látás","A központi zóna a gyermek dioptriájával pontosan a retinára fókuszálja a fényt. A gyermek ugyanolyan élesen lát, mint hagyományos szemüveggel."),
   ("stellest-kontrola.webp","b","Kontroll","Jeltér","A központ körül 1021 mikrolencse van 11 gyűrűben (H.A.L.T. technológia). A retina előtt jelet hoznak létre, amely lassítja a szemgolyó megnyúlását, és így a rövidlátás romlását.")])
STX["en"] = dict(
  risk="At −8.00 D of myopia the risk of visual impairment is 10 times higher than at −4.00 D.³",
  ch_h="The earlier it starts, the higher it gets", ch_a="started at age 7", ch_b="started at age 11", ch_x="child's age",
  ch_alt="Chart: myopia of −1.00 D at age 7 reaches about −6.00 D by age 16, while myopia starting at age 11 reaches about −3.00 D",
  ch_note="Average course without myopia control.⁴ Every child may differ.",
  res_k="Results", res_h="What the <em>study</em> showed",
  res=[("67%","slower myopia progression on average, over 2 years.¹"),("9 in 10","children: after the first year, eye growth was similar to or slower than in children without myopia.²"),("7 days","at most is what children needed to adapt fully.²")],
  col_h="Sun colours, category 3", cols=["Brown","Grey","Grey-violet","Blue-violet","Violet"],
  col_note="Tinted Stellest lenses are made up to −6.00 D, with cylinder up to 4.00 D.",
  n2="² Two-year clinical trial: 54 myopic children wearing Stellest lenses and 50 wearing single-vision lenses. Results are based on 32 children who wore Stellest at least 12 hours a day, every day. " + BJO + " Essilor® and Stellest® are trademarks of Essilor International.",
  n3=STX["sr"]["n3"], n4=STX["sr"]["n4"],
  faq_add=[("Which children are Stellest lenses for?", "Children newly diagnosed with myopia and those whose myopia is already progressing. They are made up to −12.00 D, with cylinder up to 4.00 D, depending on lens diameter. The Airwear® 1.59 material is impact-resistant and blocks 100% of UV rays.")],
  eyes=[("stellest-korekcija.webp","a","Correction","Image on the retina: sharp vision","The central zone carries the child's prescription and focuses light exactly on the retina. Children see as clearly as with ordinary glasses."),
   ("stellest-kontrola.webp","b","Control","Volume of signal","Around the centre are 1,021 lenslets in 11 rings (H.A.L.T. technology). They create a signal in front of the retina that slows eye elongation, and with it myopia progression.")])
