# ZASTARELO (2026-12-04): veličina, lice, most, drške, preporuke stakala i težina se više NE pišu u opis (Anna). Važeća pravila: ginter-crm js/catalog-desc.js. Ne pokretati ponovo.
# Nova, tehnička opisa okvira (4 jezika). Ulaz: frames.json (snimak iz sajta). Izlaz: desc_new.json
# Struktura: uvod (brend, model, za koga, materijal) + svojstva materijala + veličina + postojeći dodaci
# (sunčana sočiva, klip, traka, stoperi, antivandal — iz starog opisa, bez prvog rečenice).
import json, re, sys

L = ["sr", "hu", "en", "ru"]
BRAND_NAME = {"INVU": "INVU", "AZ": "AZ", "NATUWE&CO": "Natuwe&Co", "DSQUARED2": "Dsquared2"}
def bname(b):
    if b in BRAND_NAME: return BRAND_NAME[b]
    return " ".join("-".join(p[:1].upper() + p[1:].lower() for p in w.split("-")) for w in b.split())

def mat_key(m):
    m = (m or "").strip().lower()
    if m in ("titan", "titanium"): return "titan"
    if m.startswith("gumiran"): return "rubber"
    if m == "tr90": return "tr90"
    if m in ("metal", "plastika", "kombinovani"): return m
    return None

# uvod: optički okvir
G_OPT = {
 "sr": {"muski": "muški okvir za naočare", "zenski": "ženski okvir za naočare", "deciji": "dečiji okvir za naočare", "uniseks": "uniseks okvir za naočare"},
 "hu": {"muski": "férfi szemüvegkeret", "zenski": "női szemüvegkeret", "deciji": "gyerek szemüvegkeret", "uniseks": "uniszex szemüvegkeret"},
 "en": {"muski": "men's eyeglass frame", "zenski": "women's eyeglass frame", "deciji": "children's eyeglass frame", "uniseks": "unisex eyeglass frame"},
 "ru": {"muski": "мужская оправа", "zenski": "женская оправа", "deciji": "детская оправа", "uniseks": "оправа унисекс"},
}
M_OPT = {  # dodatak uz uvod
 "sr": {"metal": " od metala", "plastika": " od plastike", "titan": " od titana", "kombinovani": " od kombinacije metala i plastike", "tr90": " od materijala TR90", "rubber": " od gumirane plastike"},
 "hu": {"metal": " fémből", "plastika": " műanyagból", "titan": " titánból", "kombinovani": " fém és műanyag kombinációjából", "tr90": " TR90 anyagból", "rubber": " gumírozott műanyagból"},
 "en": {"metal": " in metal", "plastika": " in plastic", "titan": " in titanium", "kombinovani": " in metal and plastic", "tr90": " in TR90", "rubber": " in rubberized plastic"},
 "ru": {"metal": " из металла", "plastika": " из пластика", "titan": " из титана", "kombinovani": " из металла и пластика", "tr90": " из TR90", "rubber": " из прорезиненного пластика"},
}
G_SUN = {
 "sr": {"muski": "muške sunčane naočare", "zenski": "ženske sunčane naočare", "deciji": "dečije sunčane naočare", "uniseks": "uniseks sunčane naočare"},
 "hu": {"muski": "férfi napszemüveg", "zenski": "női napszemüveg", "deciji": "gyerek napszemüveg", "uniseks": "uniszex napszemüveg"},
 "en": {"muski": "men's sunglasses", "zenski": "women's sunglasses", "deciji": "children's sunglasses", "uniseks": "unisex sunglasses"},
 "ru": {"muski": "мужские солнцезащитные очки", "zenski": "женские солнцезащитные очки", "deciji": "детские солнцезащитные очки", "uniseks": "солнцезащитные очки унисекс"},
}
M_SUN = {
 "sr": {"metal": ", metalni okvir", "plastika": ", plastični okvir", "titan": ", okvir od titana", "kombinovani": ", kombinovani okvir (metal i plastika)", "tr90": ", okvir od TR90", "rubber": ", okvir od gumirane plastike"},
 "hu": {"metal": " fémkerettel", "plastika": " műanyag kerettel", "titan": " titánkerettel", "kombinovani": " kombinált (fém és műanyag) kerettel", "tr90": " TR90 kerettel", "rubber": " gumírozott műanyag kerettel"},
 "en": {"metal": " with a metal frame", "plastika": " with a plastic frame", "titan": " with a titanium frame", "kombinovani": " with a metal-and-plastic frame", "tr90": " with a TR90 frame", "rubber": " with a rubberized plastic frame"},
 "ru": {"metal": " в металлической оправе", "plastika": " в пластиковой оправе", "titan": " в титановой оправе", "kombinovani": " в комбинированной оправе (металл и пластик)", "tr90": " в оправе из TR90", "rubber": " в прорезиненной оправе"},
}
DASH = {"sr": " — ", "hu": " – ", "en": " — ", "ru": " — "}

