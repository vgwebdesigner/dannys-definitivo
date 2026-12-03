# -*- coding: utf-8 -*-
"""Restructure pages to /de/ and /it/ directory URLs."""
from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://vgwebdesigner.github.io/dannys-definitivo"

BLOG = [
    ("scegliere-percorso", "weg-waehlen"),
    ("pole-dance-principianti", "pole-dance-anfaenger"),
    ("pole-dance-forza-flessibilita", "pole-dance-kraft-flexibilitaet"),
    ("pole-dance-dopo-i-40", "pole-dance-nach-40"),
    ("piccoli-gruppi", "kleine-gruppen"),
    ("movimento-autostima", "bewegung-selbstwert"),
    ("costanza-allenamento", "training-konstanz"),
    ("cosa-significa-personalizzato", "was-personalisierung-bedeutet"),
    ("chair-dance-oltre-la-coreografia", "chair-dance-mehr-als-choreografie"),
    ("allenamento-funzionale-personalizzato", "funktionales-training-personalisiert"),
]

# old repo-relative file -> new dest (trailing slash or .html)
OLD_TO_NEW: dict[str, str] = {
    "index.html": "de/",
    "chi-sono.html": "de/ueber-mich/",
    "servizi.html": "de/kurse/",
    "metodo.html": "de/methode/",
    "pole-dance.html": "de/pole-dance/",
    "fitness.html": "de/fitness/",
    "chair-dance.html": "de/chair-dance/",
    "blog.html": "de/blog/",
    "contatti.html": "de/kontakt/",
    "404.html": "404.html",
    "it/index.html": "it/",
    "it/chi-sono.html": "it/chi-sono/",
    "it/servizi.html": "it/corsi/",
    "it/metodo.html": "it/metodo/",
    "it/pole-dance.html": "it/pole-dance/",
    "it/fitness.html": "it/fitness/",
    "it/chair-dance.html": "it/chair-dance/",
    "it/blog.html": "it/blog/",
    "it/contatti.html": "it/contatti/",
    "it/404.html": "it/404.html",
}
PAIR = {
    "de/": "it/",
    "de/ueber-mich/": "it/chi-sono/",
    "de/kurse/": "it/corsi/",
    "de/methode/": "it/metodo/",
    "de/pole-dance/": "it/pole-dance/",
    "de/fitness/": "it/fitness/",
    "de/chair-dance/": "it/chair-dance/",
    "de/blog/": "it/blog/",
    "de/kontakt/": "it/contatti/",
    "404.html": "it/404.html",
    "it/": "de/",
    "it/chi-sono/": "de/ueber-mich/",
    "it/corsi/": "de/kurse/",
    "it/metodo/": "de/methode/",
    "it/pole-dance/": "de/pole-dance/",
    "it/fitness/": "de/fitness/",
    "it/chair-dance/": "de/chair-dance/",
    "it/blog/": "de/blog/",
    "it/contatti/": "de/kontakt/",
    "it/404.html": "404.html",
    "de/datenschutz/": "it/privacy/",
    "de/cookie/": "it/cookie/",
    "de/impressum/": "it/informazioni-legali/",
    "it/privacy/": "de/datenschutz/",
    "it/cookie/": "de/cookie/",
    "it/informazioni-legali/": "de/impressum/",
}
for it_slug, de_slug in BLOG:
    OLD_TO_NEW[f"it/blog/{it_slug}.html"] = f"it/blog/{it_slug}/"
    OLD_TO_NEW[f"blog/{de_slug}.html"] = f"de/blog/{de_slug}/"
    PAIR[f"it/blog/{it_slug}/"] = f"de/blog/{de_slug}/"
    PAIR[f"de/blog/{de_slug}/"] = f"it/blog/{it_slug}/"


def posix(p: Path | str) -> str:
    return str(p).replace("\\", "/")


def dest_file(dest: str) -> Path:
    if dest.endswith(".html"):
        return ROOT / dest
    return ROOT / dest / "index.html"


