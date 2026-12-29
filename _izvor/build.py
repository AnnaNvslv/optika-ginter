# Сборка сайта: python3 build.py  -> папка OUT (4 языка + img + sitemap)
import json, os, re, shutil, unicodedata, urllib.parse, urllib.request, html as H
from content import *
from catalog_content import CAT, PRIV, VALUE_DICT
from kontaktna_content import KS, KS_LENSES, KS_SLUG, KS_DRAFT, KS_PREVIEW, E404, sph_values
from stellest_content import ST, st_prices, ST_PRICE
from stellest_extra import STX, chart as sx_chart, colors as sx_colors, CSS as SX_CSS
from varilux_content import VX, vx_prices
from info_content import INFO, INFO_SLUGS
from frames_seo_content import FS, BRAND_NAME, plural
from promo_content import BRAND_BANNERS, SALE_BANNERS, SLIDE_ORDER, PROMO, TELEGRAM, RX_SLUG
from draft_content import *

DOMAIN = "https://optikaginter.rs"
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(BASE)  # корень репозитория
IMG_V = "9"  # менять при замене фото, чтобы браузер не брал старые
ASSET_V = "54"  # менять при изменении base.css или логотипов (папка assets/)
LANGS = ["sr", "hu", "en", "ru"]
PATH = {"sr": "/", "hu": "/hu/", "en": "/en/", "ru": "/ru/"}
ROOT = {"sr": "", "hu": "../", "en": "../", "ru": "../"}
LOCALE = {"sr": "sr_RS", "hu": "hu_HU", "en": "en_US", "ru": "ru_RU"}
ALT = {
    "sr": ("Enterijer Optike Ginter na Trgu Republike u Novom Sadu", "fotografija"),
    "hu": ("Az Optika Ginter üzletbelseje Újvidéken", "fotó"),
    "en": ("Inside Optika Ginter on Trg Republike, Novi Sad", "photo"),
    "ru": ("Интерьер Optika Ginter на площади Республики в Нови-Саде", "фото"),
}

P = json.load(open(f"{BASE}/paths.json"))
def ar(vb):
    _, _, w, h = map(float, vb.split()); return f"{w:.2f}/{h:.2f}"
STYLE = open(f"{BASE}/base.css", encoding="utf-8").read()
# Cloudflare Web Analytics. Uređaji vlasnika se ne broje: jednom otvoriti sajt sa ?interno
# (pamti se u localStorage tog pregledača); ?javno vraća brojanje.
CF_BEACON = """<script>(function(){var k='ginter_interno',q=location.search,s;try{if(/[?&]interno(=|&|$)/.test(q)){localStorage.setItem(k,'1');s=1;}if(/[?&]javno(=|&|$)/.test(q)){localStorage.removeItem(k);s=2;}if(s){history.replaceState(null,'',location.pathname+location.hash);addEventListener('DOMContentLoaded',function(){var n=document.createElement('div');n.textContent=s===1?'Ovaj uređaj se ne broji u statistici sajta':'Ovaj uređaj se ponovo broji u statistici';n.style.cssText='position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:9999;background:#12100D;color:#D2B47E;border:1px solid #B08A52;padding:12px 20px;font:14px Cabin,sans-serif';document.body.appendChild(n);setTimeout(function(){n.remove();},5000);});}if(localStorage.getItem(k))return;}catch(e){}var c=document.createElement('script');c.defer=true;c.src='https://static.cloudflareinsights.com/beacon.min.js';c.setAttribute('data-cf-beacon','{"token": "563f56fe2dbb4471ab8735436126e813"}');document.head.appendChild(c);var ck='ginter_kolacici',v=null;try{if(/[?&]kolacici(=|&|$)/.test(q)){localStorage.removeItem(ck);history.replaceState(null,'',location.pathname+location.hash);}v=localStorage.getItem(ck);}catch(e){}function cl(){(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src='https://www.clarity.ms/tag/'+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,'clarity','script','zuzodvkke1');}if(v==='da'){cl();return;}if(v==='ne')return;addEventListener('DOMContentLoaded',function(){var T={sr:['Koristimo kolačiće Microsoft Clarity da vidimo kako se sajt koristi i da ga poboljšamo. Unosi u forme se ne snimaju.','Prihvatam','Odbijam','Više','/privatnost/'],hu:['A Microsoft Clarity sütijeit használjuk, hogy lássuk, hogyan használják az oldalt, és javíthassuk. Az űrlapokba írt adatokat nem rögzítjük.','Elfogadom','Elutasítom','Bővebben','/hu/privatnost/'],en:['We use Microsoft Clarity cookies to see how the site is used and to improve it. Text typed into forms is not recorded.','Accept','Decline','More','/en/privatnost/'],ru:['Мы используем cookie Microsoft Clarity, чтобы видеть, как пользуются сайтом, и улучшать его. Введённое в формы не записывается.','Принять','Отклонить','Подробнее','/ru/privatnost/']},t=T[(document.documentElement.lang||'sr').slice(0,2)]||T.sr,d=document.createElement('div'),p=document.createElement('p'),a=document.createElement('a'),w=document.createElement('div');d.setAttribute('role','dialog');d.setAttribute('aria-label','Cookies');d.style.cssText='position:fixed;left:16px;right:16px;bottom:16px;margin:0 auto;max-width:560px;z-index:9998;background:#12100D;color:#F8F5EF;border:1px solid #B08A52;padding:18px 20px;font:14px/1.55 Cabin,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.25)';p.style.margin='0 0 14px';p.textContent=t[0]+' ';a.href=t[4];a.textContent=t[3];a.style.cssText='color:#D2B47E;text-decoration:underline';p.appendChild(a);w.style.cssText='display:flex;gap:10px;flex-wrap:wrap';function b(x,y,z){var e=document.createElement('button');e.type='button';e.textContent=x;e.style.cssText='flex:1 1 140px;padding:11px 16px;font:600 14px Cabin,sans-serif;cursor:pointer;border:1px solid #B08A52;'+(z?'background:#B08A52;color:#12100D':'background:transparent;color:#D2B47E');e.onclick=function(){try{localStorage.setItem(ck,y);}catch(e){}d.remove();if(y==='da')cl();};w.appendChild(e);}b(t[1],'da',1);b(t[2],'ne',0);d.appendChild(p);d.appendChild(w);document.body.appendChild(d);});})();</script>"""
TPL = open(f"{BASE}/page.html", encoding="utf-8").read()
SUB_TPL = open(f"{BASE}/sub.html", encoding="utf-8").read()
CAT_CSS = open(f"{BASE}/catalog.css", encoding="utf-8").read()
CAT_JS = open(f"{BASE}/catalog.js", encoding="utf-8").read()
# Katalog čita javne okvire iz Ginter CRM (Supabase, samo objavljeni modeli — RLS),
# a rezervaciju šalje Edge funkciji reserve-frame (sajt nema pristup bazi).
SUPA_URL = "https://flxewreibnkyfoccfjtg.supabase.co"
SUPA_KEY = "sb_publishable_GtVx_U91nCREZ-fq4yfLLw_NLsvQYGQ"
SUB_PAGES = ["okviri", "privatnost", "stellest", "progresivne-naocare", KS_SLUG, KS_PREVIEW, RX_SLUG] + INFO_SLUGS
HIDDEN = {KS_PREVIEW}  # noindex, bez sitemap-a i linkova
CL_BRANDS = {"Alcon", "Bausch + Lomb", "Johnson & Johnson", "CooperVision"}  # pločice → /kontaktna-sociva/
fav = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{P["logo-og"]["vb"]}"><path d="{P["logo-og"]["d"]}"/></svg>'
# Zajednički fajlovi (assets/): stil, logotipi i favicon se učitavaju jednom i keširaju,
# umesto da se ugrađuju u svaku stranicu.
SPRITE = '<svg xmlns="http://www.w3.org/2000/svg">' + "".join(
    f'<symbol id="{sid}" viewBox="{P[n]["vb"]}"><path d="{P[n]["d"]}"/></symbol>'
    for sid, n in [("lg-full", "logo-full"), ("lg-og", "logo-og"), ("lg-hz", "logo-horizontal")]) + "</svg>"
SITE_CSS = re.sub(r"^\s*<style>\s*|\s*</style>\s*$", "", STYLE)

def services(d, extra=(), ks_link="", ks_more=""):
    out = []
    items = list(d["services"])
    if ks_link:
        t0, p0, x0 = items[3]; items[3] = (t0, p0, f'{x0} <a class="link-gold" href="{ks_link}">{ks_more} →</a>')
    items[3:3] = list(extra[1:]); items[6:6] = list(extra[:1])
    for i, (t, price, txt) in enumerate(items):
        op = " open" if i == 0 else ""
        pr = f'<span class="acc-price">{price}</span>' if price else ""
        out.append(f'      <div class="acc-item{op}"><button class="acc-btn" aria-expanded="{"true" if op else "false"}"><h3 class="acc-title">{t}</h3>{pr}<span class="acc-icon"></span></button>\n        <div class="acc-panel"><div class="acc-panel-in">{txt}</div></div></div>')
    return "\n".join(out)

def faq(d):
    return "\n".join(
        f'      <div class="acc-item"><button class="acc-btn" aria-expanded="false"><h3 class="acc-title">{q}</h3><span class="acc-icon"></span></button>\n        <div class="acc-panel"><div class="acc-panel-in">{a}</div></div></div>'
        for q, a in d["faq"])

def why(d):
    return "\n".join(f'      <div class="why-item"><span class="why-mark"></span><h3>{t}</h3><p>{p}</p></div>' for t, p in d["why"])

def team(d, root, photo_word):
    out = []
    for key, name, role, txt in d["team"]:
        if os.path.exists(f"{OUT}/img/{key}-600.webp"):
            media = f'<div class="ph photo"><div class="ph-inner"><img src="{root}img/{key}-600.webp" srcset="{root}img/{key}-600.webp 600w, {root}img/{key}-1000.webp 1000w" sizes="(min-width:760px) 33vw, 100vw" alt="{name} — Optika Ginter" loading="lazy" style="object-position:50% 25%"></div><div class="ph-corners"><i></i></div></div>'
        else:
            media = f'<div class="ph"><div class="ph-inner"></div><div class="ph-corners"><i></i></div><span class="ph-label">{d["ph_photo"]}</span></div>'
        tg = (f'<a class="link-gold member-tg" href="{TELEGRAM}" target="_blank" rel="noopener">{d["team_tg"]} · @AnnaNvslv <span aria-hidden="true">→</span></a>'
              if key == "anna" else "")
        out.append(f'      <article class="member reveal">{media}<h3>{name}</h3><div class="owner-role">{role}</div><p>{txt}</p>{tg}</article>')
    return "\n".join(out)

def schema(lang, d):
    return json.dumps({
        "@context": "https://schema.org", "@type": "Optician",
        "name": "Optika Ginter", "url": DOMAIN + PATH[lang], "image": DOMAIN + "/img/og-image.jpg",
        "logo": DOMAIN + "/img/og-image.jpg",
        "telephone": PHONE_TEL, "email": EMAIL, "foundingDate": "2019", "priceRange": "RSD",
        "description": d["desc"],
        "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "addressLocality": "Novi Sad", "postalCode": "21000", "addressCountry": "RS"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "20:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "14:00"}],
        "paymentAccepted": "Cash, Credit Card", "currenciesAccepted": "RSD",
        "knowsLanguage": ["sr", "hu", "en", "ru"],
        "brand": [{"@type": "Brand", "name": b} for b in FRAMES],
        "sameAs": [INSTAGRAM], "hasMap": "https://www.google.com/maps/search/?api=1&query=Optika+Ginter+Trg+Republike+25+Novi+Sad",
    }, ensure_ascii=False)

def site_schema():
    """Ime sajta za Google rezultate («Optika Ginter» umesto adrese) — samo na početnoj strani domena."""
    return ('</script>\n<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "Optika Ginter",
            "alternateName": ["Ginter optika", "optikaginter.rs"], "url": DOMAIN + "/"}, ensure_ascii=False))

def faq_schema(d):
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}, ensure_ascii=False)

def head_seo(lang, d):
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{PATH[l]}">' for l in LANGS)
    return f"""<link rel="canonical" href="{DOMAIN}{PATH[lang]}">
{alts}
<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Optika Ginter">
<meta property="og:title" content="{H.escape(d['title'])}">
<meta property="og:description" content="{H.escape(d['desc'])}">
<meta property="og:url" content="{DOMAIN}{PATH[lang]}">
<meta property="og:image" content="{DOMAIN}/img/og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#12100D">"""

def lang_switch(lang, root, slug=""):
    sw = "".join(f'<a href="{(root + PATH[l].lstrip("/") + (slug + "/" if slug else "")) or "./"}" hreflang="{l}" lang="{l}"' + (' class="active" aria-current="page"' if l == lang else "") + f">{l.upper()}</a>" for l in LANGS)
    return f'<nav class="lang" aria-label="Language">{sw}</nav>'

# Meni «Usluge» — padajući na desktopu, podstavke u mobilnom meniju
SVC_KS = {"sr": "porudžbina sočiva", "hu": "lencserendelés", "en": "ordering", "ru": "заказ линз"}
SVC_VX = {"sr": "progresivna stakla", "hu": "progresszív lencsék", "en": "progressive lenses", "ru": "прогрессивные линзы"}
SVC_ST = {"sr": "kontrola miopije kod dece", "hu": "myopia-kontroll gyerekeknek", "en": "myopia control for children", "ru": "контроль миопии у детей"}
# Redosled (Ana, 18.12.2026): izrada, cena stakala, progresivne, dečije, Stellest, sunčane; kontaktna sočiva na kraju
SVC_SUB = {l: [("MAKE_URL", INFO["izrada-naocara"][l]["nav"], INFO["izrada-naocara"][l]["nav_sub"]),
               ("RX_URL", PROMO[l]["rx_nav"], PROMO[l]["rx_sub"]),
               ("VX_URL", "Varilux", SVC_VX[l]),
               ("KIDS_URL", INFO["decije-naocare"][l]["nav"], INFO["decije-naocare"][l]["nav_sub"]),
               ("STELLEST_URL", "Stellest", SVC_ST[l]),
               ("SUN_URL", INFO["suncane-naocare-sa-dioptrijom"][l]["nav"], INFO["suncane-naocare-sa-dioptrijom"][l]["nav_sub"]),
               ("KS_URL", None, SVC_KS[l])] for l in ("sr", "hu", "en", "ru")}
# ── NACRT: kraći FAQ ──
for _l in C: C[_l]["faq"] = C[_l]["faq"][:5]
for _l in ST: ST[_l]["faq"] = ST[_l]["faq"][:5]
for _l in VX: VX[_l]["faq"] = VX[_l]["faq"][:5]
for _l in KS: KS[_l]["faq"] = KS[_l]["faq"][:4]
for _s in INFO:
    for _l in INFO[_s]: INFO[_s][_l]["faq"] = INFO[_s][_l]["faq"][:4]

PAGE_IMG = {"izrada-naocara": "p-izrada", "decije-naocare": "p-kids", "suncane-naocare-sa-dioptrijom": "p-sun", RX_SLUG: "p-recept"}
def hero_wrap(inner, slug, root, alt):
    k = PAGE_IMG.get(slug)
    if not k: return f'<section class="sub-top"><div class="wrap">{inner}</div></section>'
    img = f"{root}img/"
    return (f'<section class="sub-top st-top"><div class="wrap st-hero"><div>{inner}</div>'
            f'<div class="st-frame"><img src="{img}{k}-1200.webp" srcset="{img}{k}-800.webp 800w, {img}{k}-1200.webp 1200w" sizes="(min-width:960px) 50vw, 100vw" width="1200" height="900" alt="{H.escape(alt)}"></div></div></section>')

def lens_table(lang, first=(), last=(), note=True):
    rows = list(first) + LENS_ROWS[lang] + list(last)
    r = "".join(f'<div class="lp-r"><span>{a}</span><b>{b}</b></div>' for a, b in rows)
    n = f'<p class="lp-note">{LENS_NOTE[lang]}</p>' if note else ""
    return f'<div class="lp">{r}</div>{n}'

def svc_cards(lang, v):
    names = {k: (n, sub) for k, n, sub in SVC_SUB[lang]}
    out = []
    for key, price in SVC_CARDS[lang]:
        if key == "#contacts":
            href, name, sub = "#contacts", EYE_TEST[lang], ""
        else:
            href = v[key]; name, sub = names[key]; name = name or v["ks_nav"]
        out.append(f'<a class="sv-card" href="{href}"><span class="sv-n">{name}</span><span class="sv-s">{sub}</span>{f'<span class="sv-p">{price}</span>' if price else ''}<span class="sv-a" aria-hidden="true">→</span></a>')
    return "".join(out)

SVC_SLUG = {"KS_URL": KS_SLUG, "VX_URL": "progresivne-naocare", "STELLEST_URL": "stellest", "KIDS_URL": "decije-naocare", "SUN_URL": "suncane-naocare-sa-dioptrijom", "RX_URL": RX_SLUG, "MAKE_URL": "izrada-naocara"}

def svc_nav(lang, v, home, slug=""):
    items = [(v[k], name or v["ks_nav"], sub, SVC_SLUG[k] == slug) for k, name, sub in SVC_SUB[lang]]
    act = any(a for *_, a in items)
    cur = lambda a: ' class="active" aria-current="page"' if a else ""
    drop = "".join(f'<a href="{u}"{cur(a)}><span>{n}</span><small>{sb}</small></a>' for u, n, sb, a in items)
    v["NAV_SVC"] = (f'<div class="nav-drop"><a href="{home}#services" class="nav-drop-t{" active" if act else ""}" aria-haspopup="true">{v["nav_services"]}</a>'
                    f'<div class="nav-drop-p"><div class="nav-drop-in">{drop}</div></div></div>')
    v["NAV_SVC_M"] = (f'<li><a href="{home}#services">{v["nav_services"]}</a></li>'
                      + "".join(f'<li class="nav-sub"><a href="{u}">{n}<small>{sb}</small></a></li>' for u, n, sb, a in items))

