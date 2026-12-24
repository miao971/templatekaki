"""Build the SEO pages for templatekaki.pages.dev.

Run from the repo root:  python3 tools/build.py
Products: data/products.json (Malaysia, Shopee) and data/us.json (US editions, Etsy); prices stay in the PRICE map in index.html.
Writes: index.html (head tags, product array, static cards), templates/<slug>/index.html,
custom-excel-template/index.html, us/index.html, us/<slug>/index.html, sitemap.xml, robots.txt, llms.txt.
"""
import json, re, html, datetime, pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://templatekaki.pages.dev/"
SHOP = "https://shopee.com.my/templatekakimy"
TODAY = datetime.date.today().isoformat()
E = html.escape
ETSY = "https://templatekakimy.etsy.com"  # Share & Save link: Etsy refunds part of the fee on orders from it


def etsy_share(url):
    """Listing link in Etsy's Share & Save format (data/us.json keeps the normal links)."""
    return url.replace("https://www.etsy.com/listing/", ETSY + "/listing/")


_sm = ROOT / "sitemap.xml"
OLD = dict(re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", _sm.read_text(encoding="utf-8"))) if _sm.exists() else {}
MOD = {}


def put(path, text):
    """Write a page; its sitemap date only moves when the page really changed."""
    f = ROOT / path / "index.html"
    same = f.exists() and f.read_text(encoding="utf-8") == text
    MOD[SITE + path] = OLD.get(SITE + path, TODAY) if same else TODAY
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")

P = json.loads((ROOT / "data/products.json").read_text(encoding="utf-8"))
CATS = ["Personal", "HR & Payroll", "Business", "Industry systems"]  # shop order on the home page
P.sort(key=lambda p: CATS.index(p["cat"]) if p["cat"] in CATS else len(CATS))
idx = (ROOT / "index.html").read_text(encoding="utf-8")
PRICE = json.loads(re.search(r"const PRICE=(\{.*?\});", idx).group(1))


WA = "60189726892"  # TemplateKaki WhatsApp; also set in LINKS in index.html
WA_TEXT = {"en": "Hi TemplateKaki MY! I have a question.",
           "ms": "Hai TemplateKaki MY! Saya ada soalan.",
           "zh": "你好 TemplateKaki MY！我有问题想问。"}
WA_LABEL = {"en": "WhatsApp us", "ms": "WhatsApp kami", "zh": "WhatsApp 我们"}


def wa_url(text):
    return f"https://wa.me/{WA}?text={quote(text, safe='')}"


def wa_product(name):
    return wa_url(f"Hi TemplateKaki MY! Saya berminat dengan / I'm interested in: {name}")


def wa_float(url, lang="en"):
    return (f'<a class="wa" href="{E(url)}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">'
            '<path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zM8 10.6a1.3 1.3 0 1 1 0 2.6 1.3 1.3 0 0 1 0-2.6zm4 0a1.3 1.3 0 1 1 0 2.6 1.3 1.3 0 0 1 0-2.6zm4 0a1.3 1.3 0 1 1 0 2.6 1.3 1.3 0 0 1 0-2.6z"/></svg>'
            f'{WA_LABEL.get(lang[:2], WA_LABEL["en"])}</a>')


def rm(x): return f"RM{x:.2f}"


def prices(p):
    ids = p["ids"]
    out = []
    for i in ids:
        if i in PRICE:
            v = ("Pro " if i.endswith("P") else "Basic ") if len(ids) > 1 else ""
            out.append(v + rm(PRICE[i]))
    return " · ".join(out)


def shopee_links(p):
    s = p.get("shopee") or SHOP
    return s if isinstance(s, list) else [["", s]]


def go_key(kind, p, v=""):
    """Name of the click-count page (go/<key>/) for a buy button; see track.js."""
    return f"{kind}-{p['slug']}" + (f"-{v.lower()}" if v else "")


def replace_between(text, start, end, new):
    a = text.index(start) + len(start)
    b = text.index(end, a)
    return text[:a] + new + text[b:]


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


ORG = {"@type": "Organization", "@id": SITE + "#org", "name": "TemplateKaki MY", "url": SITE,
       "email": "templatekaki@gmail.com", "areaServed": "MY",
       "sameAs": [SHOP, "https://www.etsy.com/shop/TemplateKakiMY", "https://www.instagram.com/templatekakimy"]}

# ---------- shared look for the sub pages ----------
CSS = """:root{color-scheme:light dark;--bg:light-dark(#f4f8f7,#0b1716);--card:light-dark(#fff,#12211f);--ink:light-dark(#10201e,#e6f0ee);--mute:light-dark(#4f6563,#9db3b0);--line:light-dark(#d6e4e1,#24403c);--teal:#0b4f4a;--teal2:#0f6e66;--mint:#d8f2ec;--acc:#f5b52e}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif}
h1,h2,h3{font-family:"Plus Jakarta Sans",Inter,sans-serif;line-height:1.15;margin:0}a{color:inherit}
.wrap{max-width:900px;margin:0 auto;padding:0 20px}
header{background:var(--teal);color:#fff}nav{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 0;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;font:800 20px "Plus Jakarta Sans",sans-serif;text-decoration:none}
.logo i{width:34px;height:34px;border-radius:9px;background:var(--acc);display:grid;place-items:center;color:var(--teal);font-style:normal}
nav .links a{padding:10px 12px;text-decoration:none;opacity:.9}
.hero{padding:18px 0 40px}.crumb{font-size:14px;color:#a8d3cb;margin-bottom:14px}.crumb a{color:#cfe8e3}
.hero h1{font-size:clamp(28px,4.5vw,42px)}.hero p{color:#cfe8e3;font-size:17px;margin:14px 0 20px;max-width:40em}
.price{font:800 26px "Plus Jakarta Sans",sans-serif;color:var(--acc);margin-bottom:14px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;border-radius:10px;font-weight:600;text-decoration:none;font-size:15px}
.b1{background:var(--acc);color:#1d1503}.b2{color:#fff;box-shadow:inset 0 0 0 2px #ffffff66}.cta{display:flex;gap:10px;flex-wrap:wrap}
main section{padding:30px 0;border-bottom:1px solid var(--line)}main h2{font-size:26px;margin-bottom:14px}
ul.f{padding-left:0;list-style:none;display:grid;gap:8px}ul.f li{padding-left:30px;position:relative}
ul.f li:before{content:"✓";position:absolute;left:0;top:0;width:22px;height:22px;border-radius:50%;background:var(--mint);color:#0b4f4a;display:grid;place-items:center;font-weight:700;font-size:13px}
.lang p{margin:0 0 12px}.lang b{display:block;font-size:13px;color:var(--teal2);letter-spacing:.04em;text-transform:uppercase}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:4px 18px;margin-bottom:10px}summary{cursor:pointer;font-weight:700;padding:12px 0}
.rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}.rel a{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;text-decoration:none}
.rel small{color:var(--mute);display:block}
.tiers{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}.tiers div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px}
.tiers b{display:block;font:800 26px "Plus Jakarta Sans",sans-serif;color:var(--teal2)}
footer{background:#07302d;color:#cfe8e3;padding:28px 0;font-size:15px;margin-top:30px}footer a{color:#fff}"""
# Malaysian pages only: WhatsApp button and screenshots
MY_CSS = """
.wa{position:fixed;right:16px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:20;display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 18px;border-radius:24px;background:#25d366;color:#06281a;font:600 15px Inter,system-ui,sans-serif;text-decoration:none;box-shadow:0 6px 20px #0005}
.wa:focus-visible,.btn:focus-visible{outline:3px solid var(--acc);outline-offset:2px}.w{background:#25d366;color:#06281a}footer{padding-bottom:84px}
.htop{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:32px;align-items:center}.htop img{width:100%;height:auto;border-radius:14px;display:block;box-shadow:0 16px 40px #0006}
.shots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.shots a{text-decoration:none}.shots img{width:100%;height:auto;border-radius:12px;display:block;margin-bottom:8px}.shots span{font-size:14px;color:var(--mute);display:block;line-height:1.4}
@media(max-width:820px){.htop{grid-template-columns:minmax(0,1fr);gap:24px}.shots{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -20px;padding:0 20px 8px}.shots a{flex:0 0 82%;scroll-snap-align:center}}"""


def page(title, desc, path, body, schema, lang="en", wa=None, img=None):
    url = SITE + path
    og = f'<meta property="og:image" content="{img}"><meta name="robots" content="max-image-preview:large">' if img else ""
    card = "summary_large_image" if img else "summary"
    wa = wa or wa_url(WA_TEXT.get(lang[:2], WA_TEXT["en"]))
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="TemplateKaki MY">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:locale" content="en_MY"><meta name="twitter:card" content="{card}">{og}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@700;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}{MY_CSS}</style>
{ld(schema)}
</head>
<body>
<header><div class="wrap">
<nav><a class="logo" href="../../"><i>TK</i>TemplateKaki MY</a><div class="links"><a href="../../#shop">All templates</a><a href="../../#tools">Free tools</a><a href="../../custom-excel-template/">Custom</a><a href="../../#contact">Contact</a></div></nav>
{body}
<footer><div class="wrap">TemplateKaki MY · Excel &amp; Google Sheets templates made in Malaysia · <a href="mailto:templatekaki@gmail.com">templatekaki@gmail.com</a> · <a href="{E(wa)}" target="_blank" rel="noopener">WhatsApp 018-972 6892</a> · <a href="{SHOP}" rel="noopener">Shopee shop</a></div></footer>
{wa_float(wa, lang)}
<script src="/track.js" defer></script>
</body>
</html>
""".replace('href="../../custom-excel-template/"', 'href="../../custom-excel-template/"')


def brand(title):
    """Add the shop name only when the whole title still fits in a search result."""
    full = title + " | TemplateKaki MY"
    return full if len(full) <= 65 else title


def product_page(p):
    path = f"templates/{p['slug']}/"
    pr = prices(p)
    buttons = "".join(
        f'<a class="btn {"b1" if i == 0 and not p.get("pay") else "b2"}" href="{E(u)}" target="_blank" rel="noopener" data-go="{go_key("shopee", p, v)}">Buy {E(v + " ") if v else ""}on Shopee</a>'
        for i, (v, u) in enumerate(shopee_links(p)))
    note = ""
    if p.get("pay"):
        buttons = f'<a class="btn b1" href="{E(p["pay"])}" target="_blank" rel="noopener" data-go="{go_key("qr", p)}">Pay with QR</a>' + buttons
        note = '<p style="font-size:14px;margin:14px 0 0">DuitNow QR or Touch \'n Go, paid through HitPay. The payment page shows our registered name, LEE SHENG MIAO. Your download is emailed right after payment.</p>'
    wa = wa_product(p["n"])
    buttons += f'<a class="btn w" href="{E(wa)}" target="_blank" rel="noopener">Ask on WhatsApp</a>'
    im = f"../../img/{p['slug']}"
    shots = "".join(f'<a href="{im}-{i}.webp"><img src="{im}-{i}.webp" alt="{E(a)}" width="1024" height="1024" loading="lazy"><span>{E(a)}</span></a>'
                    for i, a in enumerate(p["alt"], 1) if i > 1)
    feats = "".join(f"<li>{E(f)}</li>" for f in p["feat"])
    howto = "English, Bahasa Melayu and 中文" if p.get("tri") else "English"
    good = [
        "Works in Microsoft Excel 2010 or newer and in Google Sheets. No macros.",
        "Opens with sample data (Demo Mode), so you can see it working before you type anything.",
        f"How To Use guide in {howto}.",
        "Digital file: sent to your email after payment. One-time payment, no monthly fee.",
        "Bug-checked before release, and we help if anything does not work.",
    ]
    if "Word" in p["t"]:
        good = ["Editable Microsoft Word documents.",
                "Digital files: sent to your email after payment. One-time payment.",
                "Every document in English, Bahasa Melayu and 中文."]
    goods = "".join(f"<li>{E(g)}</li>" for g in good)
    faq = p["faq"] + [["How do I receive the file?",
                       ("Pay with QR: the download link is emailed to you right after payment. On Shopee: " if p.get("pay") else "") +
                       "Order on Shopee and leave your email in the message to the seller. The file is sent to your email after payment; please check Spam or Promotions too."],
                      ["Can you make a version for my business?",
                       "Yes. We build custom Excel and Google Sheets templates from RM49.90. See the custom templates page."]]
    faqs = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    rel = [r for s in p.get("rel", []) for r in P if r["slug"] == s] or [r for r in P if r["cat"] == p["cat"] and r is not p][:3] or [r for r in P if r is not p][:3]
    rels = "".join(f'<a href="../{r["slug"]}/"><strong>{E(r["n"])}</strong><small>{E(r["d"])}</small></a>' for r in rel)
    calc = ('<p>Only need one person\'s pay? Try our free <a href="../../ot-calculator-malaysia/">OT and salary calculator</a>.</p>'
            if p["slug"] == "payroll-template-malaysia" else
            '<p>Want a quick check first? Try our free <a href="../../tax-relief-calculator-malaysia/">tax relief checker</a>.</p>'
            if p["slug"] == "lhdn-tax-relief-record-excel" else "")
    body = f"""<div class="hero">
<div class="crumb"><a href="../../">Home</a> › <a href="../../#shop">{E(p['cat'])}</a> › {E(p['n'])}</div>
<div class="htop"><div>
<h1>{E(p['h1'])}</h1>
<p>{E(p['intro'])}</p>
<div class="price">{E(pr)}</div>
<div class="cta">{buttons}</div>{note}
</div><img src="{im}-1.webp" alt="{E(p['alt'][0])}" width="1024" height="1024" fetchpriority="high"></div>
</div></div></header>
<main class="wrap">
<section><h2>See it inside</h2><div class="shots">{shots}</div></section>
<section><h2>What's inside</h2><ul class="f">{feats}</ul>{calc}</section>
<section><h2>Who it's for</h2><p>{E(p['for'])}</p></section>
<section><h2>Good to know</h2><ul class="f">{goods}</ul></section>
<section class="lang"><h2>Bahasa Melayu &amp; 中文</h2>
<p lang="ms"><b>Bahasa Melayu</b>{E(p['bm'])}</p>
<p lang="zh"><b>中文</b>{E(p['zh'])}</p></section>
<section><h2>Questions</h2>{faqs}</section>
<section><h2>Related templates</h2><div class="rel">{rels}</div></section>
</main>"""
    offers = []
    for i, (v, u) in enumerate(shopee_links(p)):
        pid = p["ids"][i] if i < len(p["ids"]) else p["ids"][0]
        if pid in PRICE:
            offers.append({"@type": "Offer", "name": (v or p["n"]), "price": f"{PRICE[pid]:.2f}",
                           "priceCurrency": "MYR", "availability": "https://schema.org/InStock", "url": u,
                           "seller": {"@id": SITE + "#org"}})
    schema = {"@context": "https://schema.org", "@graph": [
        ORG,
        {"@type": "Product", "name": p["n"], "description": p["desc"], "url": SITE + path,
         "category": "Spreadsheet template", "brand": {"@type": "Brand", "name": "TemplateKaki MY"},
         "image": [f"{SITE}img/{p['slug']}-og.jpg"] + [f"{SITE}img/{p['slug']}-{i}.webp" for i in (2, 3, 4)],
         "sku": "-".join(p["ids"]), "offers": offers},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": p["n"], "item": SITE + path}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    return path, page(brand(p["title"]), p["desc"], path, body, schema, wa=wa, img=f"{SITE}img/{p['slug']}-og.jpg")


def custom_page():
    path = "custom-excel-template/"
    title = "Custom Excel Template Malaysia – Made for Your Business"
    desc = ("Custom Excel and Google Sheets templates built to your workflow by a Malaysian template maker. "
            "From RM49.90, 2 revisions, about 5 working days, sheets in English, BM or Chinese.")
    tiers = [("Basic", "RM49.90", "1 sheet: a record, tracker or printable form."),
             ("Standard", "RM99.90", "Up to 3 linked sheets with formulas, drop-downs and a summary."),
             ("Advanced", "RM199.90", "Up to 6 sheets: a mini-system with dashboard and reports.")]
    wa = wa_url("Hi TemplateKaki MY! Saya nak tempah / I need a custom Excel template for: ")
    tiers_html = "".join(f"<div><h3>{a}</h3><b>{b}</b><p>{c}</p></div>" for a, b, c in tiers)
    # HitPay payment links per tier (same links as customPay in index.html)
    pay = {"Basic": "https://hitpay.link/thuqos", "Standard": "https://hitpay.link/htrcil", "Advanced": "https://hitpay.link/uddobh"}
    pay_html = "".join(f'<div><h3>{a}</h3><b>{b}</b><a class="btn b1" href="{pay[a]}" target="_blank" rel="noopener">Pay {b}</a></div>' for a, b, c in tiers)
    faq = [["How do I order?", "Tell us what you need on WhatsApp or by email. Once we agree on the tier, you pay and we start building. You can also order through our Shopee listing."],
           ["How long does it take?", "About 5 working days, with 2 rounds of revisions included."],
           ["Can the sheets be in Bahasa Melayu or Chinese?", "Yes, sheet text can be in English, Bahasa Melayu or 中文."],
           ["Do you build macros or Apps Script?", "Custom template orders cover Excel and Google Sheets formulas only, with no macros or Apps Script."]]
    faqs = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    body = f"""<div class="hero">
<div class="crumb"><a href="../">Home</a> › Custom templates</div>
<h1>Custom Excel &amp; Google Sheets Templates for Malaysian Businesses</h1>
<p>Still tracking things in messy spreadsheets or on paper? Tell us how your business works and we build a clean Excel or Google Sheets template around it, with formulas, drop-downs and checks that stop common mistakes.</p>
<div class="cta"><a class="btn w" href="{E(wa)}" target="_blank" rel="noopener">WhatsApp us your needs</a><a class="btn b2" href="mailto:templatekaki@gmail.com">Email us</a></div>
</div></div></header>
<main class="wrap">
<style>ol.st{{margin:0;padding-left:22px;display:grid;gap:6px}}.tiers .b1{{width:100%;margin-top:12px}}.note{{color:var(--mute);font-size:15px}}</style>
<section><h2>Prices</h2><div class="tiers">{tiers_html}</div><p>Delivery in about 5 working days. 2 rounds of revisions included. Sheet language in English, BM or 中文.</p></section>
<section><h2>How to order</h2><ol class="st"><li>Tell us what you need on <a href="{E(wa)}" target="_blank" rel="noopener">WhatsApp</a> or by <a href="mailto:templatekaki@gmail.com">email</a>.</li><li>We reply with the tier that fits and what you will get.</li><li>Once we agree, pay for that tier below and we start building.</li></ol></section>
<section id="pay"><h2>Already agreed on your tier? Pay here</h2><div class="tiers">{pay_html}</div><p class="note">Touch 'n Go eWallet, DuitNow QR, FPX or card. Prefer Shopee? <a href="https://shopee.com.my/product/9679542/49722943052" rel="noopener">Order the custom listing on Shopee</a>.</p></section>
<section><h2>Good for</h2><ul class="f"><li>Stock, order and delivery records</li><li>Staff, attendance and commission sheets</li><li>Quotation, invoice and claim forms</li><li>Dashboards and monthly reports</li><li>Turning a messy existing file into a clean, checked one</li></ul></section>
<section class="lang"><h2>Bahasa Melayu &amp; 中文</h2>
<p lang="ms"><b>Bahasa Melayu</b>Kami buat template Excel dan Google Sheets khas mengikut cara perniagaan anda: dari RM49.90, siap dalam kira-kira 5 hari bekerja, 2 kali pindaan.</p>
<p lang="zh"><b>中文</b>按你的生意流程定制 Excel 和 Google Sheets 模板：RM49.90 起，约 5 个工作天完成，含 2 次修改。</p></section>
<section><h2>Questions</h2>{faqs}</section>
</main>"""
    body = body.replace('href="../"', 'href="../"')
    schema = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "Service", "name": "Custom Excel & Google Sheets template", "provider": {"@id": SITE + "#org"},
         "areaServed": "MY", "url": SITE + path, "description": desc,
         "offers": [{"@type": "Offer", "name": a, "price": b[2:], "priceCurrency": "MYR"} for a, b, _ in tiers]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    html_ = page(title, desc, path, body, schema, wa=wa)
    # one level deep, so fix the ../../ links from the shared header
    return path, html_.replace("../../", "../")


# ---------- write pages ----------
written = []
for p in P:
    path, h = product_page(p)
    put(path, h)
    written.append(path)
path, h = custom_page()
put(path, h)
written.append(path)

# ---------- free OT calculator (EN, BM, 中文) ----------
import sys
sys.path.insert(0, str(ROOT / "tools"))
import calc_pages
for path, h in calc_pages.build(page, SITE, ORG):
    put(path, h)
    written.append(path)
import tax_pages
for path, h in tax_pages.build(page, SITE, ORG):
    put(path, h)
    written.append(path)

# ---------- US editions (sold on Etsy) ----------
US = json.loads((ROOT / "data/us.json").read_text(encoding="utf-8"))
US_CSS = """
.ed{background:#f5b52e;color:#1d1503;font-size:14px;padding:8px 0}
.shot{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--line)}
table{width:100%;border-collapse:collapse;margin-top:14px}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line)}.tw{overflow-x:auto}
main section p{margin:0 0 12px}.rel img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:8px;display:block;margin-bottom:10px}main h2+h3{margin-top:0}"""


def us_page(title, desc, path, body, schema, img, up):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="TemplateKaki MY">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{img}"><meta property="og:locale" content="en_US"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@700;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}{US_CSS}</style>
{ld(schema)}
</head>
<body>
<div class="ed"><div class="wrap"><strong>US edition</strong> · US dollars, sold on Etsy. In Malaysia? <a href="{up}">See our Malaysian templates (RM)</a></div></div>
<header><div class="wrap">
<nav><a class="logo" href="{up}us/"><i>TK</i>TemplateKaki MY</a><div class="links"><a href="{up}us/">US templates</a><a href="{ETSY}" rel="noopener">Etsy shop</a></div></nav>
{body}
<footer><div class="wrap">TemplateKaki MY · Excel &amp; Google Sheets templates · <a href="{ETSY}" rel="noopener">TemplateKakiMY on Etsy</a> · <a href="mailto:templatekaki@gmail.com">templatekaki@gmail.com</a></div></footer>
</body>
</html>
"""