def rel_url(from_dest: str, to_dest: str) -> str:
    start = dest_file(from_dest).parent
    target = dest_file(to_dest)
    if to_dest.endswith(".html"):
        r = posix(Path(os.path.relpath(target, start)))
        return r
    r = posix(Path(os.path.relpath(target.parent, start)))
    if r == ".":
        return "./"
    return r if r.endswith("/") else r + "/"


def asset_prefix(dest: str) -> str:
    parent = dest_file(dest).parent
    n = len(parent.relative_to(ROOT).parts)
    return "../" * n if n else ""


def old_href_target(src_rel: str, href: str) -> str | None:
    raw = href.split("#", 1)[0].split("?", 1)[0].strip()
    if not raw or raw.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
        return None
    combined = Path(src_rel).parent / raw
    norm = posix(Path(os.path.normpath(posix(combined))))
    if norm.startswith("../") or norm.startswith("/"):
        return None
    return OLD_TO_NEW.get(norm)


def rewrite_hrefs(html: str, src_rel: str, dest: str) -> str:
    def repl(m):
        attr, href = m.group(1), m.group(2)
        mapped = old_href_target(src_rel, href)
        if not mapped:
            return m.group(0)
        frag = ""
        if "#" in href:
            frag = "#" + href.split("#", 1)[1]
        return f'{attr}="{rel_url(dest, mapped)}{frag}"'

    return re.sub(r'\b(href)="([^"]+)"', repl, html)


def rewrite_assets(html: str, prefix: str) -> str:
    html = re.sub(r'(href|src)="(?:\.\./)*style\.css"', rf'\1="{prefix}style.css"', html)
    html = re.sub(r'(href|src)="(?:\.\./)*nav\.js"', rf'\1="{prefix}nav.js"', html)
    html = re.sub(r'(href|src)="(?:\.\./)*favicon([^"]*)"', rf'\1="{prefix}favicon\2"', html)
    html = re.sub(r'(href|src)="(?:\.\./)*apple-touch-icon\.png"', rf'\1="{prefix}apple-touch-icon.png"', html)
    html = re.sub(r'(href|src)="(?:\.\./)*site\.webmanifest"', rf'\1="{prefix}site.webmanifest"', html)
    html = re.sub(r'(src|href)="(?:\.\./)*images/', rf'\1="{prefix}images/', html)
    html = re.sub(r"url\('(?:\.\./)*images/", f"url('{prefix}images/", html)
    html = re.sub(r'url\("(?:\.\./)*images/', f'url("{prefix}images/', html)
    return html


def rewrite_seo(html: str, dest: str) -> str:
    can = f"{ORIGIN}/{dest}" if not dest.startswith("http") else dest
    pair = PAIR.get(dest, dest)
    pair_url = f"{ORIGIN}/{pair}"
    de_url = can if dest.startswith("de/") or dest == "404.html" else pair_url
    it_url = can if dest.startswith("it/") else pair_url
    if dest == "it/404.html":
        de_url, it_url = pair_url, can
    html = re.sub(r'<link rel="canonical" href="[^"]+">', f'<link rel="canonical" href="{can}">', html)
    html = re.sub(
        r'<link rel="alternate" hreflang="de" href="[^"]+">',
        f'<link rel="alternate" hreflang="de" href="{de_url}">',
        html,
    )
    html = re.sub(
        r'<link rel="alternate" hreflang="it" href="[^"]+">',
        f'<link rel="alternate" hreflang="it" href="{it_url}">',
        html,
    )
    html = re.sub(
        r'<link rel="alternate" hreflang="x-default" href="[^"]+">',
        f'<link rel="alternate" hreflang="x-default" href="{de_url}">',
        html,
    )
    html = re.sub(r'<meta property="og:url" content="[^"]+">', f'<meta property="og:url" content="{can}">', html)
    html = re.sub(
        r'"mainEntityOfPage": \{"@type": "WebPage", "@id": "[^"]+"\}',
        f'"mainEntityOfPage": {{"@type": "WebPage", "@id": "{can}"}}',
        html,
    )
    html = html.replace(
        f"{ORIGIN}/it/blog/",
        f"{ORIGIN}/it/blog/",
    )
    return html