def render(tpl, v):
    v.setdefault("CF_BEACON", CF_BEACON)
    out = tpl
    for _ in range(2):
        out = re.sub(r"\{\{(\w+)\}\}", lambda m: v.get(m.group(1), m.group(0)), out)
    out = re.sub(r"(img/[\w-]+\.(?:webp|jpg))", r"\1?v=" + IMG_V, out)
    missing = set(re.findall(r"\{\{(\w+)\}\}", out))
    assert not missing, missing
    return out

def asset_vars(root):
    a = f"{root}assets/"
    return {"STYLE": f'<link rel="stylesheet" href="{a}site.css?v={ASSET_V}">',
            "FAVICON": f"{a}favicon.svg?v={ASSET_V}", "SPRITE": f"{a}logos.svg?v={ASSET_V}",
            "SUB_CSS_LINK": f'<link rel="stylesheet" href="{a}catalog.css?v={ASSET_V}">'}

def base_vars(lang):
    d = {**C[lang], **CAT[lang]}
    v = {k: x for k, x in d.items() if isinstance(x, str)}
    v.update({"lang": lang, "FONT_CYR": "&family=Commissioner:wght@400;500;600" if lang == "ru" else "",
        "PHONE_DISPLAY": PHONE_DISPLAY, "PHONE_TEL": PHONE_TEL, "EMAIL": EMAIL, "INSTAGRAM": INSTAGRAM,
        "INSTAGRAM_HANDLE": INSTAGRAM_HANDLE, "ADDRESS": ADDRESS, "CITY": CITY, "PIB": PIB, "MB": MB,
        "ks_nav": KS[lang]["nav"], "home_rx": PROMO[lang]["hero_rx"], "team_tg": PROMO[lang]["team_tg"], "TELEGRAM": TELEGRAM,
        "f_make": INFO["izrada-naocara"][lang]["nav"], "f_rx": PROMO[lang]["rx_nav"], "f_kids": INFO["decije-naocare"][lang]["nav"]})
    d["team_tg"] = PROMO[lang]["team_tg"]
    for k, n in {"FULL": "logo-full", "OG": "logo-og", "HZ": "logo-horizontal"}.items():
        v["VB_" + k] = P[n]["vb"]; v["D_" + k] = P[n]["d"]; v["AR_" + k] = ar(P[n]["vb"])
    return d, v

BRAND_DIR = os.path.join(OUT, "img", "brands")
def brand_slug(b):
    return re.sub(r"[^a-z0-9]+", "-", b.lower()).strip("-")

def brand_tile(b, root, href=None):
    """Pločica brenda: logo iz img/brands/<slug>.svg|png|webp ako postoji, inače naziv.
    Sa href — link (okviri → katalog filtriran po brendu)."""
    slug = brand_slug(b); inner = H.escape(b); cls = "brand-tile"
    for ext in ("svg", "png", "webp"):
        if os.path.exists(os.path.join(BRAND_DIR, f"{slug}.{ext}")):
            inner = f'<img src="{root}img/brands/{slug}.{ext}?v={IMG_V}" alt="{H.escape(b)}" loading="lazy">'
            cls += f" has-logo bl-{slug}"; break
    if href:
        return f'<a class="{cls}" href="{href}">{inner}</a>'
    return f'<span class="{cls}">{inner}</span>'

def build(lang):
    d, v = base_vars(lang); root = ROOT[lang]
    v.update({
        **asset_vars(root), "ROOT": root, "HOME": "./", "FRAMES_URL": "okviri/", "PRIVACY_URL": "privatnost/",
        "HEAD_SEO": head_seo(lang, d), "SCHEMA": schema(lang, d) + (site_schema() if lang == "sr" else ""), "FAQ_SCHEMA": faq_schema(d),
        "LANG_SWITCH": lang_switch(lang, root),
        "SERVICES": services(d, [stellest_service(lang), vx_service(lang)], KS_SLUG + "/", KS[lang]["svc_more"]), "KS_URL": KS_SLUG + "/", "STELLEST_URL": "stellest/", "VX_URL": "progresivne-naocare/", "KIDS_URL": "decije-naocare/", "RX_URL": RX_SLUG + "/", "MAKE_URL": "izrada-naocara/", "SUN_URL": "suncane-naocare-sa-dioptrijom/", "FAQ": faq(d), "WHY": why(d), "TEAM": team(d, root, ALT[lang][1]),
        "FRAMES": "".join(brand_tile(b, root, f"okviri/{brand_slug(b)}/" if brand_slug(b) in BRAND_PAGES else "okviri/?brend=" + urllib.parse.quote(b)) for b in HOME_FRAMES),
        "LENSES": "".join(brand_tile(b, root, KS_SLUG + "/" if b in CL_BRANDS else None) for b in LENSES),
        "alt_salon": ALT[lang][0], "H1": d["title"].split(" | ")[0],
        "HERO_SLIDES": hero_slides(lang, root), "REVIEWS": reviews_block(lang)
    })
    svc_nav(lang, v, "")
    v["SVC_CARDS"] = svc_cards(lang, v)
    v["WHY_LIST"] = "".join(f'<li><b>{a}</b> — {b}</li>' for a, b in d["why"]); v["BRANDS_LBL"] = "{} <em>{}</em>".format(*BRANDS_LBL[lang].rsplit(" ", 1))
    return render(TPL, v)

def stellest_service(lang):
    t = ST[lang]
    return (t["svc_title"], t["svc_price"], f'{t["svc_text"]} <a class="link-gold" href="stellest/">{t["svc_more"]} →</a>')

def sub_seo(lang, slug, title, desc, img="og-image.jpg", img_url=None):
    url = lambda l: f"{DOMAIN}{PATH[l]}{slug}/"
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in LANGS)
    return f"""<link rel="canonical" href="{url(lang)}">
{alts}
<link rel="alternate" hreflang="x-default" href="{url('sr')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Optika Ginter">
<meta property="og:title" content="{H.escape(title)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{url(lang)}">
<meta property="og:image" content="{img_url or DOMAIN + "/img/" + img}">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta name="theme-color" content="#12100D">"""

ST_CSS = """<style>
.st-why .st-text p{ font-size:16px; }
.st-why-v{ display:grid; gap:22px; }
.st-why-stat{ background:var(--white); border-left:3px solid var(--gold); padding:20px 24px; }
.st-why-stat .st-num{ font-size:clamp(56px,7vw,84px); }
.st-why-stat .st-num-t{ font-size:15px; margin-top:6px; }
.lz{ display:flex; justify-content:center; }
.lz-lens{ width:min(380px,86vw); aspect-ratio:1/1.08; border-radius:48% 48% 46% 46%; border:2px solid var(--gold); overflow:hidden; display:grid; grid-template-rows:1.15fr 1fr .95fr; box-shadow:0 20px 50px rgba(18,16,13,.12); background:#fff; }
.lz-z{ display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; padding:10px 22px; gap:4px; }
.lz-z b{ font-family:var(--serif); font-weight:400; font-size:24px; color:var(--ink); }
.lz-z span{ font-size:13.5px; color:var(--ink-soft); }
.lz-0{ background:linear-gradient(180deg,#F8F5EF,#F3ECDF); }
.lz-1{ background:linear-gradient(180deg,#F0E6D2,#EADCC2); }
.lz-2{ background:linear-gradient(180deg,#E6D4B2,#DCC59C); }
.lp{ margin-top:var(--sp-h); border-top:1px solid var(--gold); max-width:820px; }
.lp-r{ display:flex; justify-content:space-between; align-items:baseline; gap:16px; padding:16px 0; border-bottom:1px solid var(--line); }
.lp-r span{ color:var(--ink-soft); font-size:15.5px; }
.lp-r b{ font-family:var(--serif); font-weight:400; font-size:21px; color:var(--ink); text-align:right; }
.link-in{ color:var(--gold-deep); border-bottom:1px solid var(--gold); }
.lp-note{ margin-top:14px; color:var(--ink-soft); font-size:14.5px; max-width:820px; }
@media(max-width:599px){ .lp-r{ flex-direction:column; gap:2px; padding:12px 0; } .lp-r b{ text-align:left; font-size:19px; } }
.st-hero{ display:grid; gap:var(--sp-h); align-items:center; }
@media(min-width:960px){ .st-hero{ grid-template-columns:1fr 1fr; gap:80px; } }
.st-hero .lead{ max-width:560px; }
.st-badge{ display:inline-block; margin-top:var(--sp-btn); padding:9px 18px; border:1px solid var(--gold); color:var(--gold-deep); font-size:12px; letter-spacing:.22em; text-transform:uppercase; font-weight:500; }
.st-btns{ display:flex; flex-wrap:wrap; gap:14px; margin-top:var(--sp-btn); }
@media(max-width:959px){ .st-btns.only-pc{ display:none; } }
.st-btns .btn.dark{ background:var(--black); color:var(--gold-light); border-color:var(--black); }
.st-btns .btn.dark::before{ background:var(--gold-light); }
.st-btns .btn.dark:hover{ color:var(--black); }
.st-frame{ position:relative; }
.st-frame::before{ content:''; position:absolute; inset:18px -18px -18px 18px; border:1px solid var(--gold); z-index:0; }
.st-frame img,.st-frame video{ position:relative; z-index:1; display:block; width:100%; height:auto; }
.st-text{ max-width:760px; }
.st-text p{ color:var(--ink-soft); font-size:17px; margin-top:var(--sp-t); }
.st-panel{ background:var(--panel); }
.st-stat{ display:grid; gap:var(--sp-h); align-items:center; }
@media(min-width:960px){ .st-stat{ grid-template-columns:.9fr 1.1fr; gap:90px; } }
.st-num{ font-family:var(--serif); font-size:clamp(84px,12vw,150px); line-height:1; color:var(--gold-deep); }
.st-num-t{ color:var(--ink-soft); font-size:17px; max-width:460px; margin-top:14px; }
.st-list{ list-style:none; margin-top:var(--sp-h); border-top:1px solid var(--gold); }
.st-list li{ position:relative; padding:var(--sp-row) 0; border-bottom:1px solid var(--line); color:var(--ink-soft); }
.st-list li b{ display:block; font-family:var(--serif); font-weight:400; font-size:24px; color:var(--ink); margin-bottom:4px; }
.st-price{ margin-top:var(--sp-h); border-top:1px solid var(--gold); }
.st-prow{ display:grid; gap:14px 40px; padding:var(--sp-row) 0; border-bottom:1px solid var(--line); }
@media(min-width:900px){ .st-prow{ grid-template-columns:1.3fr 1fr 1fr; align-items:baseline; } }
.st-prow h3{ font-size:28px; }
.st-prow p{ color:var(--ink-faint); font-size:14px; margin-top:6px; }
.st-pl{ display:block; font-size:11px; letter-spacing:.2em; text-transform:uppercase; color:var(--ink-faint); margin-bottom:4px; }
.st-old{ font-family:var(--serif); font-size:24px; color:var(--ink-faint); text-decoration:line-through; text-decoration-thickness:1px; }
.st-new{ font-family:var(--serif); font-size:34px; color:var(--gold-deep); line-height:1.1; }
.st-pair{ display:block; color:var(--ink-soft); font-size:14px; margin-top:4px; }
.st-note{ color:var(--ink-faint); font-size:14px; margin-top:var(--sp-t); max-width:760px; }
.st-h2{ margin-top:var(--sp-sub); }
.st-tips{ display:grid; gap:0; margin-top:var(--sp-h); border-top:1px solid var(--gold); }
@media(min-width:760px){ .st-tips{ grid-template-columns:repeat(2,1fr); } }
@media(min-width:1100px){ .st-tips{ grid-template-columns:repeat(4,1fr); } }
.st-tip{ padding:var(--sp-row) 28px var(--sp-row) 0; border-bottom:1px solid var(--line); }
.st-tip .why-mark{ width:40px; height:1px; background:var(--gold); margin-bottom:22px; }
.st-tip h3{ font-size:24px; margin-bottom:10px; }
.st-tip p{ color:var(--ink-soft); font-size:15px; }
.st-video{ max-width:980px; margin:var(--sp-h) auto 18px; }
.st-faq .accordion{ margin-top:var(--sp-h); }
.st-faq .acc-title{ font-size:clamp(20px,2.4vw,28px); }
.st-cta{ background:var(--black); color:var(--white); text-align:center; }
.st-cta .h-sec em{ color:var(--gold-light); }
.st-cta p{ color:rgba(255,255,255,.75); max-width:620px; margin:var(--sp-t) auto 0; }
.st-cta .st-btns{ justify-content:center; }
.st-cta .btn{ color:var(--gold-light); }
.st-cta .btn::before{ background:var(--gold-light); }
.st-cta .btn:hover{ color:var(--black); }
.st-notes{ padding:var(--sp-sec) 0; }
.st-notes p{ font-size:12px; color:var(--ink-faint); max-width:900px; margin-top:8px; line-height:1.6; }
.why .why-mark.dash{ width:40px; height:1px; background:var(--gold-light); }
@media(max-width:759px){ .st-frame{ margin:0 18px 18px 0; } .st-video.st-frame{ margin-top:var(--sp-h); } .why-item{ padding:var(--sp-row) 0; } }
</style>"""

ST_JS = """<script>
document.querySelectorAll('.accordion').forEach(acc=>{
  acc.querySelectorAll('.acc-item').forEach(item=>{
    const btn=item.querySelector('.acc-btn'), panel=item.querySelector('.acc-panel');
    btn.addEventListener('click',()=>{
      const was=item.classList.contains('open');
      acc.querySelectorAll('.acc-item.open').forEach(o=>{ o.classList.remove('open'); o.querySelector('.acc-btn').setAttribute('aria-expanded','false'); o.querySelector('.acc-panel').style.maxHeight=0; });
      if(!was){ item.classList.add('open'); btn.setAttribute('aria-expanded','true'); panel.style.maxHeight=panel.scrollHeight+'px'; }
    });
  });
});
</script>"""

def stellest_schema(lang, t, pr):
    url = f"{DOMAIN}{PATH[lang]}stellest/"
    plain = lambda x: re.sub(r"<[^>]+>", "", x)
    prod = {"@context": "https://schema.org", "@type": "Product",
            "name": "Essilor Stellest", "brand": {"@type": "Brand", "name": "Essilor"},
            "description": plain(t["desc"]), "image": f"{DOMAIN}/img/og-stellest.jpg", "url": url,
            "offers": [{"@type": "Offer", "name": plain(name), "price": str(pr[k]["one_num"]), "priceCurrency": "RSD",
                        "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "RS", "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted"}, "availability": "https://schema.org/InStock", "url": url,
                        "seller": {"@type": "Optician", "name": "Optika Ginter", "url": DOMAIN + "/"}}
                       for k, name, _ in t["price_rows"]]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": DOMAIN + PATH[lang]},
        {"@type": "ListItem", "position": 2, "name": "Stellest", "item": url}]}
    return "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in (prod, faq, crumbs))

