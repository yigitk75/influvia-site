"""Influvia tanıtım sitesi — `python build.py` tüm sayfaları üretir.

Tek sayfa (index.html) + yasal sayfalar (gizlilik/, hesap-silme/, kullanim-kosullari/)
+ eski adresler için yönlendirme sayfaları (markalar/, destek/) + 404 + sitemap.
Tasarım kuralları: DESIGN.md. Kaynaklar: src/ (style.css, nav.html, home.html, footer.html),
content/*.md (yasal metinler). HTML dosyalarını elle düzenleme; buradan üret.
"""
import pathlib, re
from urllib.parse import urlparse
import markdown

ROOT = pathlib.Path(__file__).parent
DOMAIN = "https://influvia.app"  # GitHub Pages özel alan adı; CNAME dosyası buradan üretilir
SUPPORT = "destek@moonnect.com"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.moonnect.app"
APPSTORE_URL = "https://apps.apple.com/tr/app/influvia/id6844075588"
BASE = urlparse(DOMAIN).path.rstrip("/") + "/"  # 404 sayfası için kök yolu

# Sayfadaki görsel adı -> assets/ içindeki dosya
IMG = {
    "planet": "planet.webp", "mark": "mark.webp", "rocket": "rocket.webp", "clapper": "clapper.webp",
    "growth": "growth.webp", "timing": "timing.webp", "p-green": "p-green.webp", "p-teal": "p-teal.webp",
    "p-purple": "p-purple.webp", "galaxy": "galaxy.webp",
    "s-01-kampanyalar": "01-kampanyalar.jpg", "s-02-anasayfa": "02-anasayfa.jpg",
    "s-03-kampanya-detay": "03-kampanya-detay.jpg", "s-04-gorevler": "04-gorevler.jpg",
    "s-05-performans": "05-performans.jpg",
}
FONTS = [("Nunito", w, f"nunito-latin{e}-{w}-normal.woff2", e) for w in (500, 700, 800, 900) for e in ("", "-ext")] + \
        [("Caveat", 700, f"caveat-latin{e}-700-normal.woff2", e) for e in ("", "-ext")]
LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"

FORM_JS = """(function(){var f=document.getElementById('bform');if(!f)return;f.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(f);var body=['Marka: '+d.get('marka'),'Ad soyad: '+d.get('ad'),'E-posta: '+d.get('eposta'),'Kampanya türü: '+d.get('tur'),'Aylık bütçe: '+d.get('butce'),'','Not:',d.get('mesaj')].join('\\r\\n');location.href='mailto:SUPPORT?subject='+encodeURIComponent('Influvia — Marka görüşmesi: '+d.get('marka'))+'&body='+encodeURIComponent(body);document.getElementById('bok').hidden=false})})();""".replace("SUPPORT", SUPPORT)

src = lambda n: (ROOT / "src" / n).read_text(encoding="utf-8")


def fill(html, p, home):
    """p: assets ve yasal sayfalar için yol öneki; home: ana sayfa bağlantısı."""
    html = re.sub(r"IMG:([a-z0-9-]+)", lambda m: f"{p}assets/{IMG[m.group(1)]}", html)
    h = "" if home == "#" else home
    return (html.replace('"PLAY"', f'"{PLAY_URL}"').replace('"APPSTORE"', f'"{APPSTORE_URL}"').replace("{HOME}", home).replace("{H}", h)
                .replace("{P}", p).replace("{SUPPORT}", SUPPORT))


STORE_JS = """(function(){var u=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(u)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);if(!ios)return;document.querySelectorAll('a[data-store]').forEach(function(a){a.href='APPSTORE'})})();""".replace("APPSTORE", APPSTORE_URL)