def us_cards(items, pre):
    return "".join(f'<a href="{pre}{r["slug"]}/"><img src="{r["img"]}" alt="{E(r["h1"])}" width="794" height="596" loading="lazy"><strong>{E(r["n"])}</strong><small>{E(r["intro"])}</small></a>' for r in items)


def us_product(p):
    path = f"us/{p['slug']}/"
    bundle = "parts" in p
    feats = "".join(f"<li>{E(f)}</li>" for f in p["feat"])
    answer = "".join(f"<p>{E(x)}</p>" for x in p["hp"])
    if "table" in p:
        t = p["table"]
        answer += ('<div class="tw"><table><thead><tr>' + "".join(f"<th>{E(c)}</th>" for c in t["head"]) + "</tr></thead><tbody>"
                   + "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in t["rows"]) + "</tbody></table></div>")
    faq = p["faq"] + [
        ["Does it work in both Excel and Google Sheets?", "Yes. You get Excel files for Microsoft Excel 2010 or newer, and a PDF with a link to make your own Google Sheets copy. There are no macros or add-ons."],
        ["How do I get the file?", "Buy it on Etsy and download it from your Etsy purchases right after payment. Nothing is shipped."]]
    faqs = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    by = {r["slug"]: r for r in US}
    rel = [by[x] for x in p["parts"]] if bundle else ([r for r in US if r["cat"] == p["cat"] and r is not p] or [r for r in US if r is not p and "parts" not in r])[:3]
    many = "Each file opens" if bundle else "Opens"
    body = f"""<div class="hero">
<div class="crumb"><a href="../">US templates</a> › {E(p['cat'])} › {E(p['n'])}</div>
<h1>{E(p['h1'])}</h1>
<p>{E(p['intro'])}</p>
<div class="cta"><a class="btn b1" href="{etsy_share(p['etsy'])}" rel="noopener">See price on Etsy</a><a class="btn b2" href="{ETSY}" rel="noopener">Visit the Etsy shop</a></div>
</div></div></header>
<main class="wrap">
<section><a href="{etsy_share(p['etsy'])}" rel="noopener"><img class="shot" src="{p['img']}" alt="{E(p['h1'])}" width="794" height="596"></a></section>
<section><h2>What's inside</h2><ul class="f">{feats}</ul></section>
<section><h2>{E(p['hq'])}</h2>{answer}</section>
<section><h2>Who it's for</h2><p>{E(p['for'])}</p></section>
<section><h2>Good to know</h2><ul class="f"><li>{many} with sample data (Demo Mode), so you can see it working before you type anything.</li><li>A How To Use sheet walks you through set-up.</li><li>US dollars, US date formats and Letter paper by default.</li><li>One-time purchase on Etsy, no subscription.</li></ul></section>
<section><h2>Questions</h2>{faqs}</section>
<section><h2>{"Templates in this bundle" if bundle else "Related templates"}</h2><div class="rel">{us_cards(rel, "../")}</div></section>
</main>"""
    ans = " ".join(p["hp"])
    if "table" in p:
        ans += " " + "; ".join(f"{a}: {b} (observed {c})" if b != c else f"{a}: {b}" for a, b, c in p["table"]["rows"]) + "."
    schema = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "ItemPage", "name": p["h1"], "url": SITE + path, "description": p["desc"], "inLanguage": "en-US",
         "primaryImageOfPage": p["img"], "publisher": {"@id": SITE + "#org"},
         "mainEntity": {"@type": "CreativeWork", "name": p["n"], "description": p["intro"], "image": p["img"],
                        "url": p["etsy"], "creator": {"@id": SITE + "#org"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "US templates", "item": SITE + "us/"},
            {"@type": "ListItem", "position": 2, "name": p["n"], "item": SITE + path}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in [[p["hq"], ans]] + faq]}]}
    return path, us_page(p["title"], p["desc"], path, body, schema, p["img"], "../../")