def stellest_page(lang, d, v, root):
    t = ST[lang]; x = STX[lang]; t = dict(t, faq=x["faq_add"] + t["faq"]); pr = st_prices(lang); img = root + "img/"
    tel = f"tel:{PHONE_TEL}"
    btns = (f'<div class="st-btns only-pc"><a href="{tel}" class="btn dark"><span>{t["btn_call"]}<span class="hide-sm"> · {PHONE_DISPLAY}</span></span></a>'
            f'<a href="../okviri/" class="btn"><span>{t["btn_frames"]}</span></a></div>')
    li = lambda items: "".join(f"<li><b>{a}</b>{b}</li>" if isinstance(items[0], tuple) else f"<li>{a}</li>"
                               for a, b in (items if isinstance(items[0], tuple) else [(x, "") for x in items]))
    rows = "".join(f"""<div class="st-prow"><div><h3>{name}</h3><p>{sub}</p></div>
  <div><span class="st-pl">{t['price_base']}</span><span class="st-old">{pr[k]['base']} RSD</span> <span class="st-pair">{t['price_per']}</span></div>
  <div><span class="st-pl">{t['price_ours']} · −10%</span><span class="st-new">{pr[k]['one']} RSD</span><span class="st-pair">{t['price_per']} · {pr[k]['pair']} RSD {t['price_pair']}</span></div></div>"""
                   for k, name, sub in t["price_rows"])
    how = "".join(f'<div class="why-item"><span class="why-mark dash"></span><h3>{a}</h3><p>{b}</p></div>' for a, b in t["how"])
    tips = "".join(f'<div class="st-tip"><span class="why-mark"></span><h3>{a}</h3><p>{b}</p></div>' for a, b in t["tips"])
    faq = "\n".join(f'<div class="acc-item"><button class="acc-btn" aria-expanded="false"><h3 class="acc-title">{q}</h3><span class="acc-icon"></span></button><div class="acc-panel"><div class="acc-panel-in">{a}</div></div></div>' for q, a in t["faq"])
    body = f"""<section class="sub-top st-top"><div class="wrap st-hero">
  <div>
    <span class="kicker">{t['kicker']}</span>
    <h1 class="h-sec">{t['h1']}</h1>
    <p class="lead">{t['lead']}</p>
    {btns}
  </div>
  <div class="st-frame"><img src="{img}stellest-hero-1200.webp" srcset="{img}stellest-hero-800.webp 800w, {img}stellest-hero-1200.webp 1200w" sizes="(min-width:960px) 50vw, 100vw" width="1200" height="630" alt="{t['img_alt']}"></div>
</div></section>
<section class="st-panel"><div class="wrap st-stat st-why">
  <div class="st-text">
    <h2 class="h-sec">{t['why_h']}</h2>
    {''.join(f'<p>{p}</p>' for p in t['why_p'] + [x['risk']])}
  </div>
  <div class="sx-chart"><h3>{x['ch_h']}</h3>{sx_chart(x)}<p>{x['ch_note']}</p></div>
</div></section>
<section><div class="wrap">
  <span class="kicker">{t['how_kicker']}</span><h2 class="h-sec">{t['how_h']}</h2>
  <div class="sx-eyes">{''.join(f'<div class="sx-eye"><div class="sx-pic"><img src="{img}{f}" width="1048" height="890" alt="{h}: {lb}" loading="lazy"><span class="{c}">{lb}</span></div><h3>{h}</h3><p>{p}</p></div>' for f, c, h, lb, p in x['eyes'])}</div>
  <h2 class="h-sec sx-h2">{x['res_h']}</h2>
  <div class="sx-res">{''.join(f'<div><b>{n}</b><p>{p}</p></div>' for n, p in x['res'])}</div>
</div></section>
<section class="st-panel"><div class="wrap">
  <span class="kicker">{t['steps_kicker']}</span><h2 class="h-sec">{t['steps_h']}</h2>
  <ul class="st-list" style="max-width:900px">{li(t['steps'])}</ul>
  <div class="st-video st-frame"><video controls preload="none" playsinline poster="{img}stellest-poster.webp" width="1280" height="720" title="{t['video_title']}"><source src="{img}stellest-video.mp4" type="video/mp4"></video></div>
</div></section>
<section id="cena"><div class="wrap">
  <span class="kicker">{t['price_kicker']}</span><h2 class="h-sec">{t['price_h']}</h2>
  <div class="st-price">{rows}</div>
  <div class="sx-cols"><h3>{x['col_h']}</h3><ul>{sx_colors(x)}</ul><p class="st-note">{x['col_note']}</p></div>
  <p class="st-note">{t['price_note']}</p>
  <h2 class="h-sec sx-h2">{t['guar_h']}</h2>
  <p class="lead" style="max-width:760px">{t['guar_p']}</p>
</div></section>
<section class="st-panel"><div class="wrap sx-two">
  <div class="st-frame"><img src="{img}stellest-boy-900.webp" srcset="{img}stellest-boy-600.webp 600w, {img}stellest-boy-900.webp 900w" sizes="(min-width:960px) 40vw, 100vw" width="900" height="900" alt="{t['img2_alt']}" loading="lazy"></div>
  <div><span class="kicker">{t['tips_kicker']}</span><h2 class="h-sec">{t['tips_h']}</h2><ul class="st-list">{li(t['tips'][:3])}</ul></div>
</div></section>
<section class="st-faq"><div class="wrap" style="max-width:1000px">
  <span class="kicker">{t['faq_kicker']}</span><h2 class="h-sec">{t['faq_h']}</h2>
  <div class="accordion">{faq}</div>
</div></section>
<section class="st-cta"><div class="wrap">
  <h2 class="h-sec">{t['cta_h']}</h2><p>{t['cta_p']}</p>
  <div class="st-btns"><a href="{tel}" class="btn"><span>{t['btn_call']}<span class="hide-sm"> · {PHONE_DISPLAY}</span></span></a><a href="../okviri/" class="btn"><span>{t['btn_frames']}</span></a></div>
</div></section>
<div class="st-notes"><div class="wrap"><span class="kicker">{t['notes_h']}</span>{''.join(f'<p>{n}</p>' for n in [t['notes'][0], x['n2'], x['n3'], x['n4']])}</div></div>
{stellest_schema(lang, t, pr)}"""
    v.update({"SUB_TITLE": t["title"], "SUB_DESC": t["desc"], "BODY": body,
              "SUB_SCRIPT": ST_JS, "OG_IMG": "og-stellest.jpg",
              "SUB_CSS_LINK": ST_CSS + SX_CSS})

VX_FMT = {"sr": ("od {} RSD", "par od {} RSD"), "hu": ("{} RSD-tól", "pár {} RSD-tól"),
          "en": ("from {} RSD", "pair from {} RSD"), "ru": ("от {} RSD", "пара от {} RSD")}
VX_PER = {"sr": "po staklu", "hu": "lencsénként", "en": "per lens", "ru": "за линзу"}
VX_SLUG = "progresivne-naocare"

def vx_schema(lang, t, pr):
    url = f"{DOMAIN}{PATH[lang]}{VX_SLUG}/"
    plain = lambda x: re.sub(r"<[^>]+>", "", x)
    prods = [{"@context": "https://schema.org", "@type": "Product", "name": name,
              "brand": {"@type": "Brand", "name": "Varilux"}, "description": plain(txt), "url": url,
              "image": f"{DOMAIN}/img/og-varilux.jpg",
              "offers": {"@type": "Offer", "price": str(pr[k]["one_num"]), "priceCurrency": "RSD", "url": url,
                         "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "RS", "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted"}, "availability": "https://schema.org/InStock",
                         "seller": {"@type": "Optician", "name": "Optika Ginter", "url": DOMAIN + "/"}}}
             for k, name, _, txt in t["lines"]]
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": DOMAIN + PATH[lang]},
        {"@type": "ListItem", "position": 2, "name": "Varilux", "item": url}]}
    return "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in prods + [faq, crumbs])

def vx_service(lang):
    t = VX[lang]
    return (t["svc_title"], t["svc_price"], f'{t["svc_text"]} <a class="link-gold" href="{VX_SLUG}/">{t["svc_more"]} →</a>')

def vx_page(lang, d, v, root):
    t = VX[lang]; pr = vx_prices(lang); img = root + "img/"; tel = f"tel:{PHONE_TEL}"
    f1, f2 = VX_FMT[lang]
    btns = (f'<div class="st-btns"><a href="{tel}" class="btn dark"><span>{t["btn_call"]}<span class="hide-sm"> · {PHONE_DISPLAY}</span></span></a>'
            f'<a href="../okviri/" class="btn"><span>{t["btn_frames"]}</span></a></div>')
    li = lambda items: "".join(f"<li><b>{a}</b>{b}</li>" for a, b in items)
    rows = "".join(f"""<div class="st-prow{' vx-rec' if k in ('comfort','physio') else ''}"><div><span class="st-pl vx-tag">{tag}</span><h3>{name}</h3></div>
  <div><p class="vx-txt">{txt}</p></div>
  <div><span class="st-new">{f1.format(pr[k]['one'])}</span><span class="st-pair">{VX_PER[lang]} · {f2.format(pr[k]['pair'])}</span></div></div>"""
                   for k, name, tag, txt in t["lines"])
    zones = "".join(f'<div class="why-item"><span class="why-mark dash"></span><h3>{a}</h3><p>{b}</p></div>' for a, b in t["zones"])
    guar = "".join(f'<div class="st-tip"><span class="why-mark"></span><h3>{a}</h3><p>{b}</p></div>' for a, b in t["guar"])
    tips = "".join(f'<div class="st-tip"><span class="why-mark"></span><h3>{a}</h3><p>{b}</p></div>' for a, b in t["tips"])
    faq = "\n".join(f'<div class="acc-item"><button class="acc-btn" aria-expanded="false"><h3 class="acc-title">{q}</h3><span class="acc-icon"></span></button><div class="acc-panel"><div class="acc-panel-in">{a}</div></div></div>' for q, a in t["faq"])
    body = f"""<section class="sub-top st-top"><div class="wrap st-hero">
  <div>
    <span class="kicker">{t['kicker']}</span>
    <h1 class="h-sec">{t['h1']}</h1>
    <p class="lead">{t['lead']}</p>
    <span class="st-badge">{t['badge']}</span>
    {btns}
  </div>
  <div class="st-frame"><img src="{img}p-vx2-1020.webp" srcset="{img}p-vx2-800.webp 800w, {img}p-vx2-1020.webp 1020w" sizes="(min-width:960px) 50vw, 100vw" width="1020" height="765" alt="{t['img_alt']}"></div>
</div></section>
<section class="st-panel"><div class="wrap st-stat">
  <div class="st-text">
    <h2 class="h-sec">{t['what_h']}</h2>
    {''.join(f'<p>{p}</p>' for p in t['what_p'])}
  </div>
  <div class="lz" aria-hidden="true"><div class="lz-lens">{''.join(f'<div class="lz-z lz-{i}"><b>{a}</b><span>{b.split(":")[-1].strip()}</span></div>' for i, (a, b) in enumerate(t["zones"][:3]))}</div></div>
</div><div class="wrap vx-vid">
  <div class="st-frame"><video controls preload="none" playsinline poster="{img}varilux-poster-3.webp" width="1280" height="720" title="{t['video_title']}"><source src="{img}varilux-video-2.mp4" type="video/mp4"></video></div>
  <div><h3>{t['video_h']}</h3><p>{t['video_p']}</p></div>
</div></section>
<section id="cena"><div class="wrap">
  <span class="kicker">{t['lines_kicker']}</span><h2 class="h-sec">{t['lines_h']}</h2>
  <p class="lead" style="max-width:760px">{t['lines_lead']}</p>
  <div class="st-price">{rows}</div>
  <p class="st-note">{t['price_note']}</p>
</div></section>
<section class="st-panel"><div class="wrap">
  <span class="kicker">{t['steps_kicker']}</span><h2 class="h-sec">{t['steps_h']}</h2>
  <ul class="st-list" style="max-width:900px">{li(t['steps'])}</ul>
</div></section>
<section class="st-faq"><div class="wrap" style="max-width:1000px">
  <span class="kicker">{t['faq_kicker']}</span><h2 class="h-sec">{t['faq_h']}</h2>
  <div class="accordion">{faq}</div>
</div></section>
<section class="st-cta"><div class="wrap">
  <h2 class="h-sec">{t['cta_h']}</h2><p>{t['cta_p']}</p>
  <div class="st-btns"><a href="{tel}" class="btn"><span>{t['btn_call']}<span class="hide-sm"> · {PHONE_DISPLAY}</span></span></a><a href="../okviri/" class="btn"><span>{t['btn_frames']}</span></a></div>
</div></section>
<div class="st-notes"><div class="wrap"><span class="kicker">{t['notes_h']}</span>{''.join(f'<p>{n}</p>' for n in t['notes'])}</div></div>
{vx_schema(lang, t, pr)}"""
    css = ST_CSS.replace("</style>", """.vx-tag{ color:var(--gold-deep); }
.vx-vid{ margin-top:var(--sp-sub); display:grid; gap:calc(var(--sp-h) + 18px); align-items:center; }
.vx-vid h3{ font-size:clamp(26px,2.6vw,38px); line-height:1.15; }
.vx-vid p{ margin-top:var(--sp-t); color:var(--ink-soft); font-size:17px; }
@media(min-width:960px){ .vx-vid{ grid-template-columns:1.5fr 1fr; gap:72px; } }
.vx-txt{ color:var(--ink-soft) !important; font-size:15px !important; margin-top:0 !important; }
.vx-rec h3{ color:var(--ink); }
.vx-rec{ border-left:2px solid var(--gold); padding-left:20px; }
@media(min-width:900px){ .st-prow{ grid-template-columns:1fr 1.4fr .9fr; } }
@media(min-width:1100px){ .st-tips.vx-3{ grid-template-columns:repeat(3,1fr); } }
</style>""")
    v.update({"SUB_TITLE": t["title"], "SUB_DESC": t["desc"], "BODY": body,
              "SUB_SCRIPT": ST_JS, "OG_IMG": "og-varilux.jpg", "SUB_CSS_LINK": css})

KS_CSS = """<style>
.ks-draft{ background:var(--black); color:var(--gold-light); text-align:center; font-size:12px; letter-spacing:.18em; text-transform:uppercase; padding:10px 16px; margin-top:72px; }
.ks-grid{ display:grid; gap:0; margin-top:var(--sp-h); border-top:1px solid var(--gold); }
@media(min-width:700px){ .ks-grid{ grid-template-columns:repeat(2,1fr); column-gap:40px; } }
@media(min-width:1100px){ .ks-grid{ grid-template-columns:repeat(3,1fr); } }
.ks-card{ display:flex; flex-direction:column; padding:28px 0 30px; border-bottom:1px solid var(--line); }
.ks-brand{ font-size:11px; letter-spacing:.2em; text-transform:uppercase; color:var(--ink-faint); }
.ks-card h3{ font-size:26px; margin:6px 0 12px; }
.ks-tags{ display:flex; flex-wrap:wrap; gap:8px; margin-bottom:14px; }
.ks-tag{ font-size:11px; letter-spacing:.14em; text-transform:uppercase; border:1px solid var(--line); padding:5px 10px; color:var(--ink-soft); }
.ks-tag.t{ border-color:var(--gold); color:var(--gold-deep); }
.ks-card p{ color:var(--ink-soft); font-size:14px; }
.ks-foot{ display:flex; align-items:baseline; justify-content:space-between; gap:16px; margin-top:auto; padding-top:18px; }
.ks-price{ font-family:var(--serif); font-size:26px; color:var(--gold-deep); }
.ks-price small{ display:block; font-family:var(--sans); font-size:12px; color:var(--ink-faint); }
.ks-price.tbd{ font-size:18px; color:var(--ink-faint); }
.ks-pick{ background:none; border:0; border-bottom:1px solid var(--gold); color:var(--gold-deep); font-family:var(--sans); font-size:12px; letter-spacing:.2em; text-transform:uppercase; font-weight:600; padding:4px 0; cursor:pointer; }
.ks-pick:hover{ color:var(--ink); border-color:var(--ink); }
.ks-order{ display:grid; gap:48px; }
@media(min-width:1000px){ .ks-order{ grid-template-columns:1.4fr 1fr; gap:72px; align-items:start; } }
.ks-form{ margin-top:0; padding:28px; background:var(--bg); }
.ks-form select,.ks-form input[type=email],.ks-form textarea{ width:100%; height:44px; border:1px solid var(--line); background-color:var(--white); border-radius:0; padding:0 12px; font-family:var(--sans); font-size:16px; color:var(--ink); }
.ks-form select{ -webkit-appearance:none; appearance:none; padding-right:30px;
  background:var(--white) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' viewBox='0 0 10 6'%3E%3Cpath d='M1 1l4 4 4-4' fill='none' stroke='%23554F44' stroke-width='1.2'/%3E%3C/svg%3E") no-repeat right 12px center; }
.ks-form textarea{ height:96px; padding:10px 12px; resize:vertical; }
.ks-form select:focus,.ks-form textarea:focus,.ks-form input:focus{ outline:none; border-color:var(--gold); }
.ks-form select:disabled{ opacity:.4; }
.ks-hint{ font-size:13px; color:var(--ink-faint); margin:-4px 0 16px; }
.ks-eye{ border:0; border-top:1px solid var(--gold); padding:14px 0 4px; margin:0 0 8px; min-width:0; }
.ks-eye legend{ font-family:var(--serif); font-size:22px; color:var(--ink); padding:0 0 8px; }
.ks-eye.is-off legend{ color:var(--ink-faint); }
.ks-params{ display:grid; gap:10px; grid-template-columns:repeat(3,minmax(0,1fr)); }
.ks-form:not(.is-toric) .ks-t{ display:none; }
@media(min-width:600px){ .ks-form.is-toric .ks-params{ grid-template-columns:repeat(5,minmax(0,1fr)); } }
@media(max-width:599px){ .ks-form{ padding:20px 16px; } .ks-form .rrow{ grid-template-columns:1fr; gap:0; } }
.ks-toric{ border-left:2px solid var(--gold); padding:10px 14px; background:var(--white); font-size:14px; color:var(--ink); margin:6px 0 18px; }
.ks-terms{ border-top:1px solid var(--gold); }
.ks-term{ padding:var(--sp-row) 0; border-bottom:1px solid var(--line); }
.ks-term .why-mark{ display:block; width:40px; height:1px; background:var(--gold); margin-bottom:16px; }
.ks-term h3{ font-size:24px; margin-bottom:6px; }
.ks-term p{ color:var(--ink-soft); font-size:15px; }
.ks-steps{ list-style:none; margin:var(--sp-h) 0 0; padding:0; display:grid; gap:0; position:relative; }
.ks-step{ position:relative; padding:0 0 34px 40px; }
.ks-step::before{ content:''; position:absolute; left:6px; top:14px; bottom:-14px; width:1px; background:var(--gold); }
.ks-step:last-child::before{ display:none; }
.ks-dot{ position:absolute; left:0; top:7px; width:13px; height:13px; border:1px solid var(--gold); background:var(--panel); transform:rotate(45deg); }
.ks-step:last-child .ks-dot{ background:var(--gold); }
.ks-step h3{ font-size:26px; margin-bottom:8px; }
.ks-step p{ color:var(--ink-soft); font-size:15px; max-width:420px; }
@media(min-width:900px){
  .ks-steps:not(.ks-steps-v){ grid-template-columns:repeat(4,1fr); column-gap:36px; }
  .ks-steps:not(.ks-steps-v) .ks-step{ padding:34px 0 0; }
  .ks-steps:not(.ks-steps-v) .ks-step::before{ left:14px; right:-36px; top:6px; bottom:auto; width:auto; height:1px; }
  .ks-steps:not(.ks-steps-v) .ks-dot{ top:0; }
}
.ks-pay-k{ margin:var(--sp-sub) 0 var(--sp-t); }
.ks-pays{ display:grid; gap:16px; }
@media(min-width:760px){ .ks-pays{ grid-template-columns:1fr 1fr; } .ks-steps-v ~ .ks-pays{ grid-template-columns:1fr; } }
.ks-pay{ background:var(--bg); border:1px solid var(--line); padding:26px 28px; }
.ks-pay.is-alt{ border-color:var(--gold); }
.ks-pay h3{ font-size:24px; margin-bottom:8px; }
.ks-pay p{ color:var(--ink-soft); font-size:15px; }
.ks-pay-note{ color:var(--ink-faint); font-size:14px; margin-top:var(--sp-t); max-width:760px; }
@media(min-width:1100px){ .st-tips.vx-3{ grid-template-columns:repeat(3,1fr); } }
.ks-soon{ background:var(--black); color:var(--white); }
.ks-soon .kicker{ color:var(--gold-light); }
.ks-soon .h-sec em{ color:var(--gold-light); }
.ks-soon p{ color:rgba(255,255,255,.75); max-width:640px; margin-top:var(--sp-t); font-size:17px; }
.ks-soon .btn{ color:var(--gold-light); border-color:var(--gold-light); }
.ks-soon .btn::before{ background:var(--gold-light); }
.ks-soon .btn:hover{ color:var(--black); }
</style>"""