def page(title, desc, body, p="", home="#", canonical="", extra_head="", script="", robots=""):
    css = src("style.css").replace("url(IMG:galaxy)", f"url({p}assets/galaxy.webp)")
    ff = "\n".join(f"@font-face{{font-family:{n};font-style:normal;font-weight:{w};font-display:swap;src:url({p}assets/fonts/{f}) format('woff2');unicode-range:{LATIN_EXT if e else LATIN}}}" for n, w, f, e in FONTS)
    nav = fill(src("nav.html"), p, home)
    foot = fill(src("footer.html"), p, home)
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{DOMAIN}/{canonical}">
<meta name="theme-color" content="#0A0A1A">
<link rel="icon" type="image/png" href="{p}assets/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/icon-192.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Influvia"><meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{DOMAIN}/{canonical}"><meta property="og:image" content="{DOMAIN}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{p}assets/fonts/nunito-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
{extra_head}<style>
{ff}
{css}</style>
</head>
<body>
{nav}{body}{foot}
<script>{STORE_JS}{script}</script>
</body>
</html>
"""


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")


# 1) Tek sayfa
JSONLD = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"MobileApplication","name":"Influvia","operatingSystem":"Android, iOS","applicationCategory":"BusinessApplication","description":"İçerik üreticileri için kampanya uygulaması: açık marka kampanyalarını gör, tek dokunuşla başvur, içeriğini teslim et, ödemeni takip et.","offers":{{"@type":"Offer","price":"0","priceCurrency":"TRY"}},"installUrl":"{PLAY_URL}","sameAs":["{PLAY_URL}","{APPSTORE_URL}"],"publisher":{{"@type":"Organization","name":"Moonnect Digital, LLC","url":"https://moonnect.com"}}}}</script>
<link rel="preload" href="assets/planet.webp" as="image">
"""
home_body = fill(src("home.html"), "", "#")
write("index.html", page(
    "Influvia — Marka kampanyaları, tek uygulamada",
    "İçerik üreticileri için kampanya uygulaması: açık marka kampanyalarını gör, tek dokunuşla başvur, içeriğini teslim et, ödemeni takip et. Temel kullanım ücretsiz.",
    home_body, extra_head=JSONLD, script=FORM_JS))

# 2) Yasal sayfalar (adresleri Play Console'da kayıtlı — yolları değiştirme)
def doc(md_name, out_dir, title, desc):
    text = (ROOT / "content" / md_name).read_text(encoding="utf-8")
    text = text.replace("https://influvia.io", DOMAIN).replace("influvia.io", DOMAIN.replace("https://", ""))
    html = markdown.markdown(text, extensions=["tables", "nl2br"])
    body = f'<main id="icerik" class="docmain"><div class="wrap"><a class="back" href="../">← Ana sayfa</a>{html}</div></main>'
    write(f"{out_dir}/index.html", page(f"{title} — Influvia", desc, body, p="../", home="../", canonical=f"{out_dir}/"))

doc("gizlilik-politikasi.md", "gizlilik", "Gizlilik Politikası", "Influvia gizlilik politikası: hangi verileri işliyoruz, neden, ne kadar süreyle; Instagram verileri; haklarınız.")
doc("hesap-silme.md", "hesap-silme", "Hesap ve Veri Silme", "Influvia hesabınızı ve verilerinizi uygulama içinden veya e-postayla nasıl silersiniz.")
doc("kullanim-kosullari.md", "kullanim-kosullari", "Kullanım Koşulları", "Influvia kullanım koşulları.")

# 3) Eski adresler: tek sayfadaki bölüme yönlendir (dışarıda paylaşılmış linkler kırılmasın)
def redirect(out_dir, anchor, label):
    target = f"../#{anchor}"
    write(f"{out_dir}/index.html", f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><title>{label} — Influvia</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{DOMAIN}/#{anchor}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}")</script></head>
<body style="background:#0A0A1A;color:#F4F6FF;font-family:system-ui,sans-serif;padding:40px">
<p><a href="{target}" style="color:#2DE2E6">{label} bölümüne git</a></p></body></html>
""")

redirect("markalar", "markalar", "Markalar için")
redirect("destek", "sss", "Sık sorulan sorular")

# 4) 404 (her yolda açılabildiği için kök yolu mutlak)
write("404.html", page("Sayfa bulunamadı — Influvia", "Sayfa bulunamadı",
    '<main id="icerik" class="docmain"><div class="wrap"><h1>Sayfa bulunamadı</h1><p>Aradığın sayfa taşınmış ya da hiç olmamış olabilir.</p><p><a href="' + BASE + '">Ana sayfaya dön</a></p></div></main>',
    p=BASE, home=BASE, robots='<meta name="robots" content="noindex">\n'))

# 5) Diğer dosyalar
(ROOT / ".nojekyll").write_text("")
host = urlparse(DOMAIN).hostname
if not host.endswith("github.io"):
    (ROOT / "CNAME").write_text(host + "\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{DOMAIN}/{p}</loc></url>" for p in ["", "gizlilik/", "hesap-silme/", "kullanim-kosullari/"]) + "</urlset>")
print("Site üretildi.")
