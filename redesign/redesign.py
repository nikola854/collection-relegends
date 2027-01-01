# -*- coding: utf-8 -*-
# Redesign collection.relegends.cz (vsechny jazyky):
#  - uvod jako rozcestnik serii (hlavicka s budikem Legacy 02, cesta serii, karta s autem, cena karet)
#  - Founders Series na vlastni strance /founders-series/
#  - Series 02: zebricek sedmi urovni, ctyri kapitoly, odkaz na checklist
#  - checklist aut a urovni /series-02/checklist/
# Spousti se po series-02/build.py:  python3 redesign/redesign.py site
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "series-02"))
from strings import S, LANGS, PREFIX  # noqa: E402
from strings2 import H, ZONE  # noqa: E402
import texts  # noqa: E402
import texts_es  # noqa: E402,F401

site = sys.argv[1]
for _l in LANGS:
    S[_l] = dict(S[_l], **H[_l])
B = "https://collection.relegends.cz"
LEFT, TOTAL, SHOP = texts.LEGACY_LEFT, texts.LEGACY_TOTAL, texts.SHOP_TICKET

def must(s, a, b, n=1):
    if s.count(a) != n:
        sys.exit("anchor %r found %d times, expected %d" % (a[:80], s.count(a), n))
    return s.replace(a, b)

def sub1(pattern, repl, s, what):
    s2, n = re.subn(pattern, repl, s, count=1, flags=re.S)
    if n != 1: sys.exit("not found: " + what)
    return s2

def section(s, start):
    a = s.find(start)
    if a < 0: sys.exit("section not found: " + start)
    return a, s.index("</section>", a) + len("</section>")

def url(l, sub): return PREFIX[l] + sub
def fpath(l, sub): return os.path.join(site, (PREFIX[l] + sub).lstrip("/"), "index.html")
def read(p): return open(p, encoding="utf-8").read()
def localize_en_shop(s):
    # EN storefront: fixed EUR presale prices, not a conversion of historic Series 01 sales.
    replacements = {
        "CZK 2,988": "€120",
        "CZK 999": "€40",
        "999 CZK": "€40",
        "Prices include VAT. The presale runs through our Czech e-shop.":
            "Prices include VAT. EU delivery outside Czechia and Slovakia costs €10 per order.",
        "https://shop.relegends.cz/p/ticket-series-02":
            "https://shop.relegends.cz/en/p/ticket-series-02",
        'href="https://shop.relegends.cz/"': 'href="https://shop.relegends.cz/en/"',
        "https://shop.relegends.cz/obchodni-podminky":
            "https://shop.relegends.cz/en/terms-and-conditions",
    }
    for old, new in replacements.items():
        s = s.replace(old, new)
    return s


def write(p, s):
    if os.path.relpath(p, site).split(os.sep)[0] == "en":
        s = localize_en_shop(s)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

def set_all_d(s, key, vals):
    i = s.index("const D = ") + len("const D = ")
    D, end = json.JSONDecoder().raw_decode(s[i:])
    for l in LANGS:
        if l in D: D[l][key] = vals[l]
    return s[:i] + json.dumps(D, ensure_ascii=False) + s[i + end:]

def set_nav(s, links, panel):
    s = sub1(r'<div class="nav-links">.*?</div>', lambda m: '<div class="nav-links">' + links + '</div>', s, "nav-links")
    m = re.search(r'(<div class="wrap nav-panel" id="navPanel" hidden>)(.*?)(<div class="panel-lang">)', s, re.S)
    if not m: sys.exit("nav panel not found")
    return s[:m.start(2)] + panel + "\n    " + s[m.end(2):]

def panel_links(items):
    return "".join('<a href="%s"><span>%s</span> <span class="pn">%s</span></a>' % it for it in items)

def retarget_links(s, sub):
    """canonical, alternate, og:url a prepinac jazyku na jinou podstranku (sub napr. '/founders-series/')"""
    def fix(m):
        tag = m.group(0)
        for l in LANGS:
            tag = tag.replace('"%s%s/"' % (B, PREFIX[l]), '"%s%s"' % (B, url(l, sub)))
        return tag
    s = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>|<meta property="og:url"[^>]*>', fix, s)
    return s