def ks_price(n, lang):
    sep = {"sr": ".", "hu": " ", "en": ",", "ru": " "}[lang]
    return f"{n:,}".replace(",", sep) + " RSD"

def ks_schema(lang, t, slug):
    url = f"{DOMAIN}{PATH[lang]}{slug}/"
    plain = lambda x: re.sub(r"<[^>]+>", "", x)
    svc = {"@context": "https://schema.org", "@type": "Service", "name": plain(t["p_h1"]), "serviceType": "Contact lenses",
           "description": t["desc"], "url": url, "areaServed": {"@type": "City", "name": "Novi Sad"},
           "brand": [{"@type": "Brand", "name": b} for b in sorted(CL_BRANDS)],
           "provider": {"@type": "Optician", "name": "Optika Ginter", "url": DOMAIN + "/", "telephone": PHONE_TEL,
                        "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "addressLocality": "Novi Sad", "postalCode": "21000", "addressCountry": "RS"}}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": DOMAIN + PATH[lang]},
        {"@type": "ListItem", "position": 2, "name": t["nav"], "item": url}]}
    return "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in (svc, faq, crumbs))

def ks_page(lang, d, v, root, preview=False):
    t = KS[lang]
    fmt = (lambda x: x) if lang == "en" else (lambda x: x.replace(".", ","))
    rng = lambda a, b: t["sph_range"].format(a=fmt(f"{a:+.2f}"), b=fmt(f"{b:+.2f}"))
    tel = f"tel:{PHONE_TEL}"
    steps = "".join(f'<li class="ks-step"><span class="ks-dot"></span><h3>{a}</h3><p>{b}</p></li>' for a, b in t["steps"])
    pay = "".join(f'<div class="ks-pay{" is-alt" if i else ""}"><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(t["pay"]))
    how = lambda vert: (f'<ol class="ks-steps{" ks-steps-v" if vert else ""}">{steps}</ol>'
                        f'<span class="kicker ks-pay-k">{t["pay_kicker"]}</span><div class="ks-pays">{pay}</div><p class="ks-pay-note">{t["pay_note"]}</p>')
    faq = "\n".join(f'<div class="acc-item"><button class="acc-btn" aria-expanded="false"><h3 class="acc-title">{q}</h3><span class="acc-icon"></span></button><div class="acc-panel"><div class="acc-panel-in">{a}</div></div></div>' for q, a in t["faq"])
    faq_sec = f"""<section class="st-faq"><div class="wrap" style="max-width:1000px">
  <span class="kicker">{t['faq_kicker']}</span><h2 class="h-sec">{t['faq_h']}</h2>
  <div class="accordion">{faq}</div>
</div></section>"""
    btns = (f'<div class="st-btns"><a href="{tel}" class="btn dark"><span>{t["btn_call"]}<span class="hide-sm"> · {PHONE_DISPLAY}</span></span></a>'
            f'<a href="../#contacts" class="btn"><span>{t["btn_map"]}</span></a></div>')
    if not preview:
        about = "".join(f'<div class="st-tip"><span class="why-mark"></span><h3>{a}</h3><p>{b}</p></div>' for a, b in t["about"])
        body = f"""<section class="sub-top"><div class="wrap">
  <span class="kicker">{t['kicker']}</span>
  <h1 class="h-sec">{t['p_h1']}</h1>
  <p class="lead" style="max-width:720px">{t['p_lead']}</p>
  {btns}
</div></section>
<section class="ks-soon"><div class="wrap">
  <span class="kicker">{t['soon_kicker']}</span>
  <h2 class="h-sec">{t['soon_h']}</h2>
  <p>{t['soon_p']}</p>
  <div class="st-btns"><a href="{tel}" class="btn"><span>{t['btn_call']} · {PHONE_DISPLAY}</span></a></div>
</div></section>
<section><div class="wrap">
  <span class="kicker">{t['about_kicker']}</span><h2 class="h-sec">{t['about_h']}</h2>
  <div class="st-tips">{about}</div>
</div></section>
<section class="st-panel"><div class="wrap">
  <span class="kicker">{t['terms_kicker']}</span><h2 class="h-sec">{t['terms_h']}</h2>
  {how(False)}
</div></section>
{faq_sec}
{ks_schema(lang, t, KS_SLUG)}"""
        v.update({"SUB_TITLE": t["title"], "SUB_DESC": t["desc"], "BODY": body, "SUB_SCRIPT": ST_JS,
                  "SUB_CSS_LINK": v["SUB_CSS_LINK"] + "\n" + ST_CSS + "\n" + KS_CSS})
        return
    cards = []
    for l in KS_LENSES:
        tags = f'<span class="ks-tag">{t["k_" + l["kind"]]}</span>' + (f'<span class="ks-tag t">{t["toric"]}</span>' if l["toric"] else "")
        price = (f'<span class="ks-price">{ks_price(l["price"], lang)}<small>{t["per_pack"]}</small></span>' if l["price"]
                 else f'<span class="ks-price tbd">{t["price_tbd"]}</span>')
        info = t["pack"].format(n=l["pack"]) + " · BC " + fmt(" / ".join(l["bc"])) + " · DIA " + fmt(l["dia"])
        cards.append(
            f'<article class="ks-card"><span class="ks-brand">{H.escape(l["brand"])}</span><h3>{H.escape(l["name"])}</h3>'
            f'<div class="ks-tags">{tags}</div><p>{info}<br>{rng(*l["sph"])}</p>'
            f'<div class="ks-foot">{price}<button type="button" class="ks-pick" data-pick="{l["id"]}">{t["btn_pick"]} →</button></div></article>')
    lens_opts = f'<option value="">{t["f_choose"]}</option>' + "".join(
        f'<option value="{l["id"]}">{H.escape(l["brand"] + " · " + l["name"])}</option>' for l in KS_LENSES)
    qty = "".join(f'<option value="{n}"{" selected" if n == 1 else ""}>{n if n else "0 — " + t["qty0"]}</option>' for n in range(0, 7))
    def eye(k):
        sel = lambda n, lab, cls="": f'<div class="rfield{cls}"><label class="f" for="ks_{k}_{n}">{lab}</label><select id="ks_{k}_{n}" name="{k}_{n}"></select></div>'
        return (f'<fieldset class="ks-eye"><legend>{t[k]}</legend><div class="ks-params">'
                f'<div class="rfield"><label class="f" for="ks_{k}_qty">{t["f_qty"]}</label><select id="ks_{k}_qty" name="{k}_qty">{qty}</select></div>'
                + sel("sph", t["f_sph"]) + sel("bc", t["f_bc"]) + sel("cyl", t["f_cyl"], " ks-t") + sel("ax", t["f_ax"], " ks-t")
                + '</div></fieldset>')
    body = f"""<div class="ks-draft">{t["draft"]}</div><section class="sub-top"><div class="wrap">
  <span class="kicker">{t['kicker']}</span>
  <h1 class="h-sec">{t['h1']}</h1>
  <p class="lead" style="max-width:720px">{t['lead']}</p>
</div></section>
<section style="padding-top:0"><div class="wrap">
  <span class="kicker">{t['list_kicker']}</span><h2 class="h-sec">{t['list_h']}</h2>
  <div class="ks-grid">{''.join(cards)}</div>
</div></section>
<section class="st-panel" id="porudzbina"><div class="wrap ks-order">
  <div>
    <span class="kicker">{t['form_kicker']}</span><h2 class="h-sec">{t['form_h']}</h2>
    <div id="ksBox" style="margin-top:var(--sp-h)"><form id="ksForm" class="rform ks-form" novalidate>
      <div class="rfield"><label class="f" for="ksLens">{t['f_lens']}</label><select id="ksLens" name="lens">{lens_opts}</select></div>
      <p class="ks-hint">{t['hint']}</p>
      <p class="ks-toric" id="ksToric" hidden>{t['toric_note']}</p>
      {eye('od')}{eye('os')}
      <div class="rrow" style="margin-top:12px">
        <div class="rfield"><label class="f" for="ksName">{t['f_name']}</label><input type="text" id="ksName" name="name" autocomplete="name" maxlength="80" required></div>
        <div class="rfield"><label class="f" for="ksPhone">{t['f_phone']}</label><input type="tel" id="ksPhone" name="phone" autocomplete="tel" inputmode="tel" maxlength="30" placeholder="{t['f_phone_ph']}" required></div>
      </div>
      <div class="rfield"><label class="f" for="ksEmail">{t['f_email']}</label><input type="email" id="ksEmail" name="email" autocomplete="email" maxlength="120"></div>
      <div class="rfield"><label class="f" for="ksComment">{t['f_comment']}</label><textarea id="ksComment" name="comment" maxlength="1000"></textarea></div>
      <div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <label class="rconsent"><input type="checkbox" id="ksConsent"><span>{t['consent']} <a href="../privatnost/" target="_blank">{t['privacy']}</a>.</span></label>
      <button type="submit" class="btn-dark" id="ksBtn">{t['btn_send']}</button>
      <p class="rerr" id="ksErr" role="alert" hidden></p>
    </form></div>
  </div>
  <div>
    <span class="kicker">{t['terms_kicker']}</span><h2 class="h-sec" style="font-size:clamp(30px,4vw,48px)">{t['terms_h']}</h2>
    {how(True)}
  </div>
</div></section>
{faq_sec}"""
    lenses = [{"id": l["id"], "brand": l["brand"], "name": l["name"], "toric": l["toric"], "bc": l["bc"],
               "cyl": l.get("cyl", []), "sph_list": sph_values(*l["sph"])} for l in KS_LENSES]
    tk = {k: x for k, x in t.items() if k.startswith(("e_", "ok"))}
    cfg = {"lang": lang, "fn": SUPA_URL + "/functions/v1/order-contact-lenses", "phone": PHONE_DISPLAY, "phoneTel": PHONE_TEL,
           "t": tk, "lenses": lenses}
    script = ("<script>window.KS_CFG=" + json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/") + ";</script>\n"
              f'<script src="{root}assets/kontakt.js?v={ASSET_V}"></script>\n' + ST_JS)
    v.update({"SUB_TITLE": t["title"], "SUB_DESC": t["desc"], "BODY": body, "SUB_SCRIPT": script,
              "SUB_CSS_LINK": v["SUB_CSS_LINK"] + "\n" + ST_CSS + "\n" + KS_CSS})

def page_404():
    """404.html u korenu: tekst po jeziku iz putanje (/hu/, /en/, /ru/), apsolutne putanje."""
    d = E404["sr"]
    css = f'<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">'
    return f"""<!DOCTYPE html>
<html lang="sr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{d['title']}</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg?v={ASSET_V}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500&family=Cabin:wght@400;500;600&family=Commissioner:wght@400;500;600&display=swap" rel="stylesheet">
{css}
<meta name="theme-color" content="#12100D">
<style>
html,body{{ height:100%; }}
body{{ background:var(--black); color:var(--white); display:flex; flex-direction:column; min-height:100vh; }}
.e-main{{ flex:1; display:grid; place-items:center; padding:48px 24px; }}
.e-box{{ width:100%; max-width:720px; text-align:center; }}
.e-logo{{ display:inline-block; color:var(--gold-light); width:min(260px,62vw); }}
.e-logo svg{{ width:100%; height:auto; aspect-ratio:{ar(P['logo-full']['vb'])}; fill:currentColor; display:block; }}
.e-num{{ font-family:var(--serif); font-weight:400; font-size:clamp(110px,22vw,220px); line-height:1; color:var(--gold-light); margin-top:48px; letter-spacing:.04em; }}
.e-box h1{{ font-family:var(--serif); font-weight:400; font-size:clamp(30px,4.4vw,46px); color:var(--white); }}
.e-box p{{ color:rgba(255,255,255,.72); font-size:17px; max-width:520px; margin:18px auto 0; }}
.e-btns{{ display:flex; flex-wrap:wrap; gap:14px; justify-content:center; margin-top:40px; }}
.e-btns .btn{{ color:var(--gold-light); border-color:var(--gold-light); }}
.e-btns .btn::before{{ background:var(--gold-light); }}
.e-btns .btn:hover{{ color:var(--black); }}
@media(max-width:520px){{ .e-btns{{ flex-direction:column; align-items:stretch; max-width:280px; margin-left:auto; margin-right:auto; }} .e-btns .btn{{ justify-content:center; text-align:center; }} }}
.e-foot{{ border-top:1px solid rgba(210,180,126,.25); padding:22px 24px; text-align:center; font-size:13px; letter-spacing:.08em; color:rgba(255,255,255,.55); }}
.e-foot a{{ color:var(--gold-light); }}
</style>
{CF_BEACON}
</head>
<body>
<main class="e-main"><div class="e-box">
  <a class="e-logo" href="/" aria-label="Optika Ginter"><svg viewBox="{P['logo-full']['vb']}"><path d="{P['logo-full']['d']}"/></svg></a>
  <div class="e-num">404</div>
  <h1 data-k="h">{d['h']}</h1>
  <p data-k="p">{d['p']}</p>
  <div class="e-btns">
    <a class="btn" href="/" data-href="home"><span data-k="home">{d['home']}</span></a>
    <a class="btn" href="/okviri/" data-href="frames"><span data-k="frames">{d['frames']}</span></a>
    <a class="btn" href="tel:{PHONE_TEL}"><span data-k="call">{d['call']}</span></a>
  </div>
</div></main>
<footer class="e-foot">Optika Ginter · {ADDRESS}, Novi Sad · <a style="white-space:nowrap" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></footer>
<script>
(function(){{
  var T={json.dumps(E404, ensure_ascii=False)};
  var m=location.pathname.match(/^\\/(hu|en|ru)(\\/|$)/), l=m?m[1]:'sr';
  if(l==='sr') return;
  var t=T[l]; document.documentElement.lang=l; document.title=t.title;
  document.querySelectorAll('[data-k]').forEach(function(e){{ e.textContent=t[e.dataset.k]; }});
  document.querySelector('[data-href=home]').href='/'+l+'/';
  document.querySelector('[data-href=frames]').href='/'+l+'/okviri/';
}})();
</script>
</body>
</html>
"""

KIDS_FROM = 3900  # Ana, 16.12.2026: dečiji okviri «od 3.900»; isto i u content.py (početna)

def info_vals(lang):
    """Brojke za info stranice iz kataloga (dečiji okviri na stanju)."""
    kids = [f for fr in (FR_BRANDS or {}).values() for f in fr if f.get("gender") == "deciji" and not f.get("is_sold")]
    mn = max(KIDS_FROM, min((f["final"] for f in kids), default=KIDS_FROM))
    sep = {"sr": ".", "hu": " ", "en": ",", "ru": " "}[lang]
    n = lambda x: f"{x:,.0f}".replace(",", sep)
    brands = sorted({f["bname"] for f in kids})
    return {"kids_min": n(mn), "kids_full": n(mn + 2000), "kids_brands": ", ".join(brands) or "—"}

KIDS_H = {"sr": ("Na stanju", "Dečiji okviri <em>u salonu</em>", "Svi dečiji okviri ({n}) →"),
          "hu": ("Raktáron", "Gyerekkeretek <em>az üzletben</em>", "Összes gyerekkeret ({n}) →"),
          "en": ("In stock", "Children's frames <em>in our shop</em>", "All children's frames ({n}) →"),
          "ru": ("В наличии", "Детские оправы <em>в салоне</em>", "Все детские оправы ({n}) →")}

def kids_frames_section(lang):
    """Dečiji okviri na stanju (iz kataloga) — linkovi na stranice modela; najnoviji prvi, do 8."""
    kids = [f for fr in FR_BRANDS.values() for f in fr if f.get("gender") == "deciji" and not f["is_sold"]]
    if not kids: return ""
    kids.sort(key=lambda f: (str(f.get("created_at") or ""), f["id"]), reverse=True)
    by = {}
    for f in kids: by.setdefault(f["bslug"], []).append(f)
    pick, i = [], 0   # brendovi naizmenično, da ne bude 8 istih
    while len(pick) < min(4, len(kids)):
        for b in sorted(by):
            if i < len(by[b]) and len(pick) < 4: pick.append(by[b][i])
        i += 1
    k, h, more = KIDS_H[lang]
    cards = "".join(fcard(f, lang, f'../okviri/{f["bslug"]}/{f["slug"]}/') for f in pick)
    return f"""<section><div class="wrap">
  <span class="kicker">{k}</span><h2 class="h-sec">{h}</h2>
  <div class="cat-grid" style="margin-top:var(--sp-h)">{cards}</div>
  <p class="fp-all"><a class="link-gold" href="../okviri/?pol=deciji">{more.format(n=len(kids))}</a></p>
</div></section>"""

def price_short(lang, slug):
    """Dečije / izrada: samo svoji redovi + dugmad. Cela tabela, forma i objašnjenje recepta su SAMO na /cena-stakala/ (Ana, 26.12.2026)."""
    km = info_vals(lang)["kids_min"]
    frame = (FRAME_KIDS[lang], {"sr": f"od {km} RSD", "hu": f"{km} RSD-től", "en": f"from {km} RSD", "ru": f"от {km} RSD"}[lang])
    rows = [frame, LENS_ROWS[lang][0]] if slug == "decije-naocare" else [LENS_ROWS[lang][0], MAKE_ROW[lang]]
    r = "".join(f'<div class="lp-r"><span>{a}</span><b>{b}</b></div>' for a, b in rows)
    who = "dete" if slug == "decije-naocare" else "odrasli"
    form, allp = PRICE_BTNS[lang]
    return (f'<div class="lp">{r}</div><div class="st-btns"><a href="../{RX_SLUG}/?za={who}#recept" class="btn dark"><span>{form}</span></a>'
            f'<a href="../{RX_SLUG}/#cene" class="btn"><span>{allp}</span></a></div>')

def info_page(lang, slug, d, v, root):
    t = {k: (x.format(**info_vals(lang)) if isinstance(x, str) else x) for k, x in INFO[slug][lang].items()}
    F = lambda x: x.format(**info_vals(lang))
    tel = f"tel:{PHONE_TEL}"
    more = "../okviri/?pol=deciji" if slug == "decije-naocare" else "../okviri/"
    link = "../stellest/" if slug == "decije-naocare" else "../progresivne-naocare/"
    btns = (f'<div class="st-btns"><a href="{tel}" class="btn dark"><span>{t["btn_call"]}<span class="hide-sm"> · {PHONE_DISPLAY}</span></span></a>'
            f'<a href="{more}" class="btn"><span>{t["btn_more"]}</span></a></div>')
    pts = "".join(f'<div class="st-tip"><span class="why-mark"></span><h3>{a}</h3><p>{F(b)}</p></div>' for a, b in t["pts"])
    prices = "".join(f'<div class="why-item"><span class="why-mark dash"></span><h3>{a}</h3><p>{F(b)}</p></div>' for a, b in t["prices"])
    faq_l = [(q, F(a)) for q, a in t["faq"]]
    faq = "\n".join(f'<div class="acc-item"><button class="acc-btn" aria-expanded="false"><h3 class="acc-title">{q}</h3><span class="acc-icon"></span></button><div class="acc-panel"><div class="acc-panel-in">{a}</div></div></div>' for q, a in faq_l)
    url = f"{DOMAIN}{PATH[lang]}{slug}/"
    plain = lambda x: re.sub(r"<[^>]+>", "", x)
    svc = {"@context": "https://schema.org", "@type": "Service", "name": plain(t["h1"]), "description": t["desc"], "url": url,
           "areaServed": "Novi Sad",
           "provider": {"@type": "Optician", "name": "Optika Ginter", "url": DOMAIN + "/", "telephone": PHONE_TEL,
                        "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "addressLocality": "Novi Sad", "postalCode": "21000", "addressCountry": "RS"}}}
    fq = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq_l]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": DOMAIN + PATH[lang]},
        {"@type": "ListItem", "position": 2, "name": t["nav"], "item": url}]}
    schema_js = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in (svc, fq, crumbs))
    hero = f"""
  <span class="kicker">{t['kicker']}</span>
  <h1 class="h-sec">{t['h1']}</h1>
  <p class="lead" style="max-width:720px">{t['lead']}</p>
  {btns}
"""
    body = f"""{hero_wrap(hero, slug, root, re.sub(r"<[^>]+>", "", t["h1"]))}
<section><div class="wrap">
  <span class="kicker">{t['pts_kicker']}</span><h2 class="h-sec">{t['pts_h']}</h2>
  <div class="st-tips">{pts}</div>
</div></section>
{kids_frames_section(lang) if slug == "decije-naocare" else ""}
<section class="st-panel" id="recept"><div class="wrap">
  <span class="kicker">{t['price_kicker']}</span><h2 class="h-sec">{t['price_h']}</h2>
  {price_short(lang, slug) if slug in ("decije-naocare", "izrada-naocara") else f'<div class="why-grid" style="margin-top:var(--sp-h)">{prices}</div>'}
  {f'<p class="ks-pay-note">{t["price_note"]}</p>' if t['price_note'] else ''}
  <p class="fp-all"><a class="link-gold" href="{link}">{t['link_txt']}</a></p>
</div></section>
<section class="st-faq"><div class="wrap" style="max-width:1000px">
  <span class="kicker">{t['faq_kicker']}</span><h2 class="h-sec">{t['faq_h']}</h2>
  <div class="accordion">{faq}</div>
</div></section>
{schema_js}"""
    v.update({"SUB_TITLE": t["title"], "SUB_DESC": t["desc"], "BODY": body,
              "SUB_SCRIPT": ST_JS,
              "SUB_CSS_LINK": v["SUB_CSS_LINK"] + "\n" + ST_CSS + "\n" + KS_CSS})


