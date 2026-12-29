# -*- coding: utf-8 -*-
"""Series 02 one-page + upravy hlavni stranky (Founders Series vyprodana).

Spousti se v GitHub Actions po sestaveni webu:  python3 series-02/build.py site
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from texts import T, SR, INTRO, LEG_QR, CHAPTERS, SHOP_TICKET, DISCORD, INSTAGRAM, LEGACY_LEFT, LEGACY_TOTAL, LEG_BAR, LEG_BAR_BTN  # noqa: E402
import texts_es  # noqa: E402,F401  (spanelske texty)

SITE = sys.argv[1]
BASE = "https://collection.relegends.cz"
LANGS = ["cs", "en", "de", "it", "es"]
MAIN = {l: ("/" if l == "cs" else "/%s/" % l) for l in LANGS}
S2 = {l: MAIN[l] + "series-02/" for l in LANGS}
VER = "?v=" + os.environ.get("GITHUB_SHA", "dev")[:8]
LOCALE = {"cs": "cs_CZ", "en": "en_GB", "de": "de_DE", "it": "it_IT", "es": "es_ES"}


def main_path(l):
    return os.path.join(SITE, "index.html" if l == "cs" else "%s/index.html" % l)


def one(pattern, s, what, flags=re.S):
    m = re.search(pattern, s, flags)
    if not m:
        sys.exit("series-02: nenalezeno " + what)
    return m


def set_i18n(html, key, value):
    """Nahradi obsah elementu s data-i18n=key (staticky text)."""
    out, n, pos = [], 0, 0
    for m in re.finditer(r'<(\w+)([^>]*\bdata-i18n="%s"[^>]*)>' % re.escape(key), html):
        tag = m.group(1)
        end = html.find("</%s>" % tag, m.end())
        out.append(html[pos:m.end()]); out.append(value); pos = end; n += 1
    out.append(html[pos:])
    return "".join(out), n


# ---------------------------------------------------------------- obrazky
img_dir = os.path.join(SITE, "img")
for f in ("s02-ticket.webp", "s02-abarth.webp", "og-series-02.jpg"):
    shutil.copy(os.path.join(HERE, "img", f), os.path.join(img_dir, f))

PAGE_CSS = """
.s2-hero .hero{align-items:center}
.s2-hero .hero-car{display:grid;place-items:center}
.s2-ticket{width:min(420px,78vw);height:auto;filter:drop-shadow(0 30px 40px rgba(17,17,17,.22));transform:rotate(3deg);transition:transform .5s cubic-bezier(.3,.7,.2,1)}
@media (hover:hover){.s2-ticket:hover{transform:rotate(0) translateY(-6px)}}
.s2-hero .status{margin:0}
.s2-hero h1{font-size:clamp(40px,5.4vw,88px);overflow-wrap:anywhere}
.s2-hero h1 em{white-space:normal}
@media (max-width:520px){.s2-hero h1{font-size:clamp(30px,9vw,40px)}}
.s2-hero .hero-car img.s2-ticket{width:min(420px,78vw)!important;max-width:100%}
.s2-buy .note,.s2-small,.s2-tiers+.note{letter-spacing:normal;text-transform:none;font-family:var(--body)}
.s2-buy .stats{width:100%}
.s2-buy .stats b{font-size:clamp(26px,3.2vw,44px)}
.s2-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(16px,2vw,28px);margin-top:clamp(28px,4vw,48px)}
.s2-steps div{border-top:1px solid var(--line);padding-top:18px}
.s2-steps .k{font-family:var(--mono);font-size:12px;letter-spacing:.3em;color:var(--red)}
.s2-steps h3{margin:8px 0 6px;font-size:20px;text-transform:none}
.s2-steps p{margin:0;color:var(--muted)}
.s2-buy{display:grid;gap:18px;justify-items:start}
.s2-buy .note,.s2-small{font-size:13px;color:var(--muted);margin:0}
.s2-leg{margin-top:clamp(36px,5vw,64px);position:relative;padding-right:clamp(0px,30vw,380px)}.s2-qr{position:absolute;right:clamp(24px,4vw,56px);top:50%;transform:translateY(-50%);width:260px;display:flex;flex-direction:column;align-items:flex-start;gap:10px;text-decoration:none;color:inherit}.s2-qr-img{width:180px;height:180px;padding:14px;background:#fff;border:1px solid #d9d9dc;fill:#111}.s2-qr-t{font-weight:600;font-size:16px}.s2-qr-p{font-size:14px;line-height:1.5;color:#555}.s2-qr-u{font-size:11px;letter-spacing:.2em;color:#d72a36}@media (max-width:900px){.s2-leg{padding-right:inherit}.s2-qr{position:static;transform:none;margin-top:28px;width:auto}}
.s2-leg ul{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:10px}
.s2-leg li{padding-left:22px;position:relative}
.s2-leg li::before{content:"";position:absolute;left:0;top:.8em;width:12px;height:1px;background:var(--red)}
.s2-new{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(16px,2vw,28px);margin-top:clamp(28px,4vw,48px)}
.s2-new div{border-top:1px solid var(--line);padding-top:18px}
.s2-new h3{margin:0 0 6px;font-size:19px;text-transform:none}
.s2-new p{margin:0;color:var(--muted);font-size:15px}
.s2-one{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,56px);align-items:center;margin-top:clamp(36px,5vw,64px);padding:clamp(22px,3vw,40px);background:var(--bg-2);border:1px solid var(--line)}
.s2-one img{width:clamp(160px,22vw,280px);height:auto}
.s2-one h3{margin:10px 0 8px;font-size:clamp(24px,2.6vw,34px)}
.s2-one p{margin:0;max-width:56ch}.s2-champ{list-style:none;margin:16px 0;padding:0;display:grid;gap:8px}.s2-champ li{padding:10px 14px;background:#fff;border:1px solid var(--line);font-size:15px}.s2-champ b{color:#c9a75a;letter-spacing:.12em;margin-right:10px;font-size:12px}.s2-one p.note{font-size:13px;color:var(--muted)}
.s2-tiers{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(16px,2vw,28px);margin-top:clamp(28px,4vw,48px)}
.s2-tiers .tier .big{font-size:clamp(34px,4.4vw,60px)}
.s2-tiers .champ{background:linear-gradient(135deg,#fff 0%,#f6efd9 45%,#fff 55%,#efe4c2 100%);border-color:#c8a75a}
.s2-chapters{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(10px,1.4vw,20px);margin-top:clamp(28px,4vw,48px)}
.s2-chap{aspect-ratio:63.5/88.9;border-radius:0;background:linear-gradient(160deg,#fff,#e9e9eb);border:1px solid var(--line);box-shadow:0 14px 28px rgba(17,17,17,.10);display:grid;grid-template-rows:1fr auto;padding:14px;position:relative;overflow:hidden}
.s2-chap .q{display:grid;place-items:center;font-size:clamp(44px,6vw,84px);font-weight:300;color:rgba(17,17,17,.18)}
.s2-chap .t{font-size:12px;letter-spacing:.16em;text-transform:uppercase;line-height:1.35}
.s2-chap .t small{display:block;color:var(--red);letter-spacing:.3em;font-size:10px;margin-bottom:4px}
.s2-chap.v-live{border-color:var(--red)}
.s2-chap.v-live .t small::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--red);margin-right:6px;vertical-align:1px;animation:s2p 1.4s infinite}
.s2-chap.v-done .t small{color:var(--fg)}
.s2-chap.v-plan .t small{color:var(--muted)}
@keyframes s2p{50%{opacity:.25}}
.s2-vote-note{margin:22px 0 0;max-width:70ch;color:var(--muted)}
.s2-ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:clamp(24px,3vw,36px)}
.s2-s1{display:grid;grid-template-columns:1fr auto;gap:24px;align-items:end}
.status a{color:var(--red);text-decoration:none;white-space:nowrap}
.status a:hover{text-decoration:underline}
nav .s2-nav{color:var(--red)}
@media (max-width:1100px){.s2-new{grid-template-columns:repeat(2,1fr)}.s2-chapters{grid-template-columns:repeat(3,1fr)}}
@media (max-width:820px){.s2-steps,.s2-tiers{grid-template-columns:1fr}.s2-one{grid-template-columns:1fr}.s2-s1{grid-template-columns:1fr}.s2-chapters{grid-template-columns:repeat(2,1fr)}.s2-hero .hero-car img.s2-ticket{width:min(250px,62vw)!important}.s2-hero .hero-car{order:-1}}
"""


SERIES_CSS = """
.sr-band{padding-top:clamp(40px,6vw,80px)}
.sr-list{display:grid;gap:clamp(16px,2vw,24px);margin-top:clamp(24px,3vw,40px)}
.sr-row{display:grid;grid-template-columns:auto minmax(220px,1fr) auto minmax(210px,250px);align-items:center;gap:clamp(18px,3vw,44px);padding:clamp(20px,2.6vw,34px) clamp(20px,3vw,40px);background:var(--bg-2);border:1px solid var(--line);position:relative;overflow:hidden;text-decoration:none;color:inherit}
.sr-row::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--red)}
.sr-row.s2{background:linear-gradient(120deg,#fff 0%,#fbf7ec 60%,#f3e8cc 100%);border-color:#d9c38e}
.sr-row.s2::before{background:linear-gradient(#e9d48f,#b08a3e)}
.sr-num{display:grid;line-height:1}
.sr-num small{font-size:12px;letter-spacing:.36em;color:var(--muted)}
.sr-num b{font-size:clamp(64px,8vw,120px);font-weight:600;letter-spacing:-.04em;line-height:.9;margin-top:6px}
.sr-num i{font-style:normal;font-size:13px;letter-spacing:.2em;text-transform:uppercase;margin-top:10px}
.sr-txt ul{list-style:none;padding:0;margin:0;display:grid;gap:4px}
.sr-txt li{font-size:16px}
.sr-txt li:first-child{font-weight:600;font-size:clamp(18px,1.6vw,22px);margin-bottom:6px}
.sr-st{display:inline-block;font-size:11px;letter-spacing:.28em;padding:6px 12px;border:1px solid currentColor;margin-bottom:14px}
.sr-row.s1 .sr-st{color:var(--muted)}
.sr-row.s2 .sr-st{color:#9a7428;background:rgba(255,255,255,.6)}
.sr-cards{display:flex;justify-content:center;min-height:150px}
.sr-cards>*{width:clamp(64px,6vw,96px);aspect-ratio:63.5/88.9;border-radius:0;box-shadow:0 10px 22px rgba(17,17,17,.2);margin-left:-18px;object-fit:cover;flex:none;transform:rotate(var(--r,0deg));transition:transform .3s}
.sr-cards>*:first-child{margin-left:0}
.sr-row:hover .sr-cards>*{transform:rotate(0) translateY(-4px)}
.sr-q{display:grid;place-items:center;background:linear-gradient(160deg,#fff,#e7e7e9);border:1px solid var(--line);font-size:34px;font-weight:300;color:rgba(17,17,17,.2)}
.sr-gold{display:grid;place-items:center;background:#f4f4f2;border:5px solid #c9a75a;box-shadow:0 10px 22px rgba(17,17,17,.2),inset 0 0 0 1px #8e6c2a}
.sr-gold img{width:82%;height:auto}
.sr-act{display:grid;gap:10px;justify-items:stretch}
.sr-act .btn{text-align:center;justify-content:center}
.sr-here{font-size:11px;letter-spacing:.28em;color:var(--muted);text-align:center}
@media (max-width:1100px){.sr-row{grid-template-columns:auto 1fr;}.sr-cards{grid-column:1/-1;order:3;justify-content:flex-start}.sr-act{grid-column:1/-1;order:4;grid-template-columns:1fr 1fr}}
@media (max-width:560px){.sr-row{grid-template-columns:1fr}.sr-act{grid-template-columns:1fr}.sr-num b{font-size:72px}}
"""



QR_SVG = open(os.path.join(HERE, "discord-qr.svg"), encoding="utf-8").read()  # QR na DISCORD (vygenerovano predem)


def series_block(l, current):
    r = SR[l]
    s1_imgs = ["/img/918d9a24.webp", "/img/cards/G01.webp", "/img/cards/G10.webp", "/img/1bc0b3c6.webp", "/img/cards/G05.webp"]
    rots = ["-6deg", "-3deg", "0deg", "3deg", "6deg"]
    s1c = "".join('<img src="%s" alt="" loading="lazy" style="--r:%s">' % (u, rr) for u, rr in zip(s1_imgs, rots))
    s2c = ('<span class="sr-q" style="--r:-6deg">?</span><span class="sr-q" style="--r:-3deg">?</span>'
           '<span class="sr-gold"><img src="/img/s02-abarth.webp" alt="" loading="lazy"></span>'
           '<span class="sr-q" style="--r:3deg">?</span><span class="sr-q" style="--r:6deg">?</span>')
    main = MAIN[l]
    if current == 1:
        a1 = '<a class="btn" href="#garaz">%s</a><a class="btn primary" href="#partneri">%s ↗︎</a>' % (r["s1_b1"], r["s1_b2"])
        a2 = '<a class="btn primary" href="%s">%s →</a><a class="btn" href="%s">%s ↗︎</a>' % (S2[l], r["s2_b1"], SHOP_TICKET, r["s2_b2"])
    else:
        a1 = '<a class="btn" href="%s#garaz">%s</a><a class="btn" href="%s#partneri">%s</a>' % (main, r["s1_b1"], main, r["s1_b2"])
        a2 = '<a class="btn primary" href="%s">%s ↗︎</a><span class="sr-here">%s</span>' % (SHOP_TICKET, r["s2_b2"], r["here"])
    def li(x): return "".join("<li>%s</li>" % v for v in x)
    return f"""
<section class="band sr-band" id="serie">
  <div class="wrap">
    <div class="eyebrow">{r['eb']}</div>
    <h2 style="margin-top:24px">{r['h2']}</h2>
    <div class="sr-list">
      <div class="sr-row s2">
        <div class="sr-num"><small>SERIES</small><b>02</b><i>2027</i></div>
        <div class="sr-txt"><span class="sr-st">{r['s2_st']}</span><ul>{li(r['s2'])}</ul></div>
        <div class="sr-cards" aria-hidden="true">{s2c}</div>
        <div class="sr-act">{a2}</div>
      </div>
      <div class="sr-row s1">
        <div class="sr-num"><small>SERIES</small><b>01</b><i>2026</i></div>
        <div class="sr-txt"><span class="sr-st">{r['s1_st']}</span><ul>{li(r['s1'])}</ul></div>
        <div class="sr-cards" aria-hidden="true">{s1c}</div>
        <div class="sr-act">{a1}</div>
      </div>
    </div>
  </div>
</section>
"""


PAGE_CSS += SERIES_CSS + """
.rl-intro .hero{grid-template-columns:1fr!important;min-height:0!important}
.rl-intro .hero-car,.rl-intro .ticker{display:none!important}
.rl-intro .copy{max-width:760px}
.rl-intro{padding-bottom:0!important}
.rl-intro + .sr-band{padding-top:28px!important}
.rl-intro .hero{padding-top:44px!important;padding-bottom:8px!important}
.rl-intro h1{font-size:clamp(40px,5.2vw,72px)!important;line-height:1!important}
.rl-intro .copy p{max-width:640px}
.rl-intro .meta{margin-top:18px!important}
.rl-intro + .sr-band h2{font-size:clamp(26px,3vw,40px)!important;margin-top:14px!important}
.rl-intro + .sr-band .sr-list{margin-top:22px!important}
.leg-bar{background:#111;color:#fff;font-size:14px;line-height:1.3}
.leg-bar .wrap{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:8px 18px;min-height:44px;padding-top:8px;padding-bottom:8px;text-align:center}
.leg-bar .lb-t{letter-spacing:.04em}
.leg-bar .lb-t b{font-weight:600}
.leg-bar .lb-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--red);margin-right:10px;vertical-align:1px;animation:lbp 1.8s ease-in-out infinite}
@keyframes lbp{50%{opacity:.35}}
.leg-bar a{color:#fff;font-size:11px;letter-spacing:.2em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--red);padding-bottom:2px;white-space:nowrap}
.leg-bar a:hover{color:var(--red)}
@media (prefers-reduced-motion:reduce){.leg-bar .lb-dot{animation:none}}
"""
open(os.path.join(SITE, "assets", "series-02.css"), "w", encoding="utf-8").write(PAGE_CSS)


# ---------------------------------------------------------------- stranka Series 02
def build_page(l, src):
    t = T[l]
    head_styles = "".join(re.findall(r"<style>.*?</style>", src, re.S))
    links = "".join(re.findall(r'<link rel="stylesheet" href="/assets/[^"]+">', src))
    analytics = one(r'<script[^>]*src="/assets/analytics\.js[^"]*"[^>]*></script>', src, "analytics").group(0)
    logo_svg = one(r'<a class="logo"[^>]*>(<svg.*?</svg>)', src, "logo").group(1)
    footer = one(r"<footer>.*?</footer>", src, "footer").group(0)
    footer = re.sub(r'\sdata-i18n="[^"]*"', "", footer)
    menu_js = next(x for x in re.findall(r"<script>(.*?)</script>", src, re.S) if "menuBtn" in x)

    alt = "\n".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (x, BASE, S2[x]) for x in LANGS)
    alt += '\n<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, S2["cs"])
    lang_btns = "".join('<button type="button" data-href="%s" aria-pressed="%s">%s</button>'
                        % (S2[x], "true" if x == l else "false", "CZ" if x == "cs" else x.upper()) for x in LANGS)
    ids = ["predprodej", "novinky", "urovne", "auta"]
    nav_links = "".join('<a href="#%s">%s</a>' % (i, n) for i, n in zip(ids, t["nav"][:4]))
    nav_links += '<a href="%s">%s</a>' % (MAIN[l], t["nav"][4])
    panel = "".join('<a href="#%s"><span>%s</span> <span class="pn">%02d</span></a>' % (i, n, k + 1)
                    for k, (i, n) in enumerate(zip(ids, t["nav"][:4])))
    panel += '<a href="%s"><span>%s</span> <span class="pn">↗︎</span></a>' % (MAIN[l], t["nav"][4])
    buy = ('<a class="btn primary" href="%s" onclick="window.rlTrack&&rlTrack(\'s2_ticket_click\',{placement:\'%%s\'})">%%s</a>'
           % SHOP_TICKET)

    steps = "".join('<div><span class="k">%s</span><h3>%s</h3><p>%s</p></div>' % s for s in t["steps"])
    stats = "".join('<div><b>%s</b><span>%s</span></div>' % s for s in t["box_stats"])
    rules = "".join("<li>%s</li>" % r for r in t["leg_rules"])
    new = "".join("<div><h3>%s</h3><p>%s</p></div>" % n for n in t["new"])
    tiers = ""
    for name, lbl, p in t["tiers"]:
        cls = "tier" + (" pod" if name == "PODIUM" else " champ" if name == "CHAMPION" else "")
        tiers += '<div class="%s"><span class="eyebrow">%s</span><span class="big">%s</span><p>%s</p></div>' % (cls, lbl, name, p)
    chaps = ""
    for name, st, when in CHAPTERS:
        label = t["vote"][st] + ((" " + when[l]) if when else "")
        chaps += ('<div class="s2-chap v-%s" aria-label="%s"><span class="q">?</span><span class="t"><small>%s</small>%s</span></div>'
                  % (st, name, label, name))

    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{BASE}{S2[l]}">
{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="reLEGENDS COLLECTION">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{BASE}{S2[l]}">
<meta property="og:image" content="{BASE}/img/og-series-02.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{LOCALE[l]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#EDEDEE">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" as="image" href="/img/s02-ticket.webp" fetchpriority="high">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap">
{analytics}
{head_styles}
{links}<link rel="stylesheet" href="/assets/series-02.css{VER}">
</head>
<body>

<nav>
  <div class="wrap nav-bar">
    <a class="logo" href="{MAIN[l]}" aria-label="reLEGENDS Collection">{logo_svg}<span><span class="red">re</span>LEGENDS</span><small>COLLECTION</small></a>
    <div class="nav-links">{nav_links}</div>
    <div class="nav-actions">
      <div class="lang" role="group" aria-label="Jazyk / Language">{lang_btns}</div>
      <a class="btn primary" href="{SHOP_TICKET}"><span class="btn-long">{t['cta']}</span><span class="btn-short">{t['cta_short']}</span></a>
      <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="navPanel" aria-label="Menu"><span></span></button>
    </div>
  </div>
  <div class="wrap nav-panel" id="navPanel" hidden>
    {panel}
    <div class="panel-lang"><span class="eyebrow">{t['lang']}</span><div class="lang" role="group" aria-label="Jazyk / Language">{lang_btns}</div></div>
  </div>
</nav>

<header class="hero-band s2-hero" id="start"><div class="wrap">
  <div class="hero">
    <div class="copy">
      <div class="eyebrow">{t['hero_eb']}</div>
      <h1>{t['hero_h1']}</h1>
      <div class="meta">{t['hero_meta']}</div>
      <p>{t['hero_p']}</p>
      <div class="ctas">
        {buy % ('hero', t['cta'])}
        <a class="btn" href="#predprodej">{t['hero_btn2']}</a>
      </div>
    </div>
    <div class="hero-car"><img class="s2-ticket" src="/img/s02-ticket.webp" alt="{t['hero_alt']}" width="720" height="1008" fetchpriority="high"></div>
  </div>
  <div class="ticker"><span>SERIES 02</span><span>PRESALE</span><span>LEGACY 02</span><span>2027</span></div>
</div></header>

<section class="band" id="predprodej">
  <div class="wrap split">
    <div class="copy">
      <div class="eyebrow">{t['pre_eb']}</div>
      <h2>{t['pre_h2']}</h2>
      <p>{t['pre_p']}</p>
    </div>
    <div class="s2-buy">
      <div class="price">{t['price']}</div>
      {buy % ('presale', t['cta'])}
      <p class="note">{t['price_note']}</p>
      <div class="stats">{stats}</div>
      <p class="note">{t['box_note']}</p>
    </div>
  </div>
  <div class="wrap">
    <div class="s2-steps">{steps}</div>
    <div class="tier pod s2-leg">
      <span class="eyebrow">{t['leg_eb']}</span>
      <span class="big">{t['leg_big']}</span>
      <h3>{t['leg_h']}</h3>
      <p>{t['leg_p']}</p>
      <ul>{rules}</ul>
      <a class="s2-qr" href="{DISCORD}" target="_blank" rel="noopener">
        {QR_SVG}
        <span class="s2-qr-t">{LEG_QR[l]['t']}</span>
        <span class="s2-qr-p">{LEG_QR[l]['p']}</span>
        <span class="s2-qr-u">discord.gg/kRPCnanQs ↗︎</span>
      </a>
    </div>
  </div>
</section>

<section class="band" id="novinky">
  <div class="wrap">
    <div class="eyebrow">{t['new_eb']}</div>
    <h2 style="margin-top:30px">{t['new_h2']}</h2>
    <p style="max-width:62ch">{t['new_p']}</p>
    <div class="s2-new">{new}</div>
    <div class="s2-one">
      <img src="/img/s02-abarth.webp" alt="Abarth" width="600" height="450" loading="lazy">
      <div><span class="eyebrow">{t['one_eb']}</span><h3>{t['one_h']}</h3><p>{t['one_p']}</p></div>
    </div>
  </div>
</section>

<section class="band" id="urovne">
  <div class="wrap">
    <div class="eyebrow">{t['lv_eb']}</div>
    <h2 style="margin-top:30px">{t['lv_h2']}</h2>
    <div class="s2-tiers">{tiers}</div>
    <p class="note">{t['lv_note']}</p>
  </div>
</section>

<section class="band" id="auta">
  <div class="wrap">
    <div class="eyebrow">{t['cars_eb']}</div>
    <h2 style="margin-top:30px">{t['cars_h2']}</h2>
    <p style="max-width:62ch">{t['cars_p']}</p>
    <div class="s2-chapters">{chaps}</div>
    <p class="s2-vote-note">{t['vote_note']}</p>
    <div class="s2-ctas">
      <a class="btn primary" href="{INSTAGRAM}" target="_blank" rel="noopener">{t['cars_btn1']}</a>
      <a class="btn" href="{DISCORD}" target="_blank" rel="noopener" onclick="window.rlTrack&&rlTrack('discord_click',{{placement:'series02'}})">{t['cars_btn2']}</a>
    </div>
  </div>
</section>

{series_block(l, 2)}

<section class="finale-band">
  <div class="speed" aria-hidden="true"></div>
  <div class="wrap finale">
    <div class="eyebrow">{t['fin_eb']}</div>
    <h2>{t['fin_h2']}</h2>
    <p>{t['fin_p']}</p>
    {buy % ('finale', t['cta'])}
  </div>
</section>

{footer}

<script>
document.querySelectorAll(".lang button[data-href]").forEach(function (b) {{
  b.addEventListener("click", function () {{
    try {{ localStorage.setItem("rl-lang", b.textContent.trim().toLowerCase().replace("cz", "cs")); }} catch (e) {{}}
    if (window.rlTrack) window.rlTrack("language_switch", {{ language: b.textContent.trim() }});
    location.href = b.dataset.href + location.hash;
  }});
}});
</script>
<script>{menu_js}</script>
</body>
</html>
"""


sources = {l: open(main_path(l), encoding="utf-8").read() for l in LANGS}
for l in LANGS:
    d = os.path.join(SITE, S2[l].strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(build_page(l, sources[l]))
print("series-02: 4 stranky vytvoreny")


# ---------------------------------------------------------------- hlavni stranka
for l in LANGS:
    t = T[l]
    s = sources[l]
    # slovnik prekladu (vsechny jazyky jsou v kazde strance)
    m = one(r"const D = (\{.*?\});\n\s*const KEY", s, "slovnik D")
    D = json.loads(m.group(1))
    for x in LANGS:
        tx = T[x]
        D[x].update({"hero_status": tx["m_status"], "buy_long": tx["m_buy_long"], "buy_short": tx["m_buy_short"],
                     "lv_series_k": tx["m_series_k"], "lv_series": tx["m_series"],
                     "s2_nav": tx["m_s2_nav"], "s2_btn": tx["m_s2_btn"],
                     "hero_p": INTRO[x]["hero_p"], "hero_meta": INTRO[x]["hero_meta"],
                     "leg_bar": LEG_BAR[x].format(n=LEGACY_LEFT, t=LEGACY_TOTAL), "leg_bar_btn": LEG_BAR_BTN[x] + " →"})
    s = s[:m.start(1)] + json.dumps(D, ensure_ascii=False) + s[m.end(1):]
    for k, v in (("hero_status", t["m_status"]), ("buy_long", t["m_buy_long"]), ("buy_short", t["m_buy_short"]),
                 ("lv_series_k", t["m_series_k"]), ("lv_series", t["m_series"])):
        s, n = set_i18n(s, k, v)
        if n == 0:
            sys.exit("series-02: na hlavni strance chybi " + k)
    # Mystery uz neni na e-shopu: tlacitka vedou k partnerum
    s = s.replace('href="https://shop.relegends.cz/p/mystery-balicek"', 'href="#partneri"')
    s = s.replace('"availability": "https://schema.org/InStock"', '"availability": "https://schema.org/SoldOut"')
    # odkaz na Series 02 v menu, v panelu a v hero
    nav = '<div class="nav-links">\n'
    if nav not in s:
        sys.exit("series-02: chybi nav-links")
    s = s.replace(nav, nav + '      <a class="s2-nav" href="%s" data-i18n="s2_nav">%s</a>\n' % (S2[l], t["m_s2_nav"]), 1)
    s = s.replace('<div class="wrap nav-panel" id="navPanel" hidden>\n',
                  '<div class="wrap nav-panel" id="navPanel" hidden>\n    <a href="%s"><span data-i18n="s2_nav">%s</span> <span class="pn">→</span></a>\n' % (S2[l], t["m_s2_nav"]), 1)
    hb = one(r'<a class="btn" href="#garaz" data-i18n="hero_browse">.*?</a>', s, "hero_browse")
    s = s[:hb.start()] + '<a class="btn" href="%s" data-i18n="s2_btn">%s</a>\n        ' % (S2[l], t["m_s2_btn"]) + s[hb.start():]
    s = s.replace("</head>", '<link rel="stylesheet" href="/assets/series-02.css%s"></head>' % VER, 1)
    # pruh nahore: kolik karet Legacy 02 jeste zbyva
    if "<body>\n" not in s:
        sys.exit("series-02: chybi <body>")
    bar = ('<div class="leg-bar"><div class="wrap"><span class="lb-t"><span class="lb-dot" aria-hidden="true"></span>'
           '<span data-i18n="leg_bar">%s</span></span><a href="%s" data-i18n="leg_bar_btn">%s →</a></div></div>\n'
           % (LEG_BAR[l].format(n=LEGACY_LEFT, t=LEGACY_TOTAL), SHOP_TICKET, LEG_BAR_BTN[l]))
    s = s.replace("<body>\n", "<body>\n" + bar, 1)
    hd = s.find("</header>")
    if hd < 0:
        sys.exit("series-02: chybi </header>")
    s = s[:hd + 9] + "\n" + series_block(l, 1) + s[hd + 9:]
    # uvod = rozcestnik: zakladni info + hned pod tim vyber serie (styl Monarchs)
    it = INTRO[l]
    for k in ("hero_p", "hero_meta"):
        s, n = set_i18n(s, k, it[k])
        if n == 0:
            sys.exit("series-02: na hlavni strance chybi " + k)
    st = one(r'\s*<p class="status" data-i18n="hero_status">.*?</p>', s, "hero_status p")
    s = s[:st.start()] + s[st.end():]
    ct = one(r'\s*<div class="ctas">.*?</div>', s, "hero ctas")
    s = s[:ct.start()] + s[ct.end():]
    s = s.replace('<header class="hero-band" id="start">', '<header class="hero-band rl-intro" id="start">', 1)
    open(main_path(l), "w", encoding="utf-8").write(s)
print("series-02: hlavni stranky upraveny")


# ---------------------------------------------------------------- sitemap
sm_path = os.path.join(SITE, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
alts = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (x, BASE, S2[x]) for x in LANGS)
alts += '\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>' % (BASE, S2["cs"])
urls = "".join('  <url>\n    <loc>%s%s</loc>\n    <changefreq>weekly</changefreq>\n    <priority>%s</priority>%s\n  </url>\n'
               % (BASE, S2[x], "0.9" if x == "cs" else "0.7", alts) for x in LANGS)
sm = sm.replace("</urlset>", urls + "</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
print("series-02: sitemap doplnena")