ASSETS = '<link rel="stylesheet" href="/assets/redesign.css">'
SCRIPT = '<script src="/assets/redesign.js" defer></script>'
MT_NEW = {l: S[l]["mt_p1"] for l in LANGS}

def axis(t):
    st = ["done", "done", "live", "live", "live", "live", "fin"]
    lab = {"done": t["st_done"], "live": t["st_live"], "fin": t["st_fin"]}
    return ('<ol class="p1-axis" aria-label="%s">' % t["axis_aria"] +
            "".join('<li class="%s"><b>%02d</b>%s<small>%s</small></li>' % (c, i + 1, name, lab[c]) for i, (c, name) in enumerate(zip(st, t["axis"]))) +
            "</ol>")

def gauge(t):
    ang = -90 + 180 * LEFT / TOTAL
    ticks = "".join('<line x1="100" y1="14" x2="100" y2="%d" transform="rotate(%d 100 100)"/>' % (26 if i % 2 == 0 else 21, -90 + i * 18) for i in range(11))
    return ('<div class="p1-gauge" role="img" aria-label="%s"><svg viewBox="0 0 200 126" aria-hidden="true">'
            '<path class="g-track" d="M14 100 A86 86 0 0 1 186 100"/><path class="g-red" d="M14 100 A86 86 0 0 1 30.4 49.5"/>'
            '<g class="g-ticks">%s</g><g class="g-needle" style="--a:%.1fdeg"><line x1="100" y1="100" x2="100" y2="26"/></g>'
            '<circle cx="100" cy="100" r="6" class="g-hub"/><text x="14" y="122" class="g-lbl">0</text><text x="186" y="122" class="g-lbl">%d</text></svg>'
            '<div class="g-read"><b>%d</b><span>%s</span></div></div>') % (
            t["g_aria"].format(n=LEFT, t=TOTAL), ticks, ang, TOTAL, LEFT, t["g_of"].format(t=TOTAL))

KINDS = ["base", "silver", "gold", "world", "pole", "podium", "champ"]
NUMS = {"pole": "x/10", "podium": "x/3", "champ": "1/1"}
AB = "/img/s02-abarth.webp"

def mini(k):
    return '<div class="lv-card lv-%s"><img src="%s" alt="" loading="lazy">%s%s</div>' % (
        k, AB, '<span class="lv-num">%s</span>' % NUMS[k] if k in NUMS else "", '<span class="lv-grid"></span>' if k == "world" else "")

def how(l, rarity_link=True):
    t = S[l]
    steps = "".join('<li><b>%02d</b><h3>%s</h3><p>%s</p></li>' % (i + 1, a, b) for i, (a, b) in enumerate(t["how_steps"]))
    leg = ('<div class="hw-leg"><span class="hw-tag">%s</span><h3>Legacy 02</h3><p>%s</p><ul>%s</ul></div>') % (
        t["how_tag"], t["how_leg_p"], "".join("<li>%s</li>" % x for x in t["how_leg_li"]))
    chips = "".join('<li class="hw-z%d">%s<b>%s</b><small>%s</small></li>' % (ZONE[i], mini(k), t["rs"][i][0], t["chip"][i]) for i, k in enumerate(KINDS))
    btn = '<a class="btn" href="%s">%s →</a>' % (url(l, "/series-02/") + "#urovne", t["how_btn"]) if rarity_link else ""
    return ('<section class="band" id="jak"><div class="wrap"><div class="eyebrow">%s</div><h2 style="margin-top:24px">%s</h2>'
            '<div class="hw-grid"><ol class="hw-steps">%s</ol>%s</div>'
            '<div class="hw-rs"><div class="hw-rs-h"><span>%s</span>%s</div><ol id="hwChips" class="hw-chips">%s</ol></div></div></section>') % (
            t["how_eb"], t["how_h2"], steps, leg, t["how_rs"], btn, chips)