# ── Akcije na početnoj, Telegram, astigmatizam, forma recepta (Ana, 18.12.2026) ─────────
# Slajder na početnoj se puni iz kataloga pri svakoj sborci (svaki dan u 04:20):
#  «Novo» — okviri sa oznakom «Novo» (new_until), pa najnoviji dodati; «Akcija» — sunčani sa
#  akcijskom cenom (slajd nestaje kad se skine popust u CRM-u); «Deca» — dečiji okviri + kako poručiti.
def _fr_all():
    return [f for fr in (FR_BRANDS or {}).values() for f in fr if not f.get("is_sold") and f.get("photos")]

def _pick_brands(fs, n):
    """Do n okvira, brendovi naizmenično (da ne bude 4 ista)."""
    by, out, i = {}, [], 0
    for f in fs: by.setdefault(f["bslug"], []).append(f)
    order = list(dict.fromkeys(f["bslug"] for f in fs))
    while len(out) < min(n, len(fs)):
        for b in order:
            if i < len(by[b]) and len(out) < n: out.append(by[b][i])
        i += 1
    return out

def _hs_card(f, lang, root, lp=""):
    t = thumb_attrs(f).replace('sizes="(max-width: 760px) 94vw, 300px"', 'sizes="(min-width:900px) 20vw, 45vw"')
    pct = round((1 - f["sale_price"] / f["price"]) * 100) if f["is_sale"] else 0
    badge = f'<span class="hs-pct">−{pct}%</span>' if pct else ""
    old = f'<s>{money(f["price"], lang)}</s>' if pct else ""
    return (f'<a class="hs-f" href="{lp}okviri/{f["bslug"]}/{f["slug"]}/"><span class="hs-ph"><img {t} alt="{H.escape(f["bname"] + " " + f["model"])}" loading="lazy" width="400" height="300">{badge}</span>'
            f'<span class="hs-t"><span class="hs-b">{H.escape(f["bname"])}</span><span class="hs-p">{old}{money(f["final"], lang)}</span></span></a>')

def _hs_bg(name, root):
    return (f'<img class="hs-bg" src="{root}img/hs-{name}-1400.webp" srcset="{root}img/hs-{name}-700.webp 700w, {root}img/hs-{name}-1400.webp 1400w" '
            f'sizes="(min-width:900px) 60vw, 100vw" alt="" aria-hidden="true">')

def _brand_slide(B, lang, P, root, lp):
    """Baner brenda: (naslov, sadržaj). Isečene fotografije (providna pozadina) u img/baner/."""
    a, b, l2 = P["bb_h"]; n = B["brand"]; cta = P["bb_cta"].format(b=n)
    head = f'{a} <br class="rb-m"><span class="rb-n">{n}</span>{" " + b if b else ""}<br><span class="rb-l">{l2}</span>'
    imgs = "".join(f'<img class="rb-{c}" src="{root}img/baner/{f}-1180.webp" srcset="{root}img/baner/{f}-480.webp 480w, {root}img/baner/{f}-1180.webp 1180w" '
                   f'sizes="(min-width:900px) {46 if big else 27}vw, {89 if big else 61}vw" alt="{n}, {alt}">' for (f, c, big), alt in zip(B["imgs"], B["alt"][lang]))
    return (f'{a} {n} {b} {l2}'.replace("  ", " "),
            f'<div class="hs-in rb-in"><h2 class="hs-h">{head}</h2><div class="rb-stage"><div class="rb-art rb-n{len(B["imgs"])}"><span class="rb-plate" aria-hidden="true"></span>{imgs}</div></div>'
            f'<div class="hs-ctas"><a class="hs-cta" href="{lp}okviri/{B["slug"]}/">{cta} <span aria-hidden="true">→</span></a><span class="rb-addr">{P["bb_addr"]}</span></div></div>')

def _photo_slide(B, lang, P, root, lp):
    """Baner brenda sa fotografijom na modelu: foto, naslov sa cenom, isečen okvir istog modela."""
    n = B["brand"]; a, b, l2 = P["bf_h"]; ph = f'{root}img/baner/{B["photo"]}'; fr = f'{root}img/baner/{B["photo_frame"]}'
    fs = [f for f in _fr_all() if f["bslug"] == B["slug"]]
    fs = [f for f in fs if f.get("new_until") and str(f["new_until"]) >= TODAY_D] or fs
    if not fs: return None
    l2 = l2.format(p=money(min(f["final"] for f in fs), lang).replace(" ", "\u00a0"))
    tail = " " + b if b else ""
    return (f'{a} {n}{tail} {l2}',
            f'<div class="ft-ph"><img src="{ph}-850.webp" srcset="{ph}-600.webp 600w, {ph}-850.webp 850w" sizes="(min-width:900px) 34vw, 100vw" alt="{P["bf_alt"].format(b=n)}"></div>'
            f'<div class="ft-tx"><h2 class="hs-h">{a} <span class="rb-n">{n}</span>{tail}<br><span class="rb-l">{l2}</span></h2><p class="ft-p">{P["bf_p"]}</p>'
            f'<div class="hs-ctas"><a class="hs-cta" href="{lp}okviri/{B["slug"]}/">{P["bb_cta"].format(b=n)} <span aria-hidden="true">→</span></a><span class="rb-addr">{P["bb_addr"]}</span></div>'
            f'<div class="ft-fr"><img src="{fr}-1180.webp" srcset="{fr}-480.webp 480w, {fr}-1180.webp 1180w" sizes="28vw" alt="{P["bf_fr"].format(b=n)}" loading="lazy"></div></div>')

def _sale_slide(B, lang, P, root, lp):
    """Baner brenda na akciji: foto na modelu, krug sa procentom, isečen okvir. None dok nema dovoljno sniženih okvira."""
    fs = [f for f in _fr_all() if f["bslug"] == B["slug"] and f["is_sale"]]
    if len(fs) < B["min"]: return None
    n = B["brand"]; ph = f'{root}img/baner/{B["photo"]}'; fr = f'{root}img/baner/{B["frame"]}'
    f3 = "".join(f'<img src="{root}img/baner/{c}-ar-880.webp" srcset="{root}img/baner/{c}-ar-480.webp 480w, {root}img/baner/{c}-ar-880.webp 880w" sizes="(min-width:900px) 20vw, 44vw" alt="">' for c in B["frames"])
    d = min(round((1 - f["sale_price"] / f["price"]) * 100) for f in fs)
    p = money(min(f["final"] for f in fs), lang).replace(" ", "\u00a0")
    l1, l2 = (x.format(b=n, d=d) for x in P["bs_h"])
    return (f"{l1} {l2}",
            f'<div class="ft-ph ft-sale"><img src="{ph}-850.webp" srcset="{ph}-600.webp 600w, {ph}-850.webp 850w" sizes="(min-width:900px) 34vw, 100vw" alt="{P["bs_alt"].format(b=n)}"><span class="ft-pct" aria-hidden="true">−{d}%</span><div class="ft-m3" aria-hidden="true">{f3}</div></div>'
            f'<div class="ft-tx"><h2 class="hs-h">{l1.replace(n, f'<span class="rb-n">{n}</span>')}<br><span class="rb-l">{l2}</span></h2><p class="ft-p"><b>{P["bs_from"].format(p=p)}</b> {P["bs_p"]}</p>'
            f'<div class="hs-ctas"><a class="hs-cta" href="{lp}okviri/{B["slug"]}/">{P["bb_cta"].format(b=n)} <span aria-hidden="true">→</span></a><span class="rb-addr">{P["bb_addr"]}</span></div>'
            f'<div class="ft-fr ft-fr3">{f3}</div></div>')

def _stellest_slide(lang, P, root, lp):
    """Baner Stellest: fotografija Essilor, žuta pločica sa cenom jednog stakla (−10%)."""
    a, b, l2 = P["stb_h"]; full = ST_PRICE["clear"]; nb = lambda x: money(x, lang).replace(" ", "\u00a0")
    pre, post = (a + " " if a else ""), (" " + b if b else "")
    return (f'{pre}Stellest{post} {l2}',
            f'<div class="st-ph"><picture><source media="(min-width:900px)" srcset="{root}img/baner/stellest-1600.webp"><img src="{root}img/baner/stellest-tel-1080.webp" alt="{P["stb_alt"]}"></picture>'
            f'<div class="st-pl"><s>{nb(full)}</s><b>{nb(round(full * .9))}</b><span>{P["stb_u"]}</span><i>−10%</i></div></div>'
            f'<div class="st-tx"><h2 class="hs-h">{pre}<span class="rb-n">Stellest</span>{post}<br><span class="rb-l">{l2}</span></h2>'
            f'<a class="hs-cta" href="{lp}stellest/">{P["stb_cta"]} <span aria-hidden="true">→</span></a></div>')

def hero_slides(lang, root, lp=""):
    """root — put do korena sajta (slike); lp — put do početne ovog jezika (linkovi ostaju na istom jeziku)."""
    P = PROMO[lang]; iv = info_vals(lang); allf = _fr_all(); slides = []
    today = TODAY_D
    arrow = ' <span aria-hidden="true">→</span>'
    for B in BRAND_BANNERS:
        if today <= B["until"]:
            bt, bb = (B.get("photo") and _photo_slide(B, lang, P, root, lp)) or _brand_slide(B, lang, P, root, lp)
            slides.append((B["key"], "", "", bt, "", bb, ""))
    for B in SALE_BANNERS:
        r = _sale_slide(B, lang, P, root, lp) if today <= B["until"] else None
        if r: slides.append((B["key"], "", "", r[0], "", r[1], ""))
    bt, bb = _stellest_slide(lang, P, root, lp)
    slides.append(("st", "", "", bt, "", bb, ""))
    sun = [f for f in allf if f.get("category") == "suncani" and f["is_sale"]]
    if sun:
        pct = max(round((1 - f["sale_price"] / f["price"]) * 100) for f in sun)
        cards = "".join(_hs_card(f, lang, root, lp) for f in _pick_brands(sorted(sun, key=lambda f: f["final"]), 4))
        slides.append(("sale", "sun", P["sl_sale_k"], P["sl_sale_h"].format(pct=pct), P["sl_sale_p"], f'<div class="hs-grid">{cards}</div>',
                       f'<a class="hs-cta" href="{lp}okviri/?vrsta=suncani&amp;akcija=1">{P["sl_sale_cta"]}{arrow}</a>'))
    kids = sorted([f for f in allf if f.get("gender") == "deciji"], key=lambda f: str(f.get("created_at") or ""), reverse=True)
    cards = "".join(_hs_card(f, lang, root, lp) for f in _pick_brands(kids, 4))
    slides.append(("kids", "kids", P["sl_kids_k"], P["sl_kids_h"].format(**iv), P["sl_kids_p"], f'<div class="hs-grid">{cards}</div>',
                   f'<a class="hs-cta" href="{lp}okviri/?pol=deciji">{P["sl_kids_cta"]}{arrow}</a>'
                   f'<a class="hs-cta hs-cta-2" href="{lp}{RX_SLUG}/?za=dete">{P["sl_kids_more"]}{arrow}</a>'))
    rows = "".join(f'<div class="hs-rx-r"><span>{a}</span><b>{b}</b></div>' for a, b in P["sl_rx_rows"])
    dc = "." if lang == "en" else ","
    rxcard = (f'<div class="hs-rx"><div class="hs-rx-top"><span>OD</span><i>SPH −1{dc}75</i><i>CYL −0{dc}50</i><i>AX 180</i></div>'
              f'{rows}</div>')
    slides.append(("rx", "wall", P["sl_rx_k"], P["sl_rx_h"], P["sl_rx_p"], rxcard,
                   f'<a class="hs-cta" href="{lp}{RX_SLUG}/">{P["sl_rx_cta"]}{arrow}</a>'))
    # redosled slajdova (Ana, 25.12.2026); slajd kog nema na spisku ide na kraj
    slides.sort(key=lambda x: SLIDE_ORDER.index(x[0]) if x[0] in SLIDE_ORDER else 99)
    out = []
    nb = lambda t: re.sub(r"(\d) (?=\d|RSD)", "\\1\u00a0", t)
    for i, (k, bg, kick, h, lead, body, cta) in enumerate(slides):
        h, lead = nb(h), nb(lead)
        hid = "" if not i else ' aria-hidden="true"'
        if k == "st" or not bg:
            k = "st" if k == "st" else "ft" if 'class="ft-ph' in body else "rb"
            out.append(f'<div class="hs-slide hs-lt hs-s-{k}{" is-on" if not i else ""}" role="group" aria-roledescription="slide" aria-label="{i + 1} / {len(slides)}"{hid}>{body}</div>')
            continue
        out.append(f'<div class="hs-slide hs-s-{k}{" is-on" if not i else ""}" role="group" aria-roledescription="slide" aria-label="{i + 1} / {len(slides)}"{hid}>'
                   f'{_hs_bg(bg, root)}<div class="hs-in"><span class="hs-k">{kick}</span><h2 class="hs-h">{h}</h2><p class="hs-lead">{lead}</p>{body}<div class="hs-ctas">{cta}</div></div></div>')
    bars = "".join(f'<button type="button" class="hs-dot{" is-on" if not i else ""}" aria-label="{s[3]}"><i></i></button>' for i, s in enumerate(slides))
    nav = (f'<div class="hs-nav"><button type="button" class="hs-arr" data-d="-1" aria-label="{P["sl_prev"]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 5.5 8 12l6.5 6.5"/></svg></button><div class="hs-bars">{bars}</div>'
           f'<button type="button" class="hs-arr" data-d="1" aria-label="{P["sl_next"]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 5.5 16 12l-6.5 6.5"/></svg></button></div>') if len(slides) > 1 else ""
    return f'<div class="hs" id="heroSlider" aria-roledescription="carousel">{"".join(out)}{nav}</div>'

def reviews_block(lang):
    r = REVIEWS[lang]; a, z = r["q"]
    star = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.5l-5.9 3.1 1.2-6.5L2.5 9.5l6.6-.9z"/></svg>'
    q = "".join(f'<figure><blockquote>{a}{x}{z}</blockquote><figcaption>{r["t"] if tr else r["o"]}</figcaption></figure>' for x, tr in r["items"])
    n = GOOGLE_RATING if lang == "en" else GOOGLE_RATING.replace(".", ",")
    link = f'href="{GOOGLE_REVIEWS_URL}" target="_blank" rel="noopener"'
    return f"""<section class="rv" id="utisci"><div class="wrap">
  <div class="rv-top reveal"><h2 class="h-sec">{r['h']}</h2><a class="rv-g" {link}><b>{n}</b><span class="rv-s">{star * 5}</span><small>{r['g']}</small></a></div>
  <div class="rv-grid reveal">{q}</div>
  <a class="link-gold" {link}>{r['all']}</a>
</div></section>"""