MAT = {
 "titan": {
  "sr": "Titan je znatno lakši od čelika pri sličnoj čvrstoći i ne korodira od znoja. Okvir ima veliku rezervu čvrstoće, dugo zadržava oblik i hipoalergen je, pa odgovara i osetljivoj koži.",
  "hu": "A titán hasonló szilárdság mellett jóval könnyebb az acélnál, és az izzadság sem korrodálja. A keret nagy szilárdsági tartalékkal bír, sokáig megtartja a formáját, és hipoallergén, így érzékeny bőrre is alkalmas.",
  "en": "Titanium is much lighter than steel at similar strength and does not corrode from sweat. The frame has a large strength margin, keeps its shape for a long time and is hypoallergenic, so it also suits sensitive skin.",
  "ru": "Титан заметно легче стали при сопоставимой прочности и не корродирует от пота. У оправы большой запас прочности, она долго держит форму и гипоаллергенна — подходит и для чувствительной кожи."},
 "metal": {
  "sr": "Metalni okvir ima tanak profil i malu težinu. Most i drške se mogu precizno podesiti prema obliku lica i nosa.",
  "hu": "A fémkeret vékony profilú és könnyű. A híd és a szárak pontosan az arc és az orr formájához igazíthatók.",
  "en": "The metal frame has a slim profile and low weight. The bridge and temples can be adjusted precisely to the shape of the face and nose.",
  "ru": "Металлическая оправа с тонким профилем и небольшим весом. Переносицу и заушники можно точно подогнать по форме лица и носа."},
 "plastika": {
  "sr": "Plastični okvir je stabilan i dobro podnosi svakodnevno nošenje. Deblji obod skriva ivicu stakla, što je prednost kod jače dioptrije.",
  "hu": "A műanyag keret stabil, és jól bírja a mindennapi viselést. A vastagabb keretperem elrejti a lencse szélét, ami erősebb dioptriánál előny.",
  "en": "The plastic frame is stable and stands up well to everyday wear. The thicker rim hides the lens edge, an advantage with stronger prescriptions.",
  "ru": "Пластиковая оправа устойчива и хорошо переносит ежедневную носку. Более толстый ободок скрывает край линзы — это плюс при высоких диоптриях."},
 "kombinovani": {
  "sr": "Plastični delovi daju okviru stabilnost i skrivaju ivicu stakla, a metalni smanjuju težinu.",
  "hu": "A műanyag részek stabilitást adnak a keretnek és elrejtik a lencse szélét, a fém részek csökkentik a súlyt.",
  "en": "The plastic parts give the frame stability and hide the lens edge, while the metal parts reduce the weight.",
  "ru": "Пластиковые элементы придают оправе устойчивость и скрывают край линзы, металлические снижают вес."},
 "tr90": {
  "sr": "TR90 je elastičan termoplastični materijal: okvir je lagan, savija se bez lomljenja i vraća u prvobitni oblik.",
  "hu": "A TR90 rugalmas, hőre lágyuló anyag: a keret könnyű, törés nélkül hajlik, és visszanyeri eredeti formáját.",
  "en": "TR90 is a flexible thermoplastic: the frame is light, bends without breaking and returns to its original shape.",
  "ru": "TR90 — эластичный термопластик: оправа лёгкая, гнётся без поломки и возвращается к исходной форме."},
}
MAT_SUN = {  # za sunčane: bez rečenice o ivici stakla
 "metal": {"sr": "Metalni okvir je tanak i lagan.", "hu": "A fémkeret vékony és könnyű.", "en": "The metal frame is slim and light.", "ru": "Металлическая оправа тонкая и лёгкая."},
 "plastika": {"sr": "Plastični okvir je stabilan i dobro podnosi svakodnevno nošenje.", "hu": "A műanyag keret stabil, és jól bírja a mindennapi viselést.", "en": "The plastic frame is stable and stands up well to everyday wear.", "ru": "Пластиковая оправа устойчива и хорошо переносит ежедневную носку."},
}