def showcase(l):
    t = S[l]
    tabs, panels = [], []
    for i, k in enumerate(KINDS):
        name, cnt, txt = t["rs"][i]
        tabs.append('<button type="button" role="tab" id="rsT%d" aria-controls="rsP%d" aria-selected="%s" tabindex="%d">%s<span>%s</span></button>' % (
            i, i, "true" if i == 0 else "false", 0 if i == 0 else -1, mini(k), name))
        zones = "".join('<span class="%s">%s</span>' % ("on" if z == ZONE[i] else "", zn) for z, zn in enumerate(t["rs_zones"]))
        live = '<span class="lv-live">%s</span>' % t["rs_live"] if k in ("podium", "champ") else ""
        panels.append('<div class="rs-panel%s" role="tabpanel" id="rsP%d" aria-labelledby="rsT%d">%s<div class="rs-info">'
                      '<div class="rs-zones">%s</div><div class="rs-n">%02d / 07</div><h3>%s</h3><div class="rs-cnt">%s</div><p>%s</p>%s</div></div>' % (
                      " on" if i == 0 else "", i, i, mini(k).replace('class="lv-card', 'class="lv-card rs-big'), zones, i + 1, name, cnt, txt, live))
    return ('<section class="band" id="urovne"><div class="wrap"><div class="eyebrow">%s</div><h2 style="margin-top:30px">%s</h2><p style="max-width:66ch;margin-top:18px">%s</p>'
            '<div class="rs" id="rs"><div class="rs-tabs" role="tablist" aria-label="%s">%s</div><div class="rs-stage">%s'
            '<div class="rs-nav"><button type="button" class="btn" data-rs="-1">← %s</button><button type="button" class="btn" data-rs="1">%s →</button></div></div></div>'
            '<p style="margin-top:28px"><a class="btn" href="%s">%s</a></p></div></section>') % (
            t["rs_eb"], t["rs_h2"], t["rs_p"], t["rs_tabs_aria"], "".join(tabs), "".join(panels), t["rs_prev"], t["rs_next"],
            url(l, "/series-02/checklist/"), t["lv_btn"])