SHOT = {
    "pole-climb.jpg": "climb",
    "pole-hold.jpg": "hold",
    "pole-split.jpg": "split",
    "pole-invert-studio.jpg": "invert",
    "pole-duo-invert.jpg": "duo-invert",
    "pole-duo.jpg": "duo",
    "pole-handstand.jpg": "handstand",
    "daniela-pole.png": "portrait",
    "daniela-kneel.jpg": "kneel",
    "daniela-floor.jpg": "floor",
    "expressive-boots.png": "boots",
}


def convert_bg_photos(html: str) -> str:
    def repl(m):
        cls, rest, url = m.group(1), m.group(2), m.group(3)
        alt_m = re.search(r'data-l="([^"]*)"', rest)
        alt = alt_m.group(1) if alt_m else ""
        name = url.rsplit("/", 1)[-1]
        shot = SHOT.get(name, "")
        ds = f' data-shot="{shot}"' if shot else ""
        extra = " ph-shot" if "ph-shot" not in cls else ""
        return (
            f'<div class="{cls}{extra}"{rest}>\n'
            f'        <img src="{url}" alt="{alt}" width="1066" height="1600">\n'
            f'      </div>'
        )

    return re.sub(
        r'<div class="([^"]*ph[^"]*)"([^>]*)style="background-image:url\(\'([^\']+)\'\)"\s*></div>',
        repl,
        html,
    )


def hide_reviews(html: str) -> str:
    return html.replace('class="reviews-grid"', 'class="reviews-grid reviews-unverified" hidden')


def maps_consent(html: str) -> str:
    html = html.replace('iframe class="map-embed" src=', 'iframe class="map-embed" data-map-src=')
    return html


def redirect_html(from_rel: str, dest: str) -> str:
    href = rel_url(from_rel if from_rel.endswith(".html") else from_rel, dest)
    # from_rel is a file path like chi-sono.html; dest_file for that as if dest were the file
    start = (ROOT / from_rel).parent
    target = dest_file(dest)
    href = posix(Path(os.path.relpath(target.parent if dest.endswith("/") else target, start)))
    if dest.endswith("/"):
        href = "./" if href == "." else (href if href.endswith("/") else href + "/")
    lang = "it" if from_rel.startswith("it/") else "de"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0;url={href}">
  <link rel="canonical" href="{ORIGIN}/{dest}">
  <title>Redirect</title>
  <script>location.replace({href!r});</script>
</head>
<body>
  <p><a href="{href}">Danny's Dancestudio</a></p>
</body>
</html>
"""


LEGAL_SHELL = """<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — Danny's Dancestudio</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{can}">
  <link rel="alternate" hreflang="de" href="{de_url}">
  <link rel="alternate" hreflang="it" href="{it_url}">
  <link rel="alternate" hreflang="x-default" href="{de_url}">
  <link rel="icon" href="{pre}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="{pre}favicon-32x32.png">
  <link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
  <link rel="manifest" href="{pre}site.webmanifest">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title} — Danny's Dancestudio">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{can}">
  <meta property="og:image" content="{origin}/images/{ogimg}">
  <meta property="og:locale" content="{locale}">
  <link rel="stylesheet" href="{pre}style.css">