def ast_block(lang):
    P = PROMO[lang]
    rows = "".join(f'<div class="why-item"><span class="why-mark dash"></span><h3>{a}</h3><p>{b}</p></div>' for a, b in P["ast_rows"])
    return f"""<section id="astigmatizam"><div class="wrap">
  <span class="kicker">{P['ast_k']}</span><h2 class="h-sec">{P['ast_h']}</h2>
  <p class="lead" style="max-width:760px">{P['ast_p']}</p>
  <div class="why-grid" style="margin-top:var(--sp-h)">{rows}</div>
  <p style="margin-top:30px"><a class="btn dark" href="#recept"><span>{P['ast_cta']}</span></a></p>
</div></section>"""

def rx_form(lang, who=""):
    P = PROMO[lang]
    opt = lambda o, sel="": "".join(f'<option value="{a}"{" selected" if a == sel else ""}>{b}</option>' for a, b in o)
    def eye(k):
        s = lambda n, lab, rx, cls="": f'<div class="rfield{cls}"><label class="f" for="rx_{k}_{n}">{lab}</label><select id="rx_{k}_{n}" name="{k}_{n}" data-rx="{rx}"></select></div>'
        return (f'<fieldset class="ks-eye"><legend>{P[k]}</legend><div class="rx-params">'
                + s("sph", P["f_sph"], "sph") + s("cyl", P["f_cyl"], "cyl")
                + f'<div class="rfield"><label class="f" for="rx_{k}_ax">{P["f_ax"]}</label><input type="text" id="rx_{k}_ax" name="{k}_ax" inputmode="numeric" maxlength="3" placeholder="0–180"></div>'
                + s("add", P["f_add"], "add", " rx-add")
                + s("pr", P["f_pr"], "pr", " rx-pr")
                + f'<div class="rfield rx-pr"><label class="f" for="rx_{k}_base">{P["f_base"]}</label><select id="rx_{k}_base" name="{k}_base">{opt(P["base_o"])}</select></div>'
                + '</div></fieldset>')
    reply = "".join(f'<label class="rx-radio"><input type="radio" name="reply" value="{a}"{" checked" if not i else ""}><span>{b}</span></label>' for i, (a, b) in enumerate(P["reply_o"]))
    help_ = "".join(f'<div class="rx-help-i"><h3>{a}</h3><p>{b}</p></div>' for a, b in P["help"])
    return f"""<section class="st-panel rx-sec" id="recept"><div class="wrap ks-order">
  <div>
    <span class="kicker">{P['rx_form_k']}</span><h2 class="h-sec">{P['rx_form_h']}</h2>
    <div id="rxBox" style="margin-top:var(--sp-h)"><form id="rxForm" class="rform ks-form" novalidate>
      <div class="rrow">
        <div class="rfield"><label class="f" for="rxWho">{P['rx_who']}</label><select id="rxWho" name="who">{opt(P['rx_who_o'], who)}</select></div>
        <div class="rfield"><label class="f" for="rxType">{P['rx_type']}</label><select id="rxType" name="glasses">{opt(P['rx_type_o'], 'ne_znam')}</select></div>
      </div>
      {eye('od')}{eye('os')}
      <label class="rconsent rx-pron"><input type="checkbox" id="rxPrOn"><span>{P['f_prism_show']}</span></label>
      <div class="rfield" style="margin-top:14px"><label class="f" for="rxName">{P['f_name']}</label><input type="text" id="rxName" name="name" autocomplete="name" maxlength="80" required></div>
      <div class="rfield"><span class="f rx-lab">{P['f_reply']}</span><div class="rx-radios">{reply}</div></div>
      <div class="rfield"><label class="f" for="rxContact" id="rxContactL">{P['c_lab']['email']}</label><input type="text" id="rxContact" name="contact" maxlength="120"></div>
      <label class="rconsent" id="rxNoCallL"><input type="checkbox" id="rxNoCall"><span>{P['no_call']}</span></label>
      <div class="rfield"><label class="f" for="rxComment">{P['f_comment']}</label><textarea id="rxComment" name="comment" maxlength="1000" placeholder="{H.escape(P['f_comment_ph'])}"></textarea></div>
      <div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <label class="rconsent"><input type="checkbox" id="rxConsent"><span>{P['consent']} <a href="{{{{PRIV}}}}" target="_blank">{P['privacy']}</a>.</span></label>
      <button type="submit" class="btn-dark" id="rxBtn">{P['btn_send']}</button>
      <p class="rerr" id="rxErr" role="alert" hidden></p>
      <p class="rnote">{P['rx_note']}</p>
    </form></div>
  </div>
  <div>
    <span class="kicker">{P['help_k']}</span><h2 class="h-sec" style="font-size:clamp(30px,4vw,44px)">{P['help_h']}</h2>
    <div class="rx-help">{help_}</div>
  </div>
</div></section>"""

RX_CSS = """<style>
.rx-params{ display:grid; gap:10px; grid-template-columns:repeat(3,minmax(0,1fr)); }
.ks-form input[type=text]{ width:100%; height:44px; border:1px solid var(--line); background:var(--white); border-radius:0; padding:0 12px; font-family:var(--sans); font-size:16px; color:var(--ink); }
#rxForm:not(.rx-has-add) .rx-add, #rxForm:not(.rx-has-pr) .rx-pr{ display:none; }
.rx-pron{ margin:4px 0 6px; }
.rx-lab{ display:block; font-size:11px; letter-spacing:.16em; text-transform:uppercase; color:var(--ink-soft); margin-bottom:8px; }
.rx-radios{ display:grid; gap:8px; grid-template-columns:repeat(auto-fill,minmax(104px,1fr)); }
.rx-radio{ cursor:pointer; position:relative; }
.rx-radio input{ position:absolute; opacity:0; }
.rx-radio span{ display:block; text-align:center; border:1px solid var(--line); background:var(--white); padding:11px 6px; font-size:14px; }
.rx-radio input:checked + span{ border-color:var(--black); background:var(--black); color:var(--gold-light); }
.rx-radio input:focus-visible + span{ outline:2px solid var(--gold); }
#rxForm textarea::placeholder{ color:var(--ink-faint); }
#rxForm [hidden]{ display:none !important; }
#rxForm .rx-bad{ border-color:#B3261E !important; box-shadow:0 0 0 2px rgba(179,38,30,.18); }
#rxForm .rconsent.rx-bad{ outline:2px solid #B3261E; outline-offset:4px; box-shadow:none; }
#rxForm .rerr{ margin:-4px 0 12px; font-weight:600; }
.rx-ok{ background:var(--bg); padding:32px 28px; border-top:2px solid var(--gold); }
.rx-ok h3{ font-size:30px; }
.rx-ok p{ margin-top:10px; color:var(--ink-soft); }
.rx-ok .btn{ margin-top:22px; }
.rx-help{ margin-top:var(--sp-h); border-top:1px solid var(--gold); }
.rx-help-i{ padding:14px 0; border-bottom:1px solid var(--line); }
.rx-help-i h3{ font-size:21px; margin-bottom:4px; }
.rx-help-i p{ color:var(--ink-soft); font-size:14.5px; }
#recept, #cene{ scroll-margin-top:76px; }
</style>"""

def rx_script(lang, root, page):
    P = PROMO[lang]
    t = {k: P[k] for k in P if k.startswith(("e_", "ok"))}
    t["plan"] = P["plan"]; t["c_lab"] = P["c_lab"]
    cfg = {"lang": lang, "fn": SUPA_URL + "/functions/v1/lens-inquiry", "phone": PHONE_DISPLAY, "phoneTel": PHONE_TEL, "t": t, "page": page,
           "catalog": "../okviri/"}
    return ("<script>window.RX_CFG=" + json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/") + ";</script>\n"
            f'<script src="{root}assets/recept.js?v={ASSET_V}"></script>\n'
            "<script>(function(){var w=new URLSearchParams(location.search).get('za');var s=document.getElementById('rxWho');if(w&&s&&[].some.call(s.options,function(o){return o.value===w})){s.value=w;s.dispatchEvent(new Event('change'));}})();</script>\n"
            # osiguranje: ako pregledač prekine skrol do #recept / #cene, dovrši ga (osim ako je korisnik već skrolovao)
            "<script>(function(){var e=/^#(recept|cene)$/.test(location.hash)&&!window.LANG_POS&&document.querySelector(location.hash),off=0;if(!e)return;"
            "['wheel','touchstart','keydown','mousedown'].forEach(function(n){addEventListener(n,function(){off=1},{once:true,passive:true})});"
            "addEventListener('load',function(){setTimeout(function(){if(!off&&scrollY<10)e.scrollIntoView({behavior:'instant'})},700)})})();</script>")

def rx_page(lang, d, v, root):
    P = PROMO[lang]
    url = f"{DOMAIN}{PATH[lang]}{RX_SLUG}/"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": INFO["decije-naocare"][lang]["crumb_home"], "item": DOMAIN + PATH[lang]},
        {"@type": "ListItem", "position": 2, "name": P["rx_nav"], "item": url}]}
    hero = f"""
  <span class="kicker">{P['rx_kicker']}</span>
  <h1 class="h-sec">{P['rx_h1']}</h1>
  <p class="lead" style="max-width:720px">{P['rx_lead']}</p>
"""
    body = f"""{hero_wrap(hero, RX_SLUG, root, re.sub(r"<[^>]+>", "", P["rx_h1"]))}
{rx_form(lang).replace("{{PRIV}}", "../privatnost/")}
<section class="rx-tight" id="cene"><div class="wrap">
  <h2 class="h-sec">{LENS_H[lang]}</h2>
  {lens_table(lang)}
</div></section>
<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>"""
    v.update({"SUB_TITLE": P["rx_title"], "SUB_DESC": P["rx_desc"], "BODY": body,
              "SUB_SCRIPT": rx_script(lang, root, "cena-stakala") + "\n" + ST_JS,
              "SUB_CSS_LINK": v["SUB_CSS_LINK"] + "\n" + ST_CSS + "\n" + KS_CSS + "\n" + RX_CSS})


def build_sub(lang, slug):
    d, v = base_vars(lang)
    root = ROOT[lang] + "../"          # od /okviri/ ili /ru/okviri/ do korena sajta
    v.update({**asset_vars(root), "ROOT": root, "HOME": "../", "FRAMES_URL": "../okviri/" if slug != "okviri" else "./",
              "PRIVACY_URL": "../privatnost/" if slug != "privatnost" else "./",
              "STELLEST_URL": "../stellest/" if slug != "stellest" else "./",
              "VX_URL": "../progresivne-naocare/" if slug != "progresivne-naocare" else "./",
              "KS_URL": f"../{KS_SLUG}/" if slug != KS_SLUG else "./",
              "KIDS_URL": "../decije-naocare/" if slug != "decije-naocare" else "./",
              "RX_URL": f"../{RX_SLUG}/" if slug != RX_SLUG else "./",
              "MAKE_URL": "../izrada-naocara/" if slug != "izrada-naocara" else "./",
              "SUN_URL": "../suncane-naocare-sa-dioptrijom/" if slug != "suncane-naocare-sa-dioptrijom" else "./",
              "FRAMES_ACTIVE": ' class="active" aria-current="page"' if slug == "okviri" else "",
              "LANG_SWITCH": lang_switch(lang, root, slug)})
    if slug == "okviri":
        filt = lambda f, val, txt, on=False: f'<button type="button" class="chip" data-f="{f}" data-v="{val}" aria-pressed="{"true" if on else "false"}">{txt}</button>'
        body = f"""<section class="sub-top"><div class="wrap">
  <span class="kicker">{d['cat_kicker']}</span>
  <h1 class="h-sec">{d['cat_h']}</h1>
  <div class="cat-intro"><p class="lead">{d['cat_lead']}</p>
  <p class="cat-note">{d['cat_note']}</p></div>
  <div class="cat-filters" role="group">
    <select class="chip is-on" id="fCat" aria-label="{d['f_kind_opt']}"><option value="opticki" selected>{d['f_kind_opt']}</option><option value="suncani">{d['f_kind_sun']}</option></select>
    <select class="chip" id="fGender" aria-label="{d['f_gender_all']}"><option value="">{d['f_gender_all']}</option><option value="zenski">{d['f_women']}</option><option value="muski">{d['f_men']}</option><option value="deciji">{d['f_kids']}</option><option value="uniseks">{d['f_unisex']}</option></select>
    <select class="chip" id="fBrand" aria-label="{d['f_brand_all']}"><option value="">{d['f_brand_all']}</option></select>
    <select class="chip" id="fPrice" aria-label="{d['f_price_all']}"><option value="">{d['f_price_all']}</option><option value="900-3900">900–3 900</option><option value="4000-9900">4 000–9 900</option><option value="10000-15000">10 000–15 000</option><option value="15000-">{d['f_p4']}</option></select>
    <select class="chip" id="fSort" aria-label="{d['f_sort_rec']}"><option value="">{d['f_sort_rec']}</option><option value="new">{d['f_sort_new']}</option><option value="asc">{d['f_sort_asc']}</option><option value="desc">{d['f_sort_desc']}</option></select>
    {filt('sale', '1', d['f_sale'])}
    <p class="cat-count" id="catCount"></p>
  </div>
</div></section>
<section class="cat-grid-sec"><div class="wrap"><div class="cat-grid" id="catGrid"></div>
  <div class="cat-intro-m"><p class="lead">{d['cat_lead']}</p><p class="cat-note">{d['cat_note']}</p></div></div></section>
{brand_links(lang, "")}
<div class="fm" id="fm" role="dialog" aria-modal="true" aria-labelledby="fmTitle"><div class="fm-box">
  <button type="button" class="fm-close" id="fmClose" aria-label="{d['close']}">&times;</button>
  <div id="fmBody"></div>
</div></div>"""
        tkeys = [k for k in CAT[lang] if k.startswith(("cat_", "f_", "l_", "s_", "r_", "e_", "o_"))]
        cfg = {"lang": lang, "url": SUPA_URL, "key": SUPA_KEY, "fn": SUPA_URL + "/functions/v1/reserve-frame",
               "phone": PHONE_DISPLAY, "phoneTel": PHONE_TEL, "privacyUrl": "../privatnost/",
               "t": {k: CAT[lang][k] for k in tkeys}, "dict": VALUE_DICT,
               "pages": {f["id"][:6]: f"{bs}/{f['slug'][:-7]}" for bs, fr in FR_BRANDS.items() for f in fr if f["slug"].endswith("-" + f["id"][:6])}}
        script = ("<script>window.CAT_CFG=" + json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/") + ";</script>\n"
                  f'<script src="{root}assets/zoom.js?v={ASSET_V}"></script>\n'
                  f'<script src="{root}assets/catalog.js?v={ASSET_V}"></script>\n'
                  f'<script src="{root}assets/lista.js?v={ASSET_V}"></script>')
        v.update({"SUB_TITLE": d["cat_title"], "SUB_DESC": d["cat_desc"], "BODY": body, "SUB_SCRIPT": script})
    elif slug == "stellest":
        stellest_page(lang, d, v, root)
    elif slug == "progresivne-naocare":
        vx_page(lang, d, v, root)
    elif slug in INFO_SLUGS:
        info_page(lang, slug, d, v, root)
    elif slug == RX_SLUG:
        rx_page(lang, d, v, root)
    elif slug in (KS_SLUG, KS_PREVIEW):
        ks_page(lang, d, v, root, preview=slug == KS_PREVIEW)
    else:
        pr = PRIV[lang]
        fmt = lambda t: t.format(ADDRESS=ADDRESS, CITY=CITY, PIB=PIB, MB=MB, EMAIL=EMAIL,
                                  PHONE=f'<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>')
        secs = "\n".join(f'    <div class="priv-sec"><h2>{h}</h2><p>{fmt(t)}</p></div>' for h, t in pr["priv_sections"])
        body = f"""<section class="sub-top"><div class="wrap">
  <span class="kicker">{pr['priv_kicker']}</span>
  <h1 class="h-sec">{pr['priv_h']}</h1>
</div></section>
<section class="priv"><div class="wrap"><div class="priv-in">
{secs}
  <p class="priv-upd">{pr['priv_updated']}</p>
</div></div></section>"""
        v.update({"SUB_TITLE": pr["priv_title"], "SUB_DESC": pr["priv_desc"], "BODY": body, "SUB_SCRIPT": ""})
    v["SUB_SEO"] = sub_seo(lang, slug, v["SUB_TITLE"], v["SUB_DESC"], v.pop("OG_IMG", "og-image.jpg"))
    if slug in HIDDEN:
        v["SUB_SEO"] += '\n<meta name="robots" content="noindex, nofollow">'
    v.setdefault("FRAMES_ACTIVE", "")
    svc_nav(lang, v, "../", slug)
    return render(SUB_TPL, v)

# ── Statičke stranice brendova i modela (SEO) ─────────────────────────────────────────
# Katalog /okviri/ se puni JavaScript-om, pa Google ne vidi modele. Zato se pri svakoj sborci
# prave obične HTML stranice: /okviri/<brend>/ i /okviri/<brend>/<model>-<id6>/ na 4 jezika.
# Izvor: Supabase (javni, objavljeni okviri). Snimak se čuva u _izvor/frames.json — ako baza
# nije dostupna, koristi se on. FRAMES_JSON=putanja — test sa sopstvenim fajlom (ne menja snimak).
# REQUIRE_FRAMES=1 (GitHub Actions) — bez podataka iz baze sborka pada umesto da ide dalje.
FRAMES_CACHE = f"{BASE}/frames.json"
FRAME_COLS = ("id,code,brand,model,gender,category,price,sale_price,discount_type,has_clip_on,has_strap,has_stoppers,"
              "is_antivandal,material,color,size,sun_lens_type,sun_lens_material,polarized,uv_protection,filter_category,"
              "photos,desc_sr,desc_hu,desc_en,desc_ru,new_until,created_at,discount_reason,discount_reason_hu,discount_reason_en,discount_reason_ru,is_sold")