# ====================================================================== uvod + Founders
for l in LANGS:
    t = S[l]; T = texts.T[l]; SR = texts.SR[l]
    p = fpath(l, "/")
    s = read(p)
    s = must(s, "</head>", ASSETS + "</head>")
    s = must(s, "</body>", SCRIPT + "</body>")
    s = must(s, 'Every car has a <em>card.</em></h1>', '<span class="p1-h1">%s</span></h1>' % t["hero_h1"])
    hero = (gauge(t).join(['<div class="p1-count">', '<div class="p1-gtxt"><b>Legacy 02</b><p class="p1-note">%s</p></div></div>' % t["g_note"].format(t=TOTAL)]) +
            '<div class="p1-cta"><a class="btn primary" href="%s">%s</a><a class="btn" href="%s">%s</a></div>' % (SHOP, t["cta1"], url(l, "/series-02/"), t["cta2"]))
    s = sub1(r'<div class="meta" data-i18n="hero_meta">.*?</div>\s*<p data-i18n="hero_p">.*?</p>', lambda m: hero, s, "hero meta")
    s = must(s, '<div class="ticker">', axis(t) + '\n  <div class="ticker">')
    s = sub1(r'<a class="btn primary" href="#partneri"><span class="btn-long" data-i18n="buy_long">.*?</span><span class="btn-short" data-i18n="buy_short">.*?</span></a>',
             lambda m: '<a class="btn primary" href="%s"><span class="btn-long">%s</span><span class="btn-short">%s</span></a>' % (SHOP, t["nav_buy"], t["nav_buy_s"]), s, "nav cta")
    pct = round(100 * LEFT / TOTAL)
    s = sub1(r'(<span data-i18n="leg_bar">.*?</span>)</span>', lambda m: m.group(1) + '<span class="lb-prog" aria-hidden="true"><i style="width:%d%%"></i></span></span>' % pct, s, "leg bar")
    s = must(s, "<li>%s</li><li>%s</li>" % (SR["s2"][1], SR["s2"][2]), "<li>%s</li><li>%s</li>" % tuple(t["sr_s2"]))
    # Founders: hodnota za vyberem serii (na uvodu se pak schova, na strance Founders zustane)
    VAL = ('<section class="band" id="hodnota"><div class="wrap"><div class="eyebrow">%s</div><div class="p1-val"><div>'
           '<h2 style="margin-top:24px">%s</h2><p style="margin-top:20px;max-width:52ch">%s</p><p style="margin-top:14px;max-width:52ch">%s</p></div><div>'
           '<div class="p1-chart" role="img" aria-label="%s">'
           '<div class="p1-row"><span class="pk">%s</span><div class="p1-track"><small>%s</small><div class="p1-fill" style="width:13.1%%">%s</div></div></div>'
           '<div class="p1-row"><img src="/img/918d9a24.webp" alt="" loading="lazy"><div class="p1-track"><small>%s</small><div class="p1-fill g" style="width:78.9%%">%s</div></div></div>'
           '<div class="p1-row"><img src="/img/1bc0b3c6.webp" alt="" loading="lazy"><div class="p1-track"><small>%s</small><div class="p1-fill g" style="width:100%%">%s</div></div></div>'
           '</div><p class="p1-fine">%s</p></div></div></div></section>') % (
           t["val_eb"], t["val_h2"], t["val_p1"], t["val_p2"], t["val_aria"], t["eco_pack"], t["val_r1"], t["price_pack"],
           t["val_r2"], t["price_sky"], t["val_r3"], t["price_fabia"], t["val_fine"])
    a, b = section(s, '<section class="band sr-band" id="serie">')
    s = s[:b] + "\n" + VAL + s[b:]
    # setkani bez terminu v lednu (staticky text i slovnik pro vsechny jazyky)
    i = s.index("const D = ") + len("const D = ")
    Dold, _ = json.JSONDecoder().raw_decode(s[i:])
    old = Dold[l]["mt_p1"]
    if old in s[:i]: s = s[:i].replace(old, t["mt_p1"]) + s[i:]
    s = set_all_d(s, "mt_p1", MT_NEW)
    home_src = s

    # ---------- Founders Series
    f = home_src
    for pat in ['<section class="band sr-band" id="serie">', '<section class="band" id="pribeh">', '<section class="band" id="instagram">']:
        a, b = section(f, pat); f = f[:a] + f[b:].lstrip("\n")
    FHERO = ('<header class="hero-band" id="start"><div class="wrap"><div class="hero"><div class="copy">'
             '<div class="eyebrow">%s</div><h1>%s</h1><p>%s</p>'
             '<div class="p1-cta"><a class="btn primary" href="#partneri">%s</a><a class="btn" href="#komunita">%s</a></div></div>'
             '<div class="fs-fan" aria-hidden="true"><img src="/img/1bc0b3c6.webp" alt=""><img src="/img/553d4400.webp" alt=""><img src="/img/44b1a957.webp" alt=""><img src="/img/918d9a24.webp" alt=""></div>'
             '</div>%s</div></header>') % (t["fs_eb"], t["fs_h1"], t["fs_p"], t["fs_b1"], t["fs_b2"], axis(t))
    f = sub1(r'<header class="hero-band rl-intro" id="start">.*?</header>', lambda m: FHERO, f, "founders hero")
    fn = t["fs_nav"]; fp = t["fs_panel"]
    anchors = ["#hodnota", "#garaz", "#mystery", "#urovne", "#setkani", "#komunita", "#partneri"]
    f = set_nav(f, "".join('<a href="%s">%s</a>' % (h, n) for h, n in zip(anchors, fn[:7])) + '<a class="s2-nav" href="%s">%s</a>' % (url(l, "/series-02/"), fn[7]),
                panel_links([(h, n, "%02d" % (k + 1)) for k, (h, n) in enumerate(zip(anchors, fp[:7]))] + [(url(l, "/series-02/"), fp[7], "→")]))
    f = f.replace('class="logo" href="#start"', 'class="logo" href="%s"' % url(l, "/"), 1)
    f = sub1(r"<title>.*?</title>", lambda m: "<title>%s</title>" % t["fs_title"], f, "title")
    f = sub1(r'const PATHS = \{[^}]*\};', lambda m: "const PATHS = " + json.dumps({x: url(x, "/founders-series/") for x in LANGS}) + ";", f, "PATHS")
    f = retarget_links(f, "/founders-series/")
    write(fpath(l, "/founders-series/"), f)

    # ---------- uvod: rozcestnik
    h = home_src
    hidden = []
    for pat in ['<section class="slipstream" id="garaz"', '<section class="band" id="mystery">', '<section class="band" id="urovne">',
                '<section class="band" id="setkani">', '<section class="band" id="komunita">', '<section class="band" id="hodnota">']:
        a, b = section(h, pat); hidden.append(h[a:b]); h = h[:a] + h[b:].lstrip("\n")
    m = re.search(r'<section class="band">\s*<div class="wrap split">\s*<div>\s*<button class="flip"', h)
    if not m: sys.exit("flip section not found")
    a = m.start(); b = h.index("</section>", a) + len("</section>")
    hidden.append(h[a:b]); h = h[:a] + h[b:].lstrip("\n")
    h = must(h, "<footer", '<div class="p1-moved" style="display:none" aria-hidden="true">' + "\n".join(hidden) + "</div>\n<footer")
    hn = t["home_nav"]; hp = t["home_panel"]
    REAL = "https://relegends.cz/katalog-aut/"
    h = set_nav(h, '<a class="s2-nav" href="%s">%s</a><a href="%s">%s</a><a href="#pribeh">%s</a><a href="#instagram">%s</a><a href="#partneri">%s</a><a href="%s">%s</a>' % (
                    url(l, "/series-02/"), hn[0], url(l, "/founders-series/"), hn[1], hn[2], hn[3], hn[4], REAL, hn[5]),
                panel_links([(url(l, "/series-02/"), hp[0], "→"), (url(l, "/founders-series/"), hp[1], "→"), ("#pribeh", hp[2], "01"),
                             ("#instagram", hp[3], "02"), ("#partneri", hp[4], "03"), (REAL, hp[5], "↗︎")]))
    h = must(h, '<a class="btn" href="#garaz">%s</a>' % SR["s1_b1"], '<a class="btn" href="%s">%s →</a>' % (url(l, "/founders-series/"), SR["s1_b1"]))
    h = must(h, '<div class="sr-row s2">', '<div class="sr-row s2" data-href="%s">' % url(l, "/series-02/"))
    h = must(h, '<div class="sr-row s1">', '<div class="sr-row s1" data-href="%s">' % url(l, "/founders-series/"))
    h = must(h, '<div class="eyebrow">FOUNDERS SERIES / <span class="re">re</span>LEGENDS COLLECTION</div>', '<div class="eyebrow"><span class="re">re</span>LEGENDS COLLECTION</div>')
    h = sub1(r'<p data-i18n="fin_p">.*?</p>(\s*)<a class="btn primary" href="#partneri" data-i18n="buy_long">.*?</a>',
             lambda m: '<p>%s</p>%s<a class="btn primary" href="%s">%s</a>' % (t["fin_p"], m.group(1), SHOP, t["fin_btn"]), h, "finale")
    ECO = ('<section class="band" id="ekonomika"><div class="wrap"><div class="eyebrow">%s</div><div class="eco"><div>'
           '<h2 style="margin-top:24px">%s</h2><p style="margin-top:20px;max-width:54ch">%s</p><p style="margin-top:14px;max-width:54ch"><b>%s</b></p>'
           '<ul class="eco-how">%s</ul></div><div><p class="eco-x">%s<span>%s</span></p>'
           '<div class="eco-bars" style="margin-top:28px" role="img" aria-label="%s">'
           '<div class="eco-row"><span class="eco-pk">%s</span><div><small>%s</small><div class="eco-fill" style="width:13.1%%">%s</div></div></div>'
           '<div class="eco-row"><img src="/img/1bc0b3c6.webp" alt="%s" loading="lazy"><div><small>%s</small><div class="eco-fill g" style="width:100%%">%s</div></div></div></div>'
           '<p class="eco-fine">%s <a href="%s#hodnota">%s</a></p></div></div></div></section>') % (
           t["eco_eb"], t["eco_h2"], t["eco_p1"], t["eco_p2"], "".join("<li>%s</li>" % x for x in t["eco_li"]), t["eco_big"], t["eco_big_s"],
           t["eco_aria"], t["eco_pack"], t["eco_r1"], t["price_pack"], t["alt_fabia"], t["eco_r2"], t["price_fabia"],
           t["eco_fine"], url(l, "/founders-series/"), t["eco_more"])
    a, b = section(h, '<section class="band sr-band" id="serie">')
    h = h[:b] + "\n" + how(l) + "\n" + ECO + h[b:]
    STAGE = ('<div class="p1-stage" id="p1Stage" aria-hidden="true"><div class="p1-tilt"><img class="p1-card" src="/img/918d9a24.webp" alt="">'
             '<img class="p1-out" src="/img/84746115.webp" alt=""><span class="p1-glare"></span></div><p class="p1-hint">%s</p></div>') % t["hint"]
    i = h.index('<header class="hero-band rl-intro" id="start">'); k = h.index('<ol class="p1-axis"', i)
    e = h.rfind("</div>", i, k)
    h = h[:e] + STAGE + h[e:]
    write(p, h)