def us_hub():
    path = "us/"
    title = "Excel & Google Sheets Templates on Etsy | TemplateKakiMY"
    desc = (f"{len(US)} spreadsheet templates for US small businesses and households: inventory, Schedule C, CRM, PTO, budget, "
            "wedding and 2027 planner. Excel and Google Sheets.")
    cats = list(dict.fromkeys(p["cat"] for p in US))
    secs = "".join(f'<section><h2>{E(c)}</h2><div class="rel">{us_cards([p for p in US if p["cat"] == c], "")}</div></section>' for c in cats)
    body = f"""<div class="hero">
<h1>Excel and Google Sheets Templates for Small Business and Home</h1>
<p>TemplateKakiMY is an Etsy shop for spreadsheet templates set up for the US. Every file opens with sample data, includes a How To Use sheet and runs without macros. The operations templates are designed by a working warehouse manager.</p>
<div class="cta"><a class="btn b1" href="{ETSY}" rel="noopener">Visit the Etsy shop</a></div>
</div></div></header>
<main class="wrap">{secs}</main>"""
    schema = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "CollectionPage", "name": title, "url": SITE + path, "description": desc, "inLanguage": "en-US",
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{SITE}us/{p['slug']}/", "name": p["n"]} for i, p in enumerate(US)]}}]}
    return path, us_page(title, desc, path, body, schema, US[0]["img"], "../")