</head>
<body>
<a class="skip-link" href="#main">{skip}</a>
<nav class="nav scrolled">
  <a href="{home}" class="nav-logo">Danny's <em>Dancestudio</em></a>
  <button class="nav-burger" id="burger" aria-label="{menu}"><span></span><span></span><span></span></button>
  <ul class="nav-links" id="navLinks">
    <li><a href="{home}">Home</a></li>
    <li><a href="{chi}">{chi_l}</a></li>
    <li class="nav-item">
      <a href="{corsi}" class="nav-parent">{corsi_l} <span class="nav-dropdown-arrow">▾</span></a>
      <div class="nav-dropdown">
        <a href="{fit}">Fitness</a>
        <a href="{pole}">Pole Dance</a>
        <a href="{chair}">Chair Dance</a>
      </div>
    </li>
    <li><a href="{blog}">Blog</a></li>
    <li><a href="{cont}">{cont_l}</a></li>
    <li class="nav-lang" aria-label="{lang_l}">
      {lang_switch}
    </li>
  </ul>
</nav>
<main id="main">
  <section class="s s-white article">
    <div class="article-wrap prose">
      <nav class="crumb" aria-label="{crumb}">
        <a href="{home}">Home</a>
        <span aria-hidden="true">/</span>
        <span>{title}</span>
      </nav>
      <h1>{h1}</h1>
      {body}
    </div>
  </section>