SIZE = {
 "sr": ("Veličina {a}-{b}-{c}: širina stakla {a} mm odgovara {f} licu.", {"n": "užem", "m": "srednjem", "w": "širem"}, "Veličina {a}-{b}-{c}."),
 "hu": ("Méret: {a}-{b}-{c}; a {a} mm-es lencseszélesség {f} archoz illik.", {"n": "keskenyebb", "m": "közepes", "w": "szélesebb"}, "Méret: {a}-{b}-{c}."),
 "en": ("Size {a}-{b}-{c}: a {a} mm lens width suits a {f} face.", {"n": "narrower", "m": "medium", "w": "wider"}, "Size {a}-{b}-{c}."),
 "ru": ("Размер {a}-{b}-{c}: ширина линзы {a} мм подходит для {f} лица.", {"n": "узкого", "m": "среднего", "w": "широкого"}, "Размер {a}-{b}-{c}."),
}
SMALL_LENS = {
 "sr": "Manja širina stakla je prednost kod jače minus dioptrije: ivice stakla ostaju tanje.",
 "hu": "A kisebb lencseszélesség erős mínusz dioptriánál előny: a lencse széle vékonyabb marad.",
 "en": "A smaller lens width helps with strong minus prescriptions: the lens edges stay thinner.",
 "ru": "Небольшая ширина линзы — плюс при высокой миопии: края линз остаются тоньше."}
BIG_LENS = {
 "sr": "Kod jače dioptrije za ovu širinu preporučujemo stanjena stakla (indeks 1,67 ili veći).",
 "hu": "Erősebb dioptriánál ehhez a szélességhez vékonyított lencsét javaslunk (1,67-es vagy nagyobb törésmutató).",
 "en": "With a stronger prescription we recommend thinned lenses (index 1.67 or higher) for this width.",
 "ru": "При высоких диоптриях для такой ширины рекомендуем утончённые линзы (индекс 1,67 и выше)."}
BRIDGE = {
 "sr": ("Most od {b} mm je uži, za uži koren nosa.", "Most od {b} mm je širi, za širi koren nosa."),
 "hu": ("A {b} mm-es híd keskenyebb, keskenyebb orrnyereghez való.", "A {b} mm-es híd szélesebb, szélesebb orrnyereghez való."),
 "en": ("The {b} mm bridge is narrow, for a narrower nose bridge.", "The {b} mm bridge is wide, for a wider nose bridge."),
 "ru": ("Мост {b} мм узкий — для узкой переносицы.", "Мост {b} мм широкий — для широкой переносицы.")}
TEMPLE = {"sr": "Drške od {c} mm su duže od standardnih.", "hu": "A {c} mm-es szárak a szokásosnál hosszabbak.",
          "en": "The {c} mm temples are longer than standard.", "ru": "Заушники {c} мм длиннее стандартных."}