for path, h in [us_hub()] + [us_product(p) for p in US]:
    put(path, h)
    written.append(path)

# ---------- home page ----------
home_desc = ("Malaysian Excel and Google Sheets templates: payroll with EPF, SOCSO and EIS, leave, invoices, "
             "inventory, and systems for tuition centres, restaurants and salons. How To Use in EN, BM and 中文.")
home_schema = {"@context": "https://schema.org", "@graph": [ORG,
    {"@type": "WebSite", "name": "TemplateKaki MY", "url": SITE, "publisher": {"@id": SITE + "#org"}, "inLanguage": "en-MY"},
    {"@type": "ItemList", "name": "TemplateKaki MY templates", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": SITE + "templates/" + p["slug"] + "/", "name": p["n"]}
        for i, p in enumerate(P)]}]}
head = f"""
<meta name="description" content="{E(home_desc)}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website"><meta property="og:site_name" content="TemplateKaki MY">
<meta property="og:title" content="Excel &amp; Google Sheets Templates Malaysia | TemplateKaki MY">
<meta property="og:description" content="{E(home_desc)}"><meta property="og:url" content="{SITE}"><meta property="og:locale" content="en_MY">
{ld(home_schema)}
"""
idx = replace_between(idx, "<!-- SEO-HEAD-START (generated by tools/build.py, do not edit by hand) -->", "<!-- SEO-HEAD-END -->", head)