def load_frames():
    src = os.environ.get("FRAMES_JSON")
    if src:
        return json.load(open(src, encoding="utf-8")), "fajl " + src
    url = (f"{SUPA_URL}/rest/v1/frames?select={FRAME_COLS}&is_published=eq.true"
           f"&deleted_at=is.null&order=id.asc")
    try:
        req = urllib.request.Request(url, headers={"apikey": SUPA_KEY, "Authorization": "Bearer " + SUPA_KEY})
        rows = json.load(urllib.request.urlopen(req, timeout=40))
        if not isinstance(rows, list) or not rows:
            raise ValueError("baza je vratila 0 okvira")
        with open(FRAMES_CACHE, "w", encoding="utf-8") as fh:
            json.dump(rows, fh, ensure_ascii=False, indent=1, sort_keys=True); fh.write("\n")
        return rows, "Supabase"
    except Exception as e:
        if os.environ.get("REQUIRE_FRAMES"):
            raise
        if os.path.exists(FRAMES_CACHE):
            print(f"upozorenje: Supabase nedostupan ({e}) — koristim snimak frames.json")
            return json.load(open(FRAMES_CACHE, encoding="utf-8")), "snimak frames.json"
        print(f"upozorenje: nema podataka o okvirima ({e}) — stranice modela se ne prave")
        return None, "nema"

def ascii_slug(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def brand_name(b):
    if b in BRAND_NAME: return BRAND_NAME[b]
    return " ".join("-".join(p[:1].upper() + p[1:].lower() for p in w.split("-")) for w in b.split())

def tv_py(v, lang):
    """Prevod vrednosti iz CRM-a (isto kao tv() u catalog.js)."""
    if not v: return ""
    if lang == "sr": return str(v)
    one = lambda w: (VALUE_DICT.get(w.strip().lower(), {}).get(lang) or w.strip())
    out = []
    for p in str(v).split("/"):
        k = p.strip().lower()
        if k in VALUE_DICT: out.append(VALUE_DICT[k].get(lang) or p.strip()); continue
        if "-" in p: out.append("-".join(one(x) for x in p.split("-"))); continue
        ws = p.strip().split()
        if len(ws) == 2 and ws[0].lower() in ("tamno", "svetlo"):
            out.append(one(ws[0]) + ("-" if lang == "ru" else "" if lang == "hu" else " ") + one(ws[1])); continue
        out.append(" ".join(one(w) for w in ws))
    return " / ".join(out)

def prep_frames(rows):
    """Dodaje slug, ime brenda, konačnu cenu; grupiše po brendu."""
    used, brands = set(), {}
    for f in sorted(rows, key=lambda r: (str(r.get("created_at") or ""), r["id"]), reverse=True):
        if not f.get("brand") or not f.get("model") or not f.get("id"):
            continue
        f["price"] = float(f["price"] or 0)
        f["sale_price"] = float(f["sale_price"]) if f.get("sale_price") not in (None, "") else None
        f["is_sale"] = f["sale_price"] is not None and f["sale_price"] < f["price"]
        f["final"] = f["sale_price"] if f["is_sale"] else f["price"]
        if f["final"] <= 0:
            continue
        f["photos"] = [p for p in (f.get("photos") or []) if p]
        f["bslug"] = brand_slug(f["brand"]) or "brend"
        f["bname"] = brand_name(f["brand"])
        slug = f"{ascii_slug(f['model']) or 'model'}-{f['id'][:6]}"
        while slug in used: slug += "x"
        used.add(slug); f["slug"] = slug
        f["is_sold"] = bool(f.get("is_sold"))
        brands.setdefault(f["bslug"], []).append(f)
    for b in brands:  # prodati (nema na stanju — moguće poručiti) na kraj
        brands[b] = [f for f in brands[b] if not f["is_sold"]] + [f for f in brands[b] if f["is_sold"]]
    return brands

FR_ROWS, FR_SRC = load_frames()
FR_BRANDS = prep_frames(FR_ROWS) if FR_ROWS else {}

# ── Sličice za katalog (/img/k/<id okvira>/<ime fajla>-480.webp i -960.webp) ─────────────
# Pregled u katalogu ranije se smanjivao u pregledaču (canvas) — mutno ili zrnasto. Sada se
# prva fotografija svakog okvira jednom smanjuje ovde (Lanczos + blago izoštravanje, WebP)
# i čuva u repozitorijumu; pregledač bira veličinu po ekranu (srcset). Postojeće se ne prave
# ponovo; nova fotografija u CRM-u = novo ime fajla = nova sličica. Otvorena kartica — original.
# catalog.js pravi istu putanju (thumbSrc); dok sličica ne postoji — original (onerror).
THUMB_W = (480, 960)
THUMB_DIR = OUT + "/img/k"

def thumb_path(fid, url, w):
    name = re.sub(r"\.[a-z0-9]+$", "", url.rsplit("/", 1)[-1].split("?")[0], flags=re.I)
    return f"/img/k/{fid}/{name}-{w}.webp"

def make_thumbs(brands, live):
    try:
        from PIL import Image, ImageOps, ImageFilter
    except ImportError:
        print("upozorenje: nema Pillow — sličice se ne prave"); return
    from concurrent.futures import ThreadPoolExecutor
    jobs, keep = [], set()
    for fr in brands.values():
        for f in fr:
            if not f["photos"]: continue
            keep.add(f["id"])
            outs = [OUT + thumb_path(f["id"], f["photos"][0], w) for w in THUMB_W]
            if not all(os.path.exists(o) for o in outs): jobs.append((f["photos"][0], outs))
    def one(job):
        url, outs = job
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ginter-build"}), timeout=60).read()
            im = ImageOps.exif_transpose(Image.open(__import__("io").BytesIO(data)))
            im = im.convert("RGB")
            for w, o in zip(THUMB_W, outs):
                t = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                if t is not im: t = t.filter(ImageFilter.UnsharpMask(radius=0.6, percent=45, threshold=2))
                os.makedirs(os.path.dirname(o), exist_ok=True)
                t.save(o, "WEBP", quality=88, method=6)
            return 1
        except Exception as e:
            print(f"upozorenje: sličica {url}: {e}"); return 0
    with ThreadPoolExecutor(8) as ex:
        made = sum(ex.map(one, jobs))
    removed = 0
    if live and os.path.isdir(THUMB_DIR):  # okviri kojih više nema — brišu se njihove sličice
        import shutil
        for d in os.listdir(THUMB_DIR):
            if d not in keep:
                shutil.rmtree(os.path.join(THUMB_DIR, d)); removed += 1
    print(f"sličice: novih {made} od {len(jobs)}, obrisano {removed}")

make_thumbs(FR_BRANDS, FR_SRC == "Supabase")

def thumb_attrs(f):
    """src/srcset za karticu u listi: sličica ako postoji, inače original."""
    ph = f["photos"][0]
    t = [thumb_path(f["id"], ph, w) for w in THUMB_W]
    if all(os.path.exists(OUT + x) for x in t):
        return f'src="{t[0]}" srcset="{t[0]} 480w, {t[1]} 960w" sizes="(max-width: 760px) 94vw, 300px"'
    return f'src="{H.escape(ph)}"'
BRAND_PAGES = set(FR_BRANDS)
TODAY_D = __import__("datetime").date.today().isoformat()

def money(n, lang):
    return ks_price(int(round(n)), lang)

def price_html(f, lang):
    if f["is_sale"]:
        pct = round((1 - f["sale_price"] / f["price"]) * 100)
        return f'<s>{money(f["price"], lang)}</s>{money(f["sale_price"], lang)}<span class="pct">−{pct}%</span>'
    return money(f["price"], lang)

def fcard(f, lang, href, data=False):
    ph = f["photos"][0] if f["photos"] else ""
    alt = H.escape(f"{f['bname']} {f['model']}")
    img = f'<img {thumb_attrs(f)} alt="{alt}" loading="lazy" width="400" height="300">' if ph else ""
    if f.get("is_sold"): img += f'<span class="flabels-b"><span class="flabel flabel-sold">{H.escape(CAT[lang]["l_sold"])}</span></span>'
    kids = f'<span class="flabel flabel-kids">{H.escape(CAT[lang]["l_kids"])}</span>' if f.get("gender") == "deciji" else ""
    clip = " · " + H.escape(CAT[lang]["l_clip"]) if f.get("has_clip_on") and CAT[lang].get("l_clip") else ""
    flt = f' data-g="{H.escape(f.get("gender") or "")}"{" data-sale" if f["is_sale"] else ""}' if data else ""  # za filter na stranici brenda
    return (f'<a class="fcard{" fcard-sold" if f.get("is_sold") else ""}"{flt} href="{href}"><span class="fcard-ph">{img}</span><span class="fcard-txt">{kids}'
            f'<span class="fcard-brand">{H.escape(f["bname"])}</span> <span class="fcard-model">{H.escape(f["model"])}{clip}</span>'
            f'<span class="price">{price_html(f, lang)}</span></span></a>')

def spec_rows(f, lang):
    T = CAT[lang]; t = FS[lang]; r = [(T["s_code"], H.escape(str(f.get("code") or "")))]
    if f.get("gender") in t["g"]: r.append((t["s_gender"], t["g"][f["gender"]]))
    if f.get("material"): r.append((T["s_material"], H.escape(tv_py(f["material"], lang))))
    if f.get("color"): r.append((T["s_color"], H.escape(tv_py(f["color"], lang))))
    if f.get("size"): r.append((T["s_size"], f'{H.escape(f["size"])}<small>{H.escape(T["s_size_hint"])}</small>'))
    if f.get("category") == "suncani":
        lens = ", ".join(x for x in (tv_py(f.get("sun_lens_type"), lang), tv_py(f.get("sun_lens_material"), lang)) if x)
        if lens: r.append((T["s_lens"], H.escape(lens)))
        if f.get("polarized"): r.append((T["s_polar"], T["s_yes"]))
        if f.get("uv_protection"): r.append((T["s_uv"], H.escape(f["uv_protection"])))
        if f.get("filter_category") is not None: r.append((T["s_filter"], H.escape(str(f["filter_category"]))))
    if f.get("has_clip_on"): r.append((T["s_clip"], T["s_yes"]))
    kit = [x for x in (f.get("has_strap") and T["s_strap"], f.get("has_stoppers") and T["s_stoppers"]) if x]
    if kit: r.append((T["s_kit"], H.escape(", ".join(kit))))
    if f.get("is_antivandal") and T.get("l_antivandal"): r.append((T["l_antivandal"], T["s_yes"]))
    return "".join(f"<tr><td>{H.escape(k)}</td><td>{v}</td></tr>" for k, v in r)

def nested_vars(lang, depth, path):
    """Promenljive za stranicu na dubini depth ispod /okviri/ (brend: 2, model: 3)."""
    d, v = base_vars(lang); up = "../" * depth; root = ROOT[lang] + up
    v.update({**asset_vars(root), "ROOT": root, "HOME": up, "FRAMES_URL": up + "okviri/",
              "PRIVACY_URL": up + "privatnost/", "STELLEST_URL": up + "stellest/",
              "VX_URL": up + "progresivne-naocare/", "KS_URL": f"{up}{KS_SLUG}/",
              "KIDS_URL": up + "decije-naocare/", "SUN_URL": up + "suncane-naocare-sa-dioptrijom/", "RX_URL": f"{up}{RX_SLUG}/", "MAKE_URL": up + "izrada-naocara/",
              "FRAMES_ACTIVE": ' class="active"', "LANG_SWITCH": lang_switch(lang, root, path)})
    svc_nav(lang, v, up)
    v["SUB_CSS_LINK"] = v["SUB_CSS_LINK"] + "\n" + ST_CSS
    return d, v, up

def ld(*objs):
    return "\n".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + "</script>" for o in objs)

def crumbs_html(items):
    return '<nav class="fp-crumbs" aria-label="breadcrumb">' + " <span>/</span> ".join(
        f'<a href="{h}">{H.escape(n)}</a>' if h else f'<span aria-current="page">{H.escape(n)}</span>' for n, h in items) + "</nav>"

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}

def brand_is_sun(fr):
    return all(f.get("category") == "suncani" for f in fr)

def price_range(fr, lang):
    t = FS[lang]; lo = min(f["final"] for f in fr); hi = max(f["final"] for f in fr)
    return t["range_one"].format(lo=money(lo, lang)[:-4]) if lo == hi else t["range_many"].format(lo=money(lo, lang)[:-4], hi=money(hi, lang)[:-4])

def brand_links(lang, cur, up=""):
    """Blok linkova na stranice brendova (crawlable) — /okviri/ i stranice brendova."""
    if not FR_BRANDS: return ""
    t = FS[lang]
    items = "".join(f'<a class="fp-chip" href="{up}{s}/">{H.escape(fr[0]["bname"])} <small>{len(fr)}</small></a>'
                    for s, fr in sorted(FR_BRANDS.items(), key=lambda x: x[1][0]["bname"].lower()) if s != cur)
    head = t["other_brands"] if cur else t["brands_h"]
    return f'<section class="fp-brands"><div class="wrap"><span class="kicker">{head}</span><div class="fp-chips">{items}</div></div></section>'

# Filter na stranici brenda (Ana, 29.12.2026): za koga + akcija. Uniseks ulazi i u ženske i u muške, kao u katalogu.
BF_MIN = 6   # kod manjih brendova filter nije potreban
BF_GROUPS = (("zenski", "f_women", ("zenski", "uniseks")), ("muski", "f_men", ("muski", "uniseks")), ("deciji", "f_kids", ("deciji",)))

def brand_filter(lang, fr):
    T = CAT[lang]
    if len(fr) < BF_MIN: return ""
    opts = [(k, T[l], sum(f.get("gender") in g for f in fr)) for k, l, g in BF_GROUPS]
    opts = [o for o in opts if o[2]]
    n_sale = sum(f["is_sale"] for f in fr)
    chip = lambda a, txt, n, on=False: f'<button type="button" class="chip" {a} aria-pressed="{"true" if on else "false"}">{txt} <small>{n}</small></button>'
    html = ""
    if len(opts) > 1:
        html += chip('data-bf=""', T["f_all"], len(fr), True) + "".join(chip(f'data-bf="{k}"', l, n) for k, l, n in opts)
    if 0 < n_sale < len(fr):
        html += chip("data-bsale", T["f_sale"], n_sale)
    return f'\n  <div class="bf bf-{len(opts) + 1}" role="group" aria-label="{T["f_gender_all"]}">{html}</div>' if html else ""

BF_JS = """<script>
(()=>{
  const box=document.querySelector('.bf'); if(!box) return;
  const cards=[...document.querySelectorAll('.cat-grid .fcard')], none=document.getElementById('bfNone');
  const G={zenski:['zenski','uniseks'],muski:['muski','uniseks'],deciji:['deciji']};
  const tabs=[...box.querySelectorAll('[data-bf]')], sb=box.querySelector('[data-bsale]');
  const q=new URLSearchParams(location.search), keep=window.LANG_POS&&LANG_POS.st;
  let g=keep?keep.gender:q.get('pol'), sale=keep?keep.sale:q.get('akcija')==='1';
  if(!tabs.some(b=>b.dataset.bf===g)) g='';
  sale=!!(sale&&sb);
  const show=()=>{
    let n=0;
    cards.forEach(c=>{ const ok=(!g||G[g].includes(c.dataset.g))&&(!sale||'sale' in c.dataset); c.hidden=!ok; n+=ok; });
    none.hidden=n>0;
    tabs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.bf===g)); if(sb) sb.setAttribute('aria-pressed',sale);
  };
  box.addEventListener('click',e=>{
    const b=e.target.closest('button'); if(!b) return;
    if(b===sb) sale=!sale; else g=b.dataset.bf;
    show();
    // izbor ostaje u adresi — «nazad» sa stranice modela vraća isti filter
    const u=new URL(location.href);
    g?u.searchParams.set('pol',g):u.searchParams.delete('pol');
    sale?u.searchParams.set('akcija','1'):u.searchParams.delete('akcija');
    history.replaceState(null,'',u.pathname+u.search+u.hash);
  });
  window.CAT_STATE=()=>({gender:g,sale});
  show();
})();
</script>"""

def build_brand(lang, bslug, fr):
    t = FS[lang]; path = f"okviri/{bslug}"
    d, v, up = nested_vars(lang, 2, path)
    b = fr[0]["bname"]; sun = brand_is_sun(fr)
    stock = [f for f in fr if not f["is_sold"]] or fr; n = len(stock)
    fmt = dict(b=H.escape(b), n=plural(lang, n), num=n, range=price_range(stock, lang))
    raw = dict(fmt, b=b)  # title/description: običan tekst, escape se radi pri umetanju
    title = t["b_title_sun" if sun else "b_title_opt"].format(**raw)
    desc = t["b_desc"].format(**raw)
    url = f"{DOMAIN}{PATH[lang]}{path}/"
    cr = [(t["crumb_home"], up), (t["crumb_cat"], "../"), (b, None)]
    cards = "".join(fcard(f, lang, f'{f["slug"]}/', True) for f in fr)
    bf = brand_filter(lang, fr)
    if bf: cards += f'<p class="cat-msg" id="bfNone" hidden>{CAT[lang]["cat_empty"]}</p>'
    body = f"""<section class="sub-top"><div class="wrap">
  {crumbs_html(cr)}
  <span class="kicker">{t['crumb_cat']}</span>
  <h1 class="h-sec">{t['b_h_sun' if sun else 'b_h_opt'].format(**fmt)}</h1>
  <p class="lead fp-lead">{t['b_lead_sun' if sun else 'b_lead_opt'].format(**fmt)}</p>{bf}
</div></section>
<section class="cat-grid-sec"><div class="wrap"><div class="cat-grid">{cards}</div>
  <p class="fp-all"><a class="link-gold" href="../">{t['all_cat']}</a></p></div></section>
{brand_links(lang, bslug, "../")}
{ld(crumbs_ld([(t['crumb_home'], DOMAIN + PATH[lang]), (t['crumb_cat'], DOMAIN + PATH[lang] + 'okviri/'), (b, url)]),
    {"@context": "https://schema.org", "@type": "ItemList", "name": re.sub(r"<[^>]+>", "", title.split(" | ")[0]),
     "itemListElement": [{"@type": "ListItem", "position": i, "url": url + f["slug"] + "/"} for i, f in enumerate(fr, 1)]})}"""
    v.update({"SUB_TITLE": H.escape(title, quote=False), "SUB_DESC": H.escape(desc), "BODY": body, "SUB_SCRIPT": ST_JS + ("\n" + BF_JS if bf else "") + f'\n<script src="{v["ROOT"]}assets/lista.js?v={ASSET_V}"></script>'})
    v["SUB_SEO"] = sub_seo(lang, path, title, desc, img_url=fr[0]["photos"][0] if fr[0]["photos"] else None)
    return render(SUB_TPL, v)