# stari uvod (iz CRM generatora) — skida se, ostatak (dodaci) se zadržava
OLD_INTRO = {
 "sr": [r"^.*? je medicinski okvir pogodan za višekratnu ugradnju dioptrijskih sočiva\.\s*", r"^.*? su sunčane naočare za svakodnevnu zaštitu očiju od jakog svetla\.\s*", r"^.*? su dečije sunčane naočare koje štite osetljive oči deteta od sunca\.\s*"],
 "hu": [r"^.*? – gyógyászati szemüvegkeret, amelybe a dioptriás lencsék többször is beépíthetők\.\s*", r"^.*? – napszemüveg a szem mindennapi védelmére az erős fény ellen\.\s*", r"^.*? – gyermek napszemüveg, amely óvja a gyermek érzékeny szemét a naptól\.\s*"],
 "en": [r"^.*? is a medical optical frame suitable for repeated fitting of corrective lenses\.\s*", r"^.*? are sunglasses for everyday protection from bright light\.\s*", r"^.*? are children's sunglasses that protect sensitive young eyes from the sun\.\s*"],
 "ru": [r"^.*? — медицинская оправа, подходящая для многократной установки диоптрийных линз\.\s*", r"^.*? — солнцезащитные очки для ежедневной защиты глаз от яркого света\.\s*", r"^.*? — детские солнцезащитные очки, которые берегут чувствительные глаза ребёнка от солнца\.\s*"],
}

def tail(old, lang):
    old = (old or "").strip()
    if not old: return ""
    for p in OLD_INTRO[lang]:
        m = re.match(p, old, flags=re.S)
        if m: return old[m.end():].strip()
    return None  # ručno pisan opis — ne diramo

def build(f, lang):
    sun = f["category"] == "suncani"; g = f.get("gender") or "uniseks"; mk = mat_key(f.get("material"))
    name = f"{bname(f['brand'])} {f['model']}".strip()
    if sun:
        intro = name + DASH[lang] + G_SUN[lang][g] + (M_SUN[lang].get(mk, "") if mk and mk != "rubber" else "") + "."
    else:
        intro = name + DASH[lang] + G_OPT[lang][g] + (M_OPT[lang].get(mk, "") if mk and mk != "rubber" else "") + "."
    parts = [intro]
    if mk and mk != "rubber":
        src = MAT_SUN if sun and mk in MAT_SUN else MAT
        if mk in src: parts.append(src[mk][lang])
    m = re.fullmatch(r"\s*(\d{2})\s*[-–]\s*(\d{2})\s*[-–]\s*(\d{3})\s*", f.get("size") or "")
    if m:
        a, b, c = map(int, m.groups())
        t, fc, plain = SIZE[lang]
        if g == "deciji": parts.append(plain.format(a=a, b=b, c=c))
        else: parts.append(t.format(a=a, b=b, c=c, f=fc["n" if a <= 49 else "w" if a >= 55 else "m"]))
        if not sun and g != "deciji" and a <= 50: parts.append(SMALL_LENS[lang])
        if not sun and a >= 56: parts.append(BIG_LENS[lang])
        if b <= 15: parts.append(BRIDGE[lang][0].format(b=b))
        elif b >= 21: parts.append(BRIDGE[lang][1].format(b=b))
        if c >= 150: parts.append(TEMPLE[lang].format(c=c))
    return " ".join(parts)

if __name__ == "__main__":
    rows = json.load(open(sys.argv[1], encoding="utf-8"))
    out, skipped = [], []
    for f in rows:
        tails = {l: tail(f.get("desc_" + l), l) for l in L}
        if any(t is None for t in tails.values()):
            skipped.append(f"{f['brand']} {f['model']}"); continue
        out.append({"id": f["id"], **{"desc_" + l: (build(f, l) + (" " + tails[l] if tails[l] else "")).strip() for l in L}})
    json.dump(out, open("desc_new.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("novo:", len(out), "preskočeno (ručni opis):", len(skipped), skipped[:10])