js_rows = []
for p in P:
    row = {"n": p["n"], "s": p["slug"], "shopee": p["shopee"], "ids": p["ids"], "cat": p["cat"], "d": p["d"], "t": p["t"], "k": p["k"]}
    if p.get("hot"): row["hot"] = 1
    if p.get("pay"): row["pay"] = p["pay"]
    js_rows.append(" " + json.dumps(row, ensure_ascii=False))
js = "\nconst P=[\n" + ",\n".join(js_rows) + "\n];\n"
idx = replace_between(idx, "// P-START (generated from data/products.json by tools/build.py; edit products there)", "// P-END", js)

cards = []
last_cat = ""
for p in P:
    if p["cat"] != last_cat:
        cards.append(f'<h3 class="gh">{E(p["cat"])}</h3>')
        last_cat = p["cat"]
    tags = ('<span class="hot">Best seller</span>' if p.get("hot") else "") + "".join(f"<span>{E(t)}</span>" for t in p["t"])
    links = shopee_links(p)
    # one main button per card; Basic/Pro products send the buyer to the details page to choose
    buys = (f'<a class="btn" href="templates/{p["slug"]}/">See Basic &amp; Pro</a>' if len(links) > 1 else
            f'<a class="btn" href="{E(p["pay"])}" target="_blank" rel="noopener" data-go="{go_key("qr", p)}">Pay with QR</a><a class="btn alt w" href="{E(p["shopee"])}" target="_blank" rel="noopener" data-go="{go_key("shopee", p, "")}">Buy on Shopee</a><a class="btn alt w" href="templates/{p["slug"]}/">Details</a>' if p.get("pay") else
            f'<a class="btn" href="{E(links[0][1])}" target="_blank" rel="noopener" data-go="{go_key("shopee", p)}">Buy on Shopee</a><a class="btn alt" href="templates/{p["slug"]}/">Details</a>')
    cards.append(f'<article class="card"><a class="pic" href="templates/{p["slug"]}/" tabindex="-1" aria-hidden="true"><img src="img/{p["slug"]}-s.webp" alt="" width="480" height="480" loading="lazy"></a><div class="cat">{E(p["cat"])}</div><h3><a href="templates/{p["slug"]}/">{E(p["n"])}</a></h3>'
                 f'<div class="tags">{tags}</div><p>{E(p["d"])}</p><div class="price">{E(prices(p))}</div>'
                 f'<div class="buy">{buys}</div></article>')