def frame_text(f, lang):
    return f.get("desc_" + lang) or f.get("desc_sr") or ""

FP_ZOOM = '<span class="fm-zoom" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21M10.5 7.5v6M7.5 10.5h6"/></svg></span>'
FP_JS = """<script>
(()=>{
  const im=[...document.querySelectorAll('.fp-ph img')]; if(!im.length) return;
  const Z=OGZoom(()=>im,n=>{ const s=im[n].closest('.fp-photos'); if(s.scrollWidth>s.clientWidth) s.scrollTo({left:im[n].parentElement.offsetLeft-im[0].parentElement.offsetLeft,behavior:'instant'}); });
  im.forEach(i=>i.parentElement.addEventListener('click',()=>Z.openZoom(i.src,i.alt)));
  addEventListener('popstate',()=>{ const s=history.state||{}; if(!s.lb) Z.hideZoom(); else if(!Z.lb.classList.contains('open')) Z.showZoom(s.lb,s.alt); });
  document.addEventListener('keydown',e=>{ if(e.key==='Escape') Z.closeZoom(); });
})();
</script>"""

def build_frame(lang, f, fr):
    t = FS[lang]; T = CAT[lang]; path = f"okviri/{f['bslug']}/{f['slug']}"
    d, v, up = nested_vars(lang, 3, path)
    sun = f.get("category") == "suncani"; kind = t["kind_sun" if sun else "kind_opt"]
    b, m = f["bname"], f["model"]; price = money(f["final"], lang)
    attrs = ", ".join(x for x in (tv_py(f.get("color"), lang), tv_py(f.get("material"), lang), f.get("size") or "") if x)
    title = t["p_title"].format(b=b, m=m, kind=kind, price=price)
    desc = t["p_desc"].format(b=b, m=m, kind=kind, price=price, attrs=(", " + attrs) if attrs else "")
    url = f"{DOMAIN}{PATH[lang]}{path}/"
    ph = f["photos"]; alt = H.escape(f"{b} {m}")
    lazy = ['fetchpriority="high"'] + ['loading="lazy"'] * max(0, len(ph) - 1)
    num = lambda i: f" — {i + 1}" if len(ph) > 1 else ""
    photos = "".join(f'<button type="button" class="fp-ph"><img src="{H.escape(p)}" alt="{alt}{num(i)}" {lazy[i]} width="1200" height="900">{FP_ZOOM}</button>' for i, p in enumerate(ph))
    new = f.get("new_until") and str(f["new_until"]) >= TODAY_D
    sold = f["is_sold"]
    more = [x for x in fr if x is not f][:8]
    more_html = (f"""<section><div class="wrap">
  <h2 class="h-sec fp-more-h">{t['more_h'].format(b=H.escape(b))}</h2>
  <div class="cat-grid fp-more">{''.join(fcard(x, lang, f'../{x["slug"]}/') for x in more)}</div>
  <p class="fp-all"><a class="link-gold" href="../">{t['all_brand'].format(b=H.escape(b))}</a></p>
</div></section>""" if more else "")
    reason = ""
    if f.get("discount_type") == "ucenjeno" and f.get("discount_reason"):
        reason = f'<p class="fm-reason">{H.escape(T["s_reason"])}: {H.escape((lang != "sr" and f.get("discount_reason_" + lang)) or tv_py(f["discount_reason"], lang))}</p>'
    tel = f"tel:{PHONE_TEL}"
    cr = [(t["crumb_home"], up), (t["crumb_cat"], "../../"), (b, "../"), (m, None)]
    body = f"""<section class="sub-top fp-top"><div class="wrap">
  {crumbs_html(cr)}
  <div class="fp-grid">
    <div class="fp-photos{" fp-multi" if len(ph) > 1 else ""}">{photos}</div>
    <div class="fp-info">
      {f'<span class="flabel flabel-kids">{H.escape(T["l_kids"])}</span>' if f.get('gender') == 'deciji' else ''}<span class="kicker">{H.escape(T['l_sun'] if sun else T['l_optical'])}{' · ' + H.escape(T['l_kids']) if f.get('gender') == 'deciji' else ''}{' · ' + H.escape(T['l_sold']) if sold else (' · ' + t['s_new'] if new else '')}</span>
      <h1 class="fp-h">{H.escape(b)} <span class="fm-model">{H.escape(m)}</span></h1>
      <span class="price fp-price">{price_html(f, lang)}</span>
      {f'<p class="fm-desc">{H.escape(frame_text(f, lang))}</p>' if frame_text(f, lang) else ''}
      {reason}
      <table class="spec">{spec_rows(f, lang)}</table>
      <div class="st-btns"><a href="../../?rez#{f['id']}" rel="nofollow" class="btn dark"><span>{H.escape(T['o_btn']) if sold else t['btn_reserve']}</span></a><a href="{tel}" class="btn"><span>{t['btn_call']}<span class="hide-sm"> · {PHONE_DISPLAY}</span></span></a></div>
    </div>
  </div>
</div></section>
<section class="st-panel"><div class="wrap st-text">
  <h2 class="h-sec">{t['p_buy_h']}</h2>
  <p>{H.escape(T['o_note'] + ' ' + T['o_hold']) if sold else H.escape(t['p_buy_sun' if sun else 'p_buy_opt'].format(b=b, m=m))}</p>
</div></section>
<div class="fp-bar"><a href="../../?rez#{f['id']}" rel="nofollow" class="fp-bar-r">{H.escape(T['o_btn']) if sold else t['btn_reserve']}</a><a href="{tel}" class="fp-bar-c">{t['btn_call']}</a></div>
{more_html}
{ld(crumbs_ld([(t['crumb_home'], DOMAIN + PATH[lang]), (t['crumb_cat'], DOMAIN + PATH[lang] + 'okviri/'), (b, DOMAIN + PATH[lang] + 'okviri/' + f['bslug'] + '/'), (m, url)]), frame_schema(f, lang, url, kind))}"""
    v.update({"SUB_TITLE": H.escape(title, quote=False), "SUB_DESC": H.escape(desc), "BODY": body,
              "SUB_SCRIPT": f'<script src="{v["ROOT"]}assets/zoom.js?v={ASSET_V}"></script>\n' + FP_JS})
    v["SUB_SEO"] = sub_seo(lang, path, title, desc, img_url=ph[0] if ph else None)
    return render(SUB_TPL, v)

def frame_schema(f, lang, url, kind):
    p = {"@context": "https://schema.org", "@type": "Product", "name": f"{f['bname']} {f['model']}",
         "sku": str(f.get("code") or f["id"][:8]), "brand": {"@type": "Brand", "name": f["bname"]},
         "category": kind, "url": url, "description": frame_text(f, lang) or f"{f['bname']} {f['model']}",
         "offers": {"@type": "Offer", "price": f"{f['final']:.0f}", "priceCurrency": "RSD", "url": url,
                    "availability": "https://schema.org/BackOrder" if f["is_sold"] else "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition",
                    "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "RS", "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted"},
                    "seller": {"@type": "Optician", "name": "Optika Ginter", "url": DOMAIN + "/"}}}
    if f["photos"]: p["image"] = f["photos"]
    if f.get("color"): p["color"] = tv_py(f["color"], lang)
    if f.get("material"): p["material"] = tv_py(f["material"], lang)
    return p

def write_frame_pages():
    """Briše stare podfoldere /okviri/*/ (prodati modeli nestaju) i pravi nove. Vraća listu putanja za sitemap."""
    if not FR_BRANDS: return []
    paths = []
    for l in LANGS:
        base = OUT + PATH[l] + "okviri/"
        for name in os.listdir(base):
            if os.path.isdir(base + name): shutil.rmtree(base + name)
        for bs, fr in FR_BRANDS.items():
            os.makedirs(base + bs, exist_ok=True)
            open(base + bs + "/index.html", "w", encoding="utf-8").write(build_brand(l, bs, fr))
            for f in fr:
                os.makedirs(base + bs + "/" + f["slug"], exist_ok=True)
                open(base + bs + "/" + f["slug"] + "/index.html", "w", encoding="utf-8").write(build_frame(l, f, fr))
    for bs, fr in FR_BRANDS.items():
        paths.append(f"okviri/{bs}/")
        paths += [f"okviri/{bs}/{f['slug']}/" for f in fr]
    return paths

# Stare adrese → nove (putanje posle /okviri/). GitHub Pages nema serversku 301, pa je ovo stranica sa trenutnim prelazom.
OLD_URLS = {
    "az/": "az-kids/",
    "az/9926b-60ab6d/": "az-kids/9926b-60ab6d/",
    "ray-ban/rb7199-5204-75bf39/": "ray-ban/rb-7199-5204-e745b6/",
    # 26.12.2026: u nazivu modela bila ćirilična slova (С, М)
    "natuwe-co/022-07-ca1cc6/": "natuwe-co/022-c07-ca1cc6/",
    "natuwe-co/8009-5-4d57b0/": "natuwe-co/8009-c5-4d57b0/",
    "pavli/8202-5-0dd1be/": "pavli/m-8202-c5-0dd1be/",
}

def write_redirects():
    """Ako novog modela više nema — vodi na stranicu brenda, pa na ceo katalog. Nije u sitemap-u."""
    if not FR_BRANDS: return
    for l in LANGS:
        base = OUT + PATH[l] + "okviri/"
        for old, new in OLD_URLS.items():
            if os.path.exists(base + old + "index.html"): continue
            while new and not os.path.exists(base + new + "index.html"):
                new = new.rstrip("/").rpartition("/")[0]; new = new + "/" if new else ""
            url = f"{DOMAIN}{PATH[l]}okviri/{new}"
            os.makedirs(base + old, exist_ok=True)
            open(base + old + "index.html", "w", encoding="utf-8").write(
                f'<!DOCTYPE html>\n<html lang="{l}"><head><meta charset="utf-8"><title>Optika Ginter</title>'
                f'<link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0; url={url}"></head>'
                f'<body><a href="{url}">{url}</a></body></html>\n')

STORE_CODE = "GINTER1"  # mora da se poklapa sa "Store code" u Google Business Profile

FEED_TXT = {
    "sr": {"sun": "sunčane naočare", "opt": "okvir za naočare", "pt_sun": "Sunčane naočare", "pt_opt": "Okviri za naočare",
           "title": "Optika Ginter — okviri i sunčane naočare", "desc": "Katalog Optike Ginter, Novi Sad"},
    "en": {"sun": "sunglasses", "opt": "eyeglass frame", "pt_sun": "Sunglasses", "pt_opt": "Eyeglass frames",
           "title": "Optika Ginter — frames and sunglasses", "desc": "Optika Ginter catalogue, Novi Sad"},
}
FEED_FILES = {"sr": "products.xml", "en": "products-en.xml"}

def write_feed():
    """Google Merchant Center: besplatni oglasi — /products.xml (sr) i /products-en.xml (en; Merchant Center ne nudi srpski)."""
    if not FR_BRANDS: return 0
    X = lambda s: H.escape(str(s), quote=False)
    fid = lambda f: f"{X(f.get('code') or f['id'][:8])}-{f['id'][:6]}"
    n = 0
    for lang, fname in FEED_FILES.items():
        T = FEED_TXT[lang]; items = []
        for bs, fr in sorted(FR_BRANDS.items()):
            for f in fr:
                if not f["photos"]: continue  # Google odbija proizvode bez slike
                sun = f.get("category") == "suncani"
                url = f"{DOMAIN}{PATH[lang]}okviri/{bs}/{f['slug']}/"
                title = f"{f['bname']} {f['model']} — {T['sun'] if sun else T['opt']}"
                g = {"zenski": "female", "muski": "male"}.get(f.get("gender"), "unisex")
                parts = [f"<g:id>{fid(f)}</g:id>", f"<title>{X(title)}</title>",
                         f"<description>{X(frame_text(f, lang) or title)}</description>", f"<link>{url}</link>",
                         f"<g:availability>{'out_of_stock' if f['is_sold'] else 'in_stock'}</g:availability>", "<g:condition>new</g:condition>",
                         f"<g:price>{f['price']:.0f} RSD</g:price>", f"<g:brand>{X(f['bname'])}</g:brand>",
                         "<g:identifier_exists>no</g:identifier_exists>",
                         f"<g:google_product_category>{X('Apparel & Accessories > Clothing Accessories > Sunglasses' if sun else 'Health & Beauty > Personal Care > Vision Care > Eyeglasses')}</g:google_product_category>",
                         f"<g:product_type>{X((T['pt_sun'] if sun else T['pt_opt']) + ' > ' + f['bname'])}</g:product_type>",
                         f"<g:gender>{g}</g:gender>", f"<g:age_group>{'kids' if f.get('gender') == 'deciji' else 'adult'}</g:age_group>"]
                if f["is_sale"]: parts.append(f"<g:sale_price>{f['sale_price']:.0f} RSD</g:sale_price>")
                parts.append(f"<g:image_link>{X(f['photos'][0])}</g:image_link>")
                parts += [f"<g:additional_image_link>{X(p)}</g:additional_image_link>" for p in f["photos"][1:10]]
                if f.get("color"): parts.append(f"<g:color>{X(tv_py(f['color'], lang))}</g:color>")
                if f.get("material"): parts.append(f"<g:material>{X(tv_py(f['material'], lang))}</g:material>")
                items.append("<item>" + "".join(parts) + "</item>")
        open(OUT + "/" + fname, "w", encoding="utf-8").write(
            '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel>\n'
            f"<title>{X(T['title'])}</title><link>{DOMAIN}{PATH[lang]}</link><description>{X(T['desc'])}</description>\n"
            + "\n".join(items) + "\n</channel></rss>\n")
        n = len(items)
    # Lokalni inventar (besplatni lokalni oglasi — kupovina u salonu, bez online plaćanja)
    loc = []
    for bs, fr in sorted(FR_BRANDS.items()):
        for f in fr:
            if not f["photos"] or f["is_sold"]: continue  # u salonu samo ono što je na stanju
            lp = [f"<g:id>{fid(f)}</g:id>", f"<g:store_code>{STORE_CODE}</g:store_code>",
                  "<g:availability>in_stock</g:availability>", f"<g:price>{f['price']:.0f} RSD</g:price>"]
            if f["is_sale"]: lp.append(f"<g:sale_price>{f['sale_price']:.0f} RSD</g:sale_price>")
            loc.append("<item>" + "".join(lp) + "</item>")
    open(OUT + "/local-inventory.xml", "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel>\n'
        f"<title>Optika Ginter — lokalni inventar</title><link>{DOMAIN}/</link><description>Dostupno u salonu, Trg Republike 25, Novi Sad</description>\n"
        + "\n".join(loc) + "\n</channel></rss>\n")
    return n

os.makedirs(OUT + "/assets", exist_ok=True)
open(OUT + "/assets/site.css", "w", encoding="utf-8").write(SITE_CSS + "\n")
open(OUT + "/assets/logos.svg", "w", encoding="utf-8").write(SPRITE)
open(OUT + "/assets/favicon.svg", "w", encoding="utf-8").write(fav)
open(OUT + "/assets/catalog.css", "w", encoding="utf-8").write(CAT_CSS)
open(OUT + "/assets/catalog.js", "w", encoding="utf-8").write(CAT_JS)
open(OUT + "/assets/lista.js", "w", encoding="utf-8").write(open(f"{BASE}/lista.js", encoding="utf-8").read())
open(OUT + "/assets/zoom.js", "w", encoding="utf-8").write(open(f"{BASE}/zoom.js", encoding="utf-8").read())
open(OUT + "/404.html", "w", encoding="utf-8").write(page_404())
open(OUT + "/assets/kontakt.js", "w", encoding="utf-8").write(open(f"{BASE}/kontakt.js", encoding="utf-8").read())
open(OUT + "/assets/recept.js", "w", encoding="utf-8").write(open(f"{BASE}/recept.js", encoding="utf-8").read())
for l in LANGS:
    p = OUT + PATH[l]; os.makedirs(p, exist_ok=True)
    open(p + "index.html", "w", encoding="utf-8").write(build(l))
    for slug in SUB_PAGES:
        os.makedirs(p + slug, exist_ok=True)
        open(p + slug + "/index.html", "w", encoding="utf-8").write(build_sub(l, slug))
import datetime
TODAY = datetime.date.today().isoformat()
FRAME_PATHS = write_frame_pages()
write_redirects()
FEED_N = write_feed()
urls = "\n".join(f"  <url><loc>{DOMAIN}{PATH[l]}{s}</loc><lastmod>{TODAY}</lastmod>" + "".join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{DOMAIN}{PATH[a]}{s}"/>' for a in LANGS) + "</url>" for s in ["", "okviri/", "progresivne-naocare/", "stellest/", KS_SLUG + "/", RX_SLUG + "/", "privatnost/"] + [s + "/" for s in INFO_SLUGS] + FRAME_PATHS for l in LANGS)
open(OUT + "/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}\n</urlset>\n')
open(OUT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
print(f"ok — okviri: {FR_SRC}, brendova {len(FR_BRANDS)}, modela {sum(len(x) for x in FR_BRANDS.values())}, stranica modela/brendova {len(FRAME_PATHS) * len(LANGS)}, feed {FEED_N}")