# ====================================================================== Series 02 + checklist
CH = [("Japanese Legends", "#f2a7c3"), ("German Icons", "#f08a24"), ("Supercar Legends", "#e10600"), ("Hidden Gems", "#111111")]
CARS = [
 "Honda Integra Type R DC2", "Mitsubishi 3000GT", "Mitsubishi Lancer Evolution VI TME", "Mitsubishi Lancer Evolution IX", "Nissan 300ZX Z32",
 "Nissan Skyline GT-R R32 V-Spec II N1", "Nissan 200SX S14", "Nissan Skyline GT-R R34", "Subaru Impreza WRX STI (2011)", "Toyota Celica GT-Four",
 "Alpina B12 5.7 Long E38", "Audi RS2 Avant", "Audi RS6 C8", "BMW M3 Evolution II E30", "BMW 850 CSi", "BMW M3 E36",
 "Mercedes-Benz 190 E 2.3-16", "Mercedes-Benz E 500 Limited W124", "Porsche Cayman R", "Volkswagen Golf GTI Mk1",
 "Chevrolet Corvette Z06 C7", "Dodge Viper RT/10 (1992)", "Ferrari 348 GTS", "Lamborghini Gallardo LP 550-2", "Lotus Esprit V8 Final Edition",
 "McLaren 570S Spider", "Mercedes-Benz SL 65 AMG R230", "Mercedes-AMG GT R", "Porsche 911 Turbo (930)", "Porsche 911 Turbo S 997.2",
 "Abarth 595 Competizione", "Alfa Romeo 147 GTA", "BMW Z3 M Coupé", "Ford Mondeo ST200", "Hummer H1 Alpha",
 "Opel Calibra Turbo 4×4", "Renault Avantime V6", "Škoda Fabia RS Swiss Blue", "Tatra T600 Tatraplan", "Volkswagen New Beetle Cup Edition"]