idx = replace_between(idx, "<!-- CARDS-START -->", "<!-- CARDS-END -->", "\n" + "\n".join(cards) + "\n")
idx = replace_between(idx, "<!-- WA-START -->", "<!-- WA-END -->", wa_float(wa_url(WA_TEXT["en"])))
put("", idx)

# ---------- click-count pages: track.js loads one in a hidden frame when a buy button is tapped,
# so Cloudflare Web Analytics lists it under Paths as /go/<key>/ ----------
keys = ["shopee-shop"] + [go_key("shopee", p, v) for p in P for v, _ in shopee_links(p)] + [go_key("qr", p) for p in P if p.get("pay")]
for k in keys:
    d = ROOT / "go" / k
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>{k}</title></head><body><a href="/">TemplateKaki MY</a></body></html>\n', encoding="utf-8")

# ---------- sitemap, robots, llms.txt ----------
urls = [SITE] + [SITE + w for w in written]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><lastmod>{MOD[u]}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(
    "User-agent: *\nAllow: /\nDisallow: /tools/\nDisallow: /data/\n\n"
    "# AI search engines are welcome to read and cite this site\n"
    + "".join(f"User-agent: {b}\nAllow: /\nDisallow: /tools/\nDisallow: /data/\n\n" for b in
              ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended"])
    + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
llms = ["# TemplateKaki MY", "",
        "> Malaysian shop selling Excel and Google Sheets templates for small businesses and personal use. "
        "Files work in Excel 2010+ and Google Sheets with no macros, open with sample data, and are sent by email after purchase "
        "(sold through Shopee Malaysia: " + SHOP + "). Custom templates from RM49.90.", "", "## Templates"]
for p in P:
    llms.append(f"- [{p['n']}]({SITE}templates/{p['slug']}/): {p['d']} Price: {prices(p)}.")
llms += ["", "## Free tools"] + [f"- [{t['h1']}]({SITE}{calc_pages.PATHS[k]}): {t['desc']}" for k, t in calc_pages.T.items()] + [f"- [{t['h1']}]({SITE}{tax_pages.PATHS[k]}): {t['desc']}" for k, t in tax_pages.T.items()]
llms += ["", "## US editions (sold on Etsy: " + ETSY + ")"]
for p in US:
    llms.append(f"- [{p['n']}]({SITE}us/{p['slug']}/): {p['desc']} Buy: {etsy_share(p['etsy'])}")
llms += ["", "## Services", f"- [Custom Excel & Google Sheets templates]({SITE}custom-excel-template/): Basic RM49.90, Standard RM99.90, Advanced RM199.90."]
(ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
print("pages:", len(written), "| urls in sitemap:", len(urls))