</main>
<footer class="footer"></footer>
<script src="{pre}nav.js"></script>
</body>
</html>
"""


def legal_bodies():
    it_privacy = """
      <p>Titolare del trattamento: Daniela Ulian — Danny's Dancestudio, Am Alping 29a, 39031 Bruneck / Brunico (BZ), Italia. Email: <a href="mailto:danielaulian@hotmail.com">danielaulian@hotmail.com</a>. Telefono: 347 726 9431.</p>
      <p>[[DA_COMPLETARE: forma giuridica, codice fiscale / partita IVA, eventuale DPO]]</p>
      <h2>Dati trattati</h2>
      <p>Questo sito è una vetrina statica. Non c’è un account utente né un modulo di invio sul sito. I contatti avvengono via telefono, WhatsApp o email, su iniziativa della persona interessata.</p>
      <h2>Cookie</h2>
      <p>Non sono in uso cookie di profilazione né strumenti di analytics. Se acconsenti, la pagina Contatti può caricare una mappa di Google, che imposta cookie di terze parti. Dettagli nella <a href="{cookie}">Cookie Policy</a>.</p>
      <h2>Diritti</h2>
      <p>Puoi chiedere accesso, rettifica o cancellazione dei dati che ci hai inviato scrivendo a danielaulian@hotmail.com. Hai il diritto di proporre reclamo al Garante per la protezione dei dati personali.</p>
      <p>Ultimo aggiornamento: 3 dicembre 2026.</p>
    """
    it_cookie = """
      <p>Danny's Dancestudio, Am Alping 29a, 39031 Bruneck / Brunico (BZ). Email: danielaulian@hotmail.com.</p>
      <h2>Scelta salvata in locale</h2>
      <p>Il sito può salvare in localStorage la tua scelta sul consenso alla mappa. Non è un cookie di profilazione.</p>
      <h2>Google Maps</h2>
      <p>Solo se accetti, la pagina Contatti carica una mappa incorporata di Google. Google può impostare cookie propri.</p>
      <h2>Link esterni</h2>
      <p>WhatsApp e Instagram si aprono sui rispettivi siti. Non carichiamo i loro cookie finché non clicchi.</p>
      <p>Non usiamo Google Analytics, Meta Pixel né altri tracciamenti pubblicitari.</p>
      <p>[[DA_COMPLETARE: se in seguito si attiva analytics, aggiornare questa pagina e il banner]]</p>
    """
    it_legal = """
      <p><strong>Danny's Dancestudio</strong><br>Daniela Ulian<br>Am Alping 29a<br>39031 Bruneck / Brunico (BZ)<br>Italia</p>
      <p>Telefono: 347 726 9431<br>Email: <a href="mailto:danielaulian@hotmail.com">danielaulian@hotmail.com</a><br>Instagram: <a href="https://www.instagram.com/dannys_dancestudio/" target="_blank" rel="noopener">@dannys_dancestudio</a></p>
      <p>[[DA_COMPLETARE: partita IVA o codice fiscale; iscrizione camera di commercio se prevista; eventuale numero REA]]</p>
      <p>Contenuti e fotografie del sito: Daniela Ulian, salvo diversa indicazione. Progetto web: VG Web Designer.</p>
    """
    de_privacy = """
      <p>Verantwortlich: Daniela Ulian — Danny's Dancestudio, Am Alping 29a, 39031 Bruneck / Brunico (BZ), Italien. E-Mail: <a href="mailto:danielaulian@hotmail.com">danielaulian@hotmail.com</a>. Telefon: 347 726 9431.</p>
      <p>[[DA_COMPLETARE: Rechtsform, Steuernummer / MwSt.-Nummer, ggf. Datenschutzbeauftragte]]</p>
      <h2>Welche Daten</h2>
      <p>Die Website ist statisch. Es gibt kein Nutzerkonto und kein Kontaktformular auf der Seite. Kontakt entsteht über Telefon, WhatsApp oder E-Mail, wenn du uns schreibst.</p>
      <h2>Cookies</h2>
      <p>Keine Profiling-Cookies und keine Analytics. Wenn du zustimmst, lädt die Kontaktseite eine Google-Karte mit Drittanbieter-Cookies. Details in der <a href="{cookie}">Cookie-Richtlinie</a>.</p>
      <h2>Rechte</h2>
      <p>Auskunft, Berichtigung oder Löschung kannst du an danielaulian@hotmail.com verlangen. Es besteht das Recht auf Beschwerde beim Garante per la protezione dei dati personali.</p>
      <p>Stand: 3. Dezember 2026.</p>
    """
    de_cookie = """
      <p>Danny's Dancestudio, Am Alping 29a, 39031 Bruneck / Brunico (BZ). E-Mail: danielaulian@hotmail.com.</p>
      <h2>Lokal gespeicherte Wahl</h2>
      <p>Die Website kann deine Kartenzustimmung in localStorage speichern. Das ist kein Profiling-Cookie.</p>
      <h2>Google Maps</h2>
      <p>Nur mit Zustimmung lädt die Kontaktseite eine Google-Karte. Google kann eigene Cookies setzen.</p>
      <h2>Externe Links</h2>
      <p>WhatsApp und Instagram öffnen deren Seiten. Deren Cookies laden wir nicht, bevor du klickst.</p>
      <p>Kein Google Analytics, kein Meta Pixel, keine Werbe-Tracker.</p>
      <p>[[DA_COMPLETARE: bei späterer Analytics diese Seite und das Banner aktualisieren]]</p>
    """
    de_legal = """
      <p><strong>Danny's Dancestudio</strong><br>Daniela Ulian<br>Am Alping 29a<br>39031 Bruneck / Brunico (BZ)<br>Italien</p>
      <p>Telefon: 347 726 9431<br>E-Mail: <a href="mailto:danielaulian@hotmail.com">danielaulian@hotmail.com</a><br>Instagram: <a href="https://www.instagram.com/dannys_dancestudio/" target="_blank" rel="noopener">@dannys_dancestudio</a></p>
      <p>[[DA_COMPLETARE: MwSt.-Nr. / Steuernummer; ggf. Handelskammer / REA]]</p>
      <p>Inhalte und Fotos: Daniela Ulian, soweit nicht anders angegeben. Website: VG Web Designer.</p>
    """
    return {
        "it": {"privacy": it_privacy, "cookie": it_cookie, "legal": it_legal},
        "de": {"privacy": de_privacy, "cookie": de_cookie, "legal": de_legal},
    }


def write_legal():
    bodies = legal_bodies()
    pages = [
        ("it", "privacy", "Privacy Policy", "Informativa sulla privacy di Danny's Dancestudio a Brunico.", "Privacy Policy", "it/privacy/"),
        ("it", "cookie", "Cookie Policy", "Cookie e servizi esterni sul sito Danny's Dancestudio.", "Cookie Policy", "it/cookie/"),
        ("it", "legal", "Informazioni legali", "Dati del titolare di Danny's Dancestudio.", "Informazioni legali", "it/informazioni-legali/"),
        ("de", "privacy", "Datenschutzerklärung", "Datenschutzhinweise von Danny's Dancestudio in Bruneck.", "Datenschutzerklärung", "de/datenschutz/"),
        ("de", "cookie", "Cookie-Richtlinie", "Cookies und externe Dienste auf der Website.", "Cookie-Richtlinie", "de/cookie/"),
        ("de", "legal", "Impressum", "Angaben zum Studio Danny's Dancestudio.", "Impressum", "de/impressum/"),
    ]
    for lang, key, title, desc, h1, dest in pages:
        pre = asset_prefix(dest)
        cookie_dest = "it/cookie/" if lang == "it" else "de/cookie/"
        body = bodies[lang][key].format(cookie=rel_url(dest, cookie_dest))
        pair = PAIR[dest]
        de_url = f"{ORIGIN}/{dest if lang == 'de' else pair}"
        it_url = f"{ORIGIN}/{dest if lang == 'it' else pair}"
        if lang == "it":
            lang_switch = (
                f'<a href="{rel_url(dest, pair)}" hreflang="de" lang="de">DE</a>'
                f'<span class="nav-lang-sep" aria-hidden="true">/</span>'
                f'<a href="{rel_url(dest, dest)}" hreflang="it" lang="it" class="is-current" aria-current="true">IT</a>'
            )
            labels = dict(
                skip="Vai al contenuto", menu="Menu", chi_l="Chi Sono", corsi_l="Servizi",
                cont_l="Contatti", lang_l="Lingua", crumb="Percorso", ogimg="og-cover-it.jpg",
                locale="it_IT",
                home=rel_url(dest, "it/"), chi=rel_url(dest, "it/chi-sono/"),
                corsi=rel_url(dest, "it/corsi/"), fit=rel_url(dest, "it/fitness/"),
                pole=rel_url(dest, "it/pole-dance/"), chair=rel_url(dest, "it/chair-dance/"),
                blog=rel_url(dest, "it/blog/"), cont=rel_url(dest, "it/contatti/"),
            )
        else:
            lang_switch = (
                f'<a href="{rel_url(dest, dest)}" hreflang="de" lang="de" class="is-current" aria-current="true">DE</a>'
                f'<span class="nav-lang-sep" aria-hidden="true">/</span>'
                f'<a href="{rel_url(dest, pair)}" hreflang="it" lang="it">IT</a>'
            )
            labels = dict(
                skip="Zum Inhalt", menu="Menü", chi_l="Über mich", corsi_l="Kurse",
                cont_l="Kontakt", lang_l="Sprache", crumb="Pfad", ogimg="og-cover-de.jpg",
                locale="de_DE",
                home=rel_url(dest, "de/"), chi=rel_url(dest, "de/ueber-mich/"),
                corsi=rel_url(dest, "de/kurse/"), fit=rel_url(dest, "de/fitness/"),
                pole=rel_url(dest, "de/pole-dance/"), chair=rel_url(dest, "de/chair-dance/"),
                blog=rel_url(dest, "de/blog/"), cont=rel_url(dest, "de/kontakt/"),
            )
        html = LEGAL_SHELL.format(
            lang=lang, title=title, desc=desc, h1=h1, body=body,
            can=f"{ORIGIN}/{dest}", de_url=de_url, it_url=it_url,
            pre=pre, origin=ORIGIN, lang_switch=lang_switch, **labels,
        )
        out = dest_file(dest)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print("legal", dest)


def sitemap():
    dests = [d for d in OLD_TO_NEW.values() if d not in ("404.html", "it/404.html")]
    dests += [
        "it/privacy/", "it/cookie/", "it/informazioni-legali/",
        "de/datenschutz/", "de/cookie/", "de/impressum/",
    ]
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    seen = set()
    for dest in dests:
        loc = f"{ORIGIN}/{dest}"
        if loc in seen:
            continue
        seen.add(loc)
        pair = PAIR.get(dest, dest)
        de = loc if dest.startswith("de/") else f"{ORIGIN}/{pair}"
        it = loc if dest.startswith("it/") else f"{ORIGIN}/{pair}"
        lines.append(
            "  <url>"
            f"<loc>{loc}</loc>"
            f'<xhtml:link rel="alternate" hreflang="de" href="{de}"/>'
            f'<xhtml:link rel="alternate" hreflang="it" href="{it}"/>'
            f'<xhtml:link rel="alternate" hreflang="x-default" href="{de}"/>'
            "</url>"
        )
    lines.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")


def write_redirects_file():
    rows = [
        "/ /de/ 301",
        "/index.html /de/ 301",
        "/chi-sono.html /de/ueber-mich/ 301",
        "/chi-sono /de/ueber-mich/ 301",
        "/servizi.html /de/kurse/ 301",
        "/servizi /de/kurse/ 301",
        "/metodo.html /de/methode/ 301",
        "/metodo /de/methode/ 301",
        "/pole-dance.html /de/pole-dance/ 301",
        "/fitness.html /de/fitness/ 301",
        "/chair-dance.html /de/chair-dance/ 301",
        "/blog.html /de/blog/ 301",
        "/contatti.html /de/kontakt/ 301",
        "/contatti /de/kontakt/ 301",
        "/it/index.html /it/ 301",
        "/it/chi-sono.html /it/chi-sono/ 301",
        "/it/servizi.html /it/corsi/ 301",
        "/it/servizi /it/corsi/ 301",
        "/it/metodo.html /it/metodo/ 301",
        "/it/pole-dance.html /it/pole-dance/ 301",
        "/it/fitness.html /it/fitness/ 301",
        "/it/chair-dance.html /it/chair-dance/ 301",
        "/it/blog.html /it/blog/ 301",
        "/it/contatti.html /it/contatti/ 301",
    ]
    for it_slug, de_slug in BLOG:
        rows.append(f"/blog/{de_slug}.html /de/blog/{de_slug}/ 301")
        rows.append(f"/it/blog/{it_slug}.html /it/blog/{it_slug}/ 301")
    (ROOT / "_redirects").write_text("\n".join(rows) + "\n", encoding="utf-8")


def process_page(src_rel: str, dest: str):
    src = ROOT / src_rel
    html = src.read_text(encoding="utf-8")
    prefix = asset_prefix(dest)
    html = maps_consent(html)
    html = convert_bg_photos(html)
    html = hide_reviews(html)
    html = rewrite_assets(html, prefix)
    html = rewrite_hrefs(html, src_rel, dest)
    html = rewrite_seo(html, dest)
    # leftover .html internal (should be rare)
    out = dest_file(dest)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", posix(out.relative_to(ROOT)))


def main():
    in_place = {"it/index.html", "404.html", "it/404.html"}
    for src_rel, dest in OLD_TO_NEW.items():
        if not (ROOT / src_rel).exists():
            print("MISSING", src_rel)
            continue
        process_page(src_rel, dest)

    write_legal()
    sitemap()
    write_redirects_file()

    for src_rel, dest in OLD_TO_NEW.items():
        if src_rel in in_place:
            continue
        old = ROOT / src_rel
        new = dest_file(dest)
        if old.resolve() == new.resolve():
            continue
        old.parent.mkdir(parents=True, exist_ok=True)
        old.write_text(redirect_html(src_rel, dest), encoding="utf-8")
        print("stub", src_rel, "->", dest)

    (ROOT / "index.html").write_text(redirect_html("index.html", "de/"), encoding="utf-8")
    print("root -> de/")


if __name__ == "__main__":
    main()