NO_BASE = {6, 11, 25, 40}; RARE = {6, 11, 14, 18, 22, 25, 31, 35, 38, 40}; CHAMP_CAR = {31}
cars = []
for n, name in enumerate(CARS, 1):
    v = ([] if n in NO_BASE else ["base"]) + ["silver", "gold"] + (["pole", "podium"] if n in RARE else []) + (["champ"] if n in CHAMP_CAR else [])
    cars.append({"n": n, "c": (n - 1) // 10, "name": name, "v": v})

for l in LANGS:
    t = S[l]; T = texts.T[l]; SR = texts.SR[l]
    p = fpath(l, "/series-02/")
    s = read(p)
    s = must(s, "</head>", ASSETS + "</head>")
    s = must(s, "</body>", SCRIPT + "</body>")
    s = must(s, T["new"][0][1], t["new_chapters"])
    s = must(s, T["new"][2][1], t["new_tiers"])
    s = must(s, T["cars_h2"], t["cars_h2"])
    s = must(s, T["cars_p"], t["cars_p"])
    s = must(s, T["vote_note"], t["vote_note"])
    s = s.replace("<li>%s</li><li>%s</li>" % (SR["s2"][1], SR["s2"][2]), "<li>%s</li><li>%s</li>" % tuple(t["sr_s2"]))
    fs = url(l, "/founders-series/")
    s = s.replace('href="%s/">FOUNDERS SERIES' % PREFIX[l], 'href="%s">FOUNDERS SERIES' % fs)
    s = s.replace('href="%s/"><span>FOUNDERS SERIES' % PREFIX[l], 'href="%s"><span>FOUNDERS SERIES' % fs)
    s = s.replace('href="%s/#garaz"' % PREFIX[l], 'href="%s"' % fs)
    chaps = "".join('<div class="s2-chap v-done" aria-label="%s" style="border-top:4px solid %s"><span class="q">?</span><span class="t"><small>%s</small>%s</span></div>' % (n, c, t["vote_done"], n) for n, c in CH)
    s = sub1(r'<div class="s2-chapters">.*?</div></div>(\s*<p class="s2-vote-note">)',
             lambda m: '<div class="s2-chapters" style="grid-template-columns:repeat(4,minmax(0,1fr))">' + chaps + '</div>' + m.group(1), s, "chapters")
    cl = url(l, "/series-02/checklist/")
    LADDER = showcase(l)
    a, b = section(s, '<section class="band" id="urovne">')
    s = s[:a] + LADDER + s[b:]
    s = must(s, T["leg_rules"][2], t["leg_r3"])
    s = must(s, texts.LEG_QR[l]["t"], t["qr_t"])
    s = must(s, texts.LEG_QR[l]["p"], t["qr_p"])
    s = must(s, '<section class="band" id="predprodej"', how(l, False) + '\n<section class="band" id="predprodej"')
    src_for_cl = s
    s = s.replace('<a href="#auta">', '<a href="%s">%s</a><a href="#auta">' % (cl, t["cl_nav"]), 1)
    s = must(s, "%s</a>\n    </div>" % T["cars_btn2"], '%s</a>\n      <a class="btn" href="%s">%s</a>\n    </div>' % (T["cars_btn2"], cl, t["cl_btn2"]))
    write(p, s)

    # ---------- checklist
    ni = t["cl_nav_items"]
    legend = "".join('<div><span class="cl-chip k-%s">%s</span><p><b>%s</b> %s</p></div>' % (k, lab, n, d) for (k, lab), (n, d) in zip(
        [("base", "BASE"), ("silver", "SILVER"), ("gold", "GOLD"), ("pole", "x/10"), ("podium", "x/3"), ("champ", "1/1")], t["legend"]))
    MAIN = ('<header class="hero-band" id="start"><div class="wrap"><div class="eyebrow">%s</div><h1 style="margin-top:28px">%s</h1><p style="max-width:62ch;margin-top:20px">%s</p></div></header>'
            '<section class="band" id="jak-cist"><div class="wrap"><div class="eyebrow">%s</div><h2 style="margin-top:28px">%s</h2><p style="max-width:64ch">%s</p>'
            '<div class="cl-legend">%s</div><p class="cl-tip">%s</p></div></section>'
            '<section class="band" id="seznam"><div class="wrap"><div class="eyebrow">%s</div><div class="cl-bar"><div class="cl-tabs" role="tablist" aria-label="%s"></div>'
            '<label class="cl-rare"><input type="checkbox" id="clRare"> %s</label></div><p class="cl-mine" id="clMine"></p><div id="clList"></div></div></section>'
            '<section class="band" id="puzzle"><div class="wrap"><div class="eyebrow">%s</div><h2 style="margin-top:28px">%s</h2><p style="max-width:62ch">%s</p><div class="cl-puzzle" id="clPuzzle"></div></div></section>'
            '<section class="band" id="champion"><div class="wrap"><div class="eyebrow">%s</div><h2 style="margin-top:28px">%s</h2><p style="max-width:62ch">%s</p><div class="cl-champ" id="clChamp"></div></div></section>') % (
            t["cl_eb"], t["cl_h1"], t["cl_p"], t["cl1_eb"], t["cl1_h2"], t["cl1_p"], legend, t["cl_tip"],
            t["cl2_eb"], t["cl_tabs_aria"], t["cl_rare"], t["cl3_eb"], t["cl3_h2"], t["cl3_p"], t["cl4_eb"], t["cl4_h2"], t["cl4_p"])
    data = {"chapters": [{"name": n, "color": c} for n, c in CH], "cars": cars, "champ": t["champ"], "ui": t["ui"]}
    c = src_for_cl
    a = c.index('<header class="hero-band s2-hero" id="start">'); b = c.index("<footer>")
    c = c[:a] + MAIN + c[b:]
    c = set_nav(c, '<a href="%s">%s</a><a href="#jak-cist">%s</a><a href="#seznam">%s</a><a href="#puzzle">%s</a><a href="#champion">%s</a><a href="%s">%s</a>' % (
                    url(l, "/series-02/"), ni[0], ni[1], ni[2], ni[3], ni[4], fs, ni[5]),
                panel_links([(url(l, "/series-02/"), ni[0], "→"), ("#jak-cist", ni[1], "01"), ("#seznam", ni[2], "02"), ("#puzzle", ni[3], "03"),
                             ("#champion", ni[4], "04"), (fs, ni[5], "→")]))
    c = sub1(r"<title>.*?</title>", lambda m: "<title>%s</title>" % t["cl_title"], c, "cl title")
    c = c.replace('class="logo" href="#start"', 'class="logo" href="%s"' % url(l, "/"), 1)
    for x in LANGS:
        c = c.replace('data-href="%s"' % url(x, "/series-02/"), 'data-href="%s"' % url(x, "/series-02/checklist/"))
    def fixcl(m):
        tag = m.group(0)
        for x in LANGS:
            tag = tag.replace('"%s%s"' % (B, url(x, "/series-02/")), '"%s%s"' % (B, url(x, "/series-02/checklist/")))
        return tag
    c = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>|<meta property="og:url"[^>]*>', fixcl, c)
    c = must(c, "</body>", '<script type="application/json" id="clData">%s</script></body>' % json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    write(fpath(l, "/series-02/checklist/"), c)

# ====================================================================== sitemap
sm = os.path.join(site, "sitemap.xml")
if os.path.exists(sm):
    x = read(sm)
    add = ""
    for sub in ("/founders-series/", "/series-02/checklist/"):
        alts = "".join('    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>\n' % (l, B, url(l, sub)) for l in LANGS)
        alts += '    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>\n' % (B, sub)
        for l in LANGS:
            add += "  <url>\n    <loc>%s%s</loc>\n    <changefreq>weekly</changefreq>\n    <priority>0.7</priority>\n%s  </url>\n" % (B, url(l, sub), alts)
    if "/founders-series/" not in x:
        x = must(x, "</urlset>", add + "</urlset>")
        write(sm, x)

for f in ("redesign.css", "redesign.js"):
    open(os.path.join(site, "assets", f), "w", encoding="utf-8").write(read(os.path.join(HERE, f)))
print("redesign hotov: uvod, Founders Series, Series 02 a checklist v %d jazycich" % len(LANGS))
