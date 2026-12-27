"""Briques partagées : faits confirmés, voies, en-tête, pied de page, images, formulaires."""
import html
import re
import math

import catalog
from campaign import SHOW_FILM

SITE_URL = "https://www.ameribridge-univ.org"
PHONE = "+1 (302) 293-7499"
TEL = "+13022937499"
EMAIL = "contact@ameribridge-univ.org"
ADDRESS = ["1201 North Market Street", "Suite 111-P25", "Wilmington, DE 19801", "United States"]
FORM_URL = "https://formspree.io/f/xaqgkpjw"

LANG = "en"
FR_PAGES = {"index.html", "english-program.html", "apply.html",
            "privacy-policy.html", "terms.html", "cookie-policy.html", "application-terms.html",
            "payment-refunds.html", "admission-policy.html"}

# Programmes ouverts à la candidature (code envoyé au serveur, page du programme).
PROGRAM_CODES = {"mgph": "master-global-public-health", "phd": "phd-health-sciences"}


def set_lang(code):
    global LANG
    LANG = code


def t(en, fr=None):
    """Texte dans la langue de la page en cours. En français, les signes doubles
    ne partent jamais seuls à la ligne (espace insécable)."""
    if LANG == "fr" and fr is not None:
        return re.sub(r" ([?!:;»])", "\u00a0\\1", fr).replace("« ", "«\u00a0")
    return en


def url(page, anchor=""):
    prefix = "/fr/" if LANG == "fr" and page in FR_PAGES else "/"
    target = prefix if page == "index.html" else prefix + page
    return target + (f"#{anchor}" if anchor else "")


# Numéro d'enregistrement dans le Delaware et registre officiel.
DE_FILE_NUMBER = "10590745"
DE_REGISTRY = "https://icis.corp.delaware.gov/ecorp/entitysearch/namesearch.aspx"


def registration_faq():
    registry = f'<a href="{DE_REGISTRY}" target="_blank" rel="noopener">{t("the official state registry", "le registre officiel de l’État")}</a>'
    return (t("Is AmeriBridge officially registered?", "AmeriBridge est-elle officiellement enregistrée ?"),
            t(f"Yes. AmeriBridge University Inc has been registered with the Delaware Secretary of State since April 20, 2026, file number {DE_FILE_NUMBER}. You can check it on {registry}. This registration confirms that the organization exists; it is not an accreditation.",
              f"Oui. AmeriBridge University Inc est enregistrée auprès du Secrétaire d’État du Delaware depuis le 20 avril 2026, sous le numéro {DE_FILE_NUMBER}. Vous pouvez le vérifier sur {registry}. Cet enregistrement confirme que l’organisme existe ; ce n’est pas une accréditation."))


def register_url(program=""):
    """Page de candidature ; le programme peut y être déjà choisi."""
    return url("apply.html") + (f"?program={program}" if program else "")


def wa_url(text=None):
    from urllib.parse import quote
    text = text or t("Hello, I would like information about the Master of Global Public Health or the PhD in Health Sciences.",
                     "Bonjour, je souhaite des informations sur le Master of Global Public Health ou le PhD in Health Sciences.")
    return f"https://wa.me/{TEL.lstrip('+')}?text={quote(text)}"


WA_GLYPH = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="{}"/></svg>')
_wa_path = ""


def load_wa(path):
    global _wa_path
    import re
    _wa_path = re.search(r' d="([^"]+)"', path.read_text()).group(1)


def wa_icon(cls=""):
    svg = WA_GLYPH.format(_wa_path)
    return svg.replace("<svg ", f'<svg class="{cls}" ', 1) if cls else svg


# ---------------------------------------------------------------- Double Voie
def lane_paths(start, heading, segments, u, r):
    """Deux tracés parallèles autour d'un axe fait de droites et de quarts de cercle.

    Rapport canard 4u : écart 1u : or 2u. L'or reste à droite du sens de marche.
    """
    assert r >= 8 * u, "rayon inférieur à 8u"
    out = []
    for offset, width, cls in ((-1.5 * u, 4 * u, "t"), (2.5 * u, 2 * u, "g")):
        (x, y), h = start, math.radians(heading)
        normal = lambda a: (-math.sin(a), math.cos(a))
        nx, ny = normal(h)
        d = [f"M{x + nx * offset:.1f} {y + ny * offset:.1f}"]
        for kind, val in segments:
            if kind == "L":
                assert val >= 0, f"segment négatif {val}"
                x, y = x + math.cos(h) * val, y + math.sin(h) * val
                nx, ny = normal(h)
                d.append(f"L{x + nx * offset:.1f} {y + ny * offset:.1f}")
            else:
                s = 1 if val > 0 else -1
                nx, ny = normal(h)
                cx, cy = x + nx * r * s, y + ny * r * s
                a = math.atan2(y - cy, x - cx) + s * math.pi / 2
                x, y = cx + r * math.cos(a), cy + r * math.sin(a)
                h += math.radians(val)
                nx, ny = normal(h)
                radius = r - s * offset
                d.append(f"A{radius:.1f} {radius:.1f} 0 0 {1 if s > 0 else 0} "
                         f"{x + nx * offset:.1f} {y + ny * offset:.1f}")
        out.append(f'<path class="{cls}" pathLength="1" stroke-width="{width:g}" d="{" ".join(d)}"/>')
    return "".join(out)


def lanes(view, route, u, r=None, cls="", fit="xMidYMid slice"):
    start, heading, segments = route
    return (f'<svg class="lanes {cls}" viewBox="0 0 {view[0]} {view[1]}" preserveAspectRatio="{fit}" '
            f'aria-hidden="true" focusable="false">{lane_paths(start, heading, segments, u, r or 12 * u)}</svg>')


# ---------------------------------------------------------------- images
def img(name, widths, sizes, alt="", ratio=None, cls="", lazy=True):
    from PIL import Image
    from pathlib import Path
    first = Path(__file__).resolve().parent.parent / f"assets/img/{name}-{widths[0]}.webp"
    w, h = Image.open(first).size
    srcset = ", ".join(f"/assets/img/{name}-{x}.webp {x}w" for x in widths)
    return (f'<img src="/assets/img/{name}-{widths[0]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{html.escape(alt)}"'
            f'{" class=%s" % chr(34) + cls + chr(34) if cls else ""}'
            f'{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""} decoding="async">')


def layered(name, alt, route, sizes="(max-width: 860px) 92vw, 44vw", cls="", u=11):
    """Personne devant les voies : fond, voies, détourage, alignés au pixel près."""
    return (f'<div class="layered {cls}">{img(name, (640, 1080), sizes, alt)}'
            f'{lanes((1080, 1350), route, u)}'
            f'{img(name + "-cut", (640, 1080), sizes, "", cls="cut")}</div>')


def photo(name, widths, alt, shape="r32", sizes="(max-width: 860px) 92vw, 46vw"):
    return f'<figure class="photo {shape} wipe">{img(name, widths, sizes, alt)}</figure>'


def illustration_note():
    return t("Photographs are for illustration.", "Photographies d’illustration.")


# ---------------------------------------------------------------- académique
def avail(state=False):
    """Indicateur de disponibilité.

    True : candidatures ouvertes (Master of Global Public Health, PhD) ;
    "prep" : cours de la préparation en anglais, étape 1 du parcours ;
    "partial" : catégorie dont un seul programme est ouvert ;
    False : Coming Soon.
    """
    if state is True:
        return f'<span class="avail open">{t("Open for applications", "Candidatures ouvertes")}</span>'
    if state == "prep":
        return f'<span class="avail prep">{t("Step 1 · from January 18, 2027", "Étape 1 · dès le 18 janvier 2027")}</span>'
    if state == "partial":
        return f'<span class="avail open">{t("Global Public Health: open", "Santé publique mondiale : ouvert")}</span>'
    return f'<span class="avail">{t("Coming Soon", "Bientôt")}</span>'


# Les voies des cartes : derrière la personne détourée, ou dans un coin libre de la photo.
CARD_ROUTES = {"k-masters": ((-80, 640), 0, [("L", 760), ("A", -90), ("L", 800)]),
               "k-english": ((1160, 640), 180, [("L", 760), ("A", 90), ("L", 800)])}
CORNER_ROUTE = ((1680, 150), 180, [("L", 190), ("A", 90), ("L", 260)])


def category_card(c):
    key, wide = c["photo"], c["key"] in ("certificate", "doctoral")
    name, line, sample, cta, alt = (t(*c[k]) for k in ("name", "line", "sample", "cta", "alt"))
    sizes = "(max-width: 760px) 100vw, 58vw" if wide else "(max-width: 760px) 100vw, 42vw"
    if wide:
        art = (f'<picture><source media="(max-width: 760px)" srcset="/assets/img/{key}-t-640.webp 640w, /assets/img/{key}-t-1080.webp 1080w" sizes="100vw">'
               f'{img(key + "-w", (800, 1600), sizes, alt)}</picture>'
               f'{lanes((1600, 1066), CORNER_ROUTE, 11, fit="xMaxYMin slice")}')
    else:
        art = (f'{img(key + "-t", (640, 1080), sizes, alt)}{lanes((1080, 1350), CARD_ROUTES[key], 10)}'
               f'{img(key + "-t-cut", (640, 1080), sizes, "", cls="cut")}')
    return (f'<article class="acard acard-{c["key"]} reveal"><div class="acard-art">{art}</div>{avail(c["open"])}'
            f'<div class="acard-body"><h3><a href="{url(c["page"])}">{name}</a></h3><p class="acard-line">{line}</p>'
            f'<p class="data">{sample}</p><span class="more" aria-hidden="true">{cta}<i></i></span></div></article>')


def category_grid():
    return f'<div class="mosaic">{"".join(category_card(c) for c in catalog.CATEGORIES)}</div>'


def program_card(slug, cls="", heading="h3"):
    p = catalog.BY_SLUG[slug]
    sizes = "(max-width: 760px) 100vw, 50vw" if "wide" in cls else "(max-width: 760px) 100vw, 32vw"
    art = img(p["photo"] + "-t", (640, 1080), sizes, p["alt"])
    if "wide" in cls or "half" in cls:
        # Carte large sur ordinateur : recadrage paysage ; recadrage portrait sur téléphone.
        land = ", ".join(f'/assets/img/{p["photo"]}-w-{w}.webp {w}w' for w in (800, 1600))
        art = f'<picture><source media="(min-width: 761px)" srcset="{land}" sizes="{sizes}">{art}</picture>'
    return (f'<article class="pcard {cls} reveal">{art}{avail(p.get("open"))}'
            f'<div class="pcard-body"><{heading}><a href="{url(slug + ".html")}">{html.escape(p["name"], quote=False)}</a></{heading}>'
            f'<p>{p["hook"]}</p></div></article>')


# ---------------------------------------------------------------- parcours
# Le virage final de la voie : SVG à taille fixe (160 × 160), aligné sur la bande CSS (u = 2 px).
PATH_TURN = ((0, 150), 0, [("L", 40), ("A", -90), ("L", 24)])


def path_steps(program=None):
    """Les quatre étapes du parcours. program : None (les deux), "mgph" ou "phd"."""
    join = {None: t("Master’s and PhD: June 18, 2027", "Master et PhD : 18 juin 2027"),
            "mgph": t("June 18, 2027", "18 juin 2027"),
            "phd": t("June 18, 2027", "18 juin 2027")}[program]
    which = {None: t("Master of Global Public Health or PhD in Health Sciences.", "Master of Global Public Health ou PhD in Health Sciences."),
             "mgph": t("The Master of Global Public Health. You apply online.", "Le Master of Global Public Health. Vous candidatez en ligne."),
             "phd": t("The PhD in Health Sciences. You apply online.", "Le PhD in Health Sciences. Vous candidatez en ligne.")}[program]
    return [
        (t("Now", "Dès maintenant"), t("Choose your program", "Choisir son programme"), which),
        (t("From January 18, 2027", "Dès le 18 janvier 2027"), t("Prepare your English", "Préparer son anglais"),
         t("Academic and medical English, online, as the first step of your path.", "Anglais académique et médical, en ligne : la première étape de votre parcours.")),
        (t("January to June 2027", "De janvier à juin 2027"), t("Build your skills", "Développer ses compétences"),
         t("Speaking, academic writing, reports and presentations, in the language of your program.", "Prise de parole, écriture académique, rapports et présentations, dans la langue de votre programme.")),
        (join, t("Join your university program", "Intégrer son programme universitaire"),
         t("You join your program once its admission requirements are met.", "Vous intégrez votre programme une fois ses conditions d’admission remplies.")),
    ]


def path_section(program=None, anchor="path", shade="navy"):
    """Le parcours en quatre étapes sur la Double Voie : une bande horizontale qui se relève à la fin."""
    items = "".join(f'<li><p class="when">{when}</p><h3>{title}</h3><p>{text}</p></li>' for when, title, text in path_steps(program))
    turn = lanes((160, 160), PATH_TURN, 2, 48, "path-turn", "xMinYMin meet")
    return f'''<section class="sec {shade} path-sec" id="{anchor}"><div class="wrap">
<div class="path-head reveal"><h2>{t("Your path, <em>step by step.</em>", "Votre parcours, <em>étape par étape.</em>")}</h2>
<p class="lead">{t("English is the starting point. Your university program is the destination.", "L’anglais est le point de départ. Votre programme universitaire est la destination.")}</p></div>
<div class="path reveal"><span class="path-track" aria-hidden="true">{turn}</span><ol>{items}</ol></div>
<p class="path-note">{t("Admission to the Master’s or the PhD is decided by the admissions committee. The preparation does not guarantee admission.", "L’admission au Master ou au PhD est décidée par le comité d’admission. La préparation ne garantit pas l’admission.")}</p>
</div></section>'''


# ---------------------------------------------------------------- gabarit
NAV = [("about.html", "About", "À propos"),
       ("academics", "Academics", "Formations"),
       ("english-program.html", "English Preparation", "Préparation en anglais"),
       ("admissions.html", "Admissions", "Admissions"),
       ("contact.html", "Contact", "Contact")]
ACADEMIC_PAGES = {"programs.html"} | {c["page"] for c in catalog.CATEGORIES if c["key"] != "english"} | {f"{s}.html" for s in catalog.BY_SLUG}


def mega_menu(page):
    def item(href, label):
        current = ' aria-current="page"' if href.lstrip("/") == page else ""
        return f'<li><a href="{href}"{current}>{label}</a></li>'

    columns = []
    for c in catalog.CATEGORIES:
        key = c["key"]
        if key == "certificate":
            items = "".join(item(url(p["slug"] + ".html"), p["name"]) for p in catalog.CERTIFICATES if p["group"] != "english")
        elif key == "masters":
            items = "".join(item(url(p["slug"] + ".html"), p["short"]) for p in catalog.MASTERS)
        elif key == "doctoral":
            items = item(url(catalog.PHD["slug"] + ".html"), catalog.PHD["name"])
        else:
            items = (item(url("english-program.html"), t("How the preparation works", "La préparation"))
                     + "".join(item(url(p["slug"] + ".html"), p["name"]) for p in catalog.CERTIFICATES if p["group"] == "english"))
        columns.append(
            f'<div class="mega-col mega-{key}"><a class="mega-head" href="{url(c["page"])}">'
            f'<img src="/assets/img/{c["photo"]}-w-800.webp" width="800" height="533" alt="" loading="lazy" decoding="async">'
            f'<strong>{t(*c["name"])}</strong></a>{avail(c["open"])}<ul>{items}</ul></div>')
    note = f'<a class="more" href="{url("programs.html")}">{t("All academic programs", "Toutes les formations (en anglais)")}<i></i></a>'
    return f'<div class="mega" id="mega"><div class="mega-grid">{"".join(columns)}</div><div class="mega-foot">{note}</div></div>'


def cta_label(page=""):
    """Le bouton permanent mène à la candidature au Master ou au PhD."""
    return t("Apply", "Candidater")


def header(page):
    items = [f'<a class="home-link" href="{url("index.html")}"{" aria-current=" + chr(34) + "page" + chr(34) if page == "index.html" else ""}>{t("Home", "Accueil")}</a>']
    for p, en, fr in NAV:
        if p == "academics":
            current = " current" if page in ACADEMIC_PAGES else ""
            items.append(
                f'<div class="has-mega{current}"><a class="mega-link" href="{url("programs.html")}"'
                f'{" aria-current=" + chr(34) + "page" + chr(34) if page == "programs.html" else ""}>{t(en, fr)}</a>'
                f'<button type="button" class="mega-btn" aria-expanded="false" aria-controls="mega" '
                f'aria-label="{t("Show academic programs", "Afficher les formations")}"><i aria-hidden="true"></i></button>'
                f'{mega_menu(page)}</div>')
        else:
            current = ' aria-current="page"' if p == page else ""
            items.append(f'<a href="{url(p)}"{current}>{t(en, fr)}</a>')
    items = "".join(items)
    other = "fr" if LANG == "en" else "en"
    if page in FR_PAGES:
        href = ("/fr/" if other == "fr" else "/") + ("" if page == "index.html" else page)
    else:
        href = "/fr/" if other == "fr" else "/"
    switch = (f'<a class="lang" href="{href}" hreflang="{other}" lang="{other}">'
              f'{"Français" if other == "fr" else "English"}</a>')
    return f'''<a class="skip" href="#main">{t("Skip to content", "Aller au contenu")}</a>
<div class="announce"><a href="{register_url()}"><span class="long">{t("Master of Global Public Health · PhD in Health Sciences · applications open", "Master of Global Public Health · PhD in Health Sciences · candidatures ouvertes")}</span><span class="short">{t("Master · PhD · applications open", "Master · PhD · candidatures ouvertes")}</span> <u>{t("Apply", "Candidater")}</u></a></div>
<header class="top"><div class="wrap">
<a class="brand" href="{url("index.html")}"><img src="/assets/img/logo-white.svg" width="172" height="46" alt="AmeriBridge University — {t("home", "accueil")}"></a>
<button class="burger" aria-expanded="false" aria-controls="nav" aria-label="{t("Menu", "Menu")}"><span></span><span></span><span></span></button>
<nav class="nav" id="nav" aria-label="{t("Main", "Principale")}">{items}{switch}<a class="btn small" href="{register_url()}">{cta_label(page)}</a></nav>
</div></header>'''


def footer(page=""):
    studies = "".join(f'<li><a href="{url(c["page"])}">{t(*c["name"])}</a></li>' for c in catalog.CATEGORIES)
    return f'''<footer class="foot"><div class="wrap">
<div class="cols">
<div><img src="/assets/img/logo-white.svg" width="200" height="53" alt="AmeriBridge University" loading="lazy">
<p>{t("An American online university in its launch phase.", "Une université américaine en ligne, en phase de lancement.")}<br>{t("Registered in the State of Delaware, file no.", "Enregistrée dans l’État du Delaware, n°")} {DE_FILE_NUMBER}</p></div>
<div><h2>{t("Academics", "Formations")}</h2><ul>{studies}
<li><a href="{url("admissions.html")}">Admissions</a></li></ul></div>
<div><h2>{t("University", "Université")}</h2><ul>
<li><a href="{url("about.html")}">{t("About", "À propos")}</a></li>
<li><a href="{register_url()}">{t("Apply", "Candidater")}</a></li>
<li><a href="{url("contact.html")}">Contact</a></li>
<li><a href="{url("privacy-policy.html")}">{t("Privacy policy", "Confidentialité")}</a></li></ul></div>
<div><h2>Contact</h2><ul>
<li><a href="{wa_url()}" rel="noopener">WhatsApp {PHONE}</a></li>
<li><a href="tel:{TEL}">{t("Call", "Appeler")} {PHONE}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<address>{"<br>".join(ADDRESS)}</address></div>
</div>
<div class="base"><p>© 2026 AmeriBridge University</p></div>
</div></footer>
<div class="dock"><a class="btn reg" href="{register_url()}">{cta_label(page)}</a><a class="float" href="{wa_url()}" rel="noopener" aria-label="{t("Write to us on WhatsApp", "Écrivez-nous sur WhatsApp")}">{wa_icon()}</a></div>'''


def page(name, title, description, body, key="", preload="", robots="", styles=""):
    path = ("fr/" if LANG == "fr" else "") + ("" if name == "index.html" else name)
    alternates = ""
    if name in FR_PAGES:
        base = "" if name == "index.html" else name
        alternates = (f'<link rel="alternate" hreflang="en" href="{SITE_URL}/{base}">'
                      f'<link rel="alternate" hreflang="fr" href="{SITE_URL}/fr/{base}">'
                      f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/{base}">')
    e = html.escape
    robot = f'<meta name="robots" content="{robots}">' if robots else ""
    return f'''<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">{robot}
<link rel="canonical" href="{SITE_URL}/{path}">{alternates}
<meta property="og:type" content="website"><meta property="og:site_name" content="AmeriBridge University">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{SITE_URL}/{path}"><meta property="og:image" content="{SITE_URL}/assets/img/share.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#001F3F">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>{preload}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,500&family=PT+Mono&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<link rel="stylesheet" href="/assets/css/ab.css">{styles}
<script>document.documentElement.classList.add("js")</script>
<script src="/assets/js/ab.js" defer></script>
</head>
<body data-page="{key}">
{header(name)}
<main id="main">
{body}
</main>
{footer(name)}
</body>
</html>
'''


# ---------------------------------------------------------------- formulaires
def field(name, label, kind="text", required=True, full=False, extra="", hint="", options=None, maxlength=1000):
    req = " required" if required else ""
    optional = "" if required else f' <small>({t("optional", "facultatif")})</small>'
    cls = "field full" if full else "field"
    if kind == "select":
        opts = f'<option value="" disabled selected>{t("Choose…", "Choisir…")}</option>' + "".join(
            f'<option value="{html.escape(v)}">{label_}</option>' for v, label_ in options)
        control = f'<select id="{name}" name="{name}"{req}>{opts}</select>'
    elif kind == "file":
        control = f'<input id="{name}" name="{name}" type="file" accept="application/pdf,.pdf"{req} {extra}>'
    elif kind == "textarea":
        control = f'<textarea id="{name}" name="{name}" maxlength="{maxlength}"{req} {extra}></textarea>'
    else:
        control = f'<input id="{name}" name="{name}" type="{kind}"{req} {extra}>'
    note = f"<small>{hint}</small>" if hint else ""
    return f'<div class="{cls}"><label for="{name}">{label}{optional}</label>{control}{note}</div>'


def hidden(pairs):
    return "".join(f'<input type="hidden" name="{k}" value="{html.escape(v)}">' for k, v in pairs)


def consent(text, name="contact_consent"):
    return (f'<div class="consent-wrap full"><label class="consent"><input type="checkbox" id="{name}" '
            f'name="{name}" required><span>{text}</span></label></div>')


HONEYPOT = '<input type="text" name="_gotcha" class="vh" tabindex="-1" autocomplete="off" aria-hidden="true">'


# ---------------------------------------------------------------- vidéo de présentation
FILM = "/assets/video/admissions-2027"
FILM_CHAPTERS = [(0.45, "The university", "L’université"), (14.4, "Two programs", "Deux programmes"),
                 (26.7, "Your path", "Votre parcours"), (43.3, "How you study", "Vos études"),
                 (52.9, "Applying", "La candidature")]
FILM_TRANSCRIPT = [
    ("A U.S. university… Wherever you are. AmeriBridge University is a private online university, based in Wilmington, "
     "Delaware. Its focus: health, and research.",
     "Une université américaine… Là où vous êtes. AmeriBridge University est une université privée en ligne, basée à Wilmington, "
     "dans le Delaware. Sa priorité : la santé, et la recherche."),
    ("From certificates to the doctorate, it builds a complete path. For 2027, two programs are open for applications: "
     "the Master of Global Public Health… and the PhD in Health Sciences.",
     "Des certificats au doctorat, elle bâtit un parcours complet. Pour 2027, deux programmes sont ouverts à la candidature : "
     "le Master of Global Public Health… et le PhD in Health Sciences."),
    ("Your path is clear. You choose your program. You apply online. On January 18, 2027, your path begins with academic "
     "and medical English. You meet the admission requirements… and on June 18, once admitted, you start your program.",
     "Votre chemin est clair. Vous choisissez votre programme. Vous candidatez en ligne. Le 18 janvier 2027, votre parcours commence "
     "par l’anglais académique et médical. Vous remplissez les conditions d’admission… et le 18 juin, une fois admis, vous intégrez votre programme."),
    ("You study where you live, in an American academic setting: credits, an admissions committee, written rules. "
     "And supervised research, at the heart of health.",
     "Vous étudiez là où vous vivez, dans un cadre académique américain : des crédits, un comité d’admission, des règles écrites. "
     "Et une recherche encadrée, au cœur de la santé."),
    ("Your application? From your phone, in six steps. The fees are published. Today, only USD 20, for the review of your file. "
     "And the admissions team answers you, on WhatsApp or by e-mail.",
     "Votre candidature ? Depuis votre téléphone, en six étapes. Les frais sont publiés. Aujourd’hui, seulement 20 dollars, "
     "pour l’examen de votre dossier. Et l’équipe des admissions vous répond, sur WhatsApp ou par e-mail."),
    ("Choose your program. Start your application.", "Choisissez votre programme. Commencez votre candidature."),
]


def film(cta, cls="", autoplay=False):
    """Vidéo de présentation (voix française) sous le héros. Lecture au clic, ou, si `autoplay`, lecture sans le son
    dès que la section est visible (bouton pour activer le son) ;
    sous-titres français ou anglais selon la page ; chapitres qui suivent la lecture ; transcription.
    `cta` : le bloc d'action placé à côté (bouton et mention des frais)."""
    if not SHOW_FILM:
        return ""
    tracks = [("fr", "-fr", "Français"), ("en", "-en", "English")]
    if LANG == "en":
        tracks.reverse()
    track_html = "".join(f'<track kind="captions" src="{FILM}{suffix}.vtt" srclang="{code}" label="{label}"{" default" if i == 0 else ""}>'
                         for i, (code, suffix, label) in enumerate(tracks))
    chapters = "".join(f'<li><button type="button" data-at="{at}"><span class="film-n">{i + 1:02d}</span>'
                       f'<span class="film-c">{t(en, fr)}</span><i aria-hidden="true"></i></button></li>'
                       for i, (at, en, fr) in enumerate(FILM_CHAPTERS))
    text = "".join(f"<p>{t(en, fr)}</p>" for en, fr in FILM_TRANSCRIPT)
    kick = t("Video · 1 min 12 · in French, English subtitles", "Vidéo · 1 min 12 · sous-titrée")
    return f'''<section class="film{" " + cls if cls else ""}"{" data-autoplay" if autoplay else ""} id="video" aria-labelledby="film-title"><div class="wrap">
<div class="film-head reveal">
<p class="film-kick">{kick}</p>
<h2 id="film-title">{t("The whole path, <em>in one video.</em>", "Tout le parcours, <em>en une vidéo.</em>")}</h2>
<p class="lead">{t("The university, the two programs, the dates and how to apply, in 72 seconds.", "L’université, les deux programmes, les dates et la candidature, en 72 secondes.")}</p>
</div>
<div class="film-stage reveal">
<figure class="film-player" data-film="admissions-2027-fr">
<video controls playsinline preload="none" width="1920" height="1080" poster="{FILM}-fr-affiche.jpg"
 aria-label="{t("AmeriBridge University, Admissions 2027: presentation video, 1 min 12, in French with English subtitles", "AmeriBridge University, Admissions 2027 : vidéo de présentation, 1 min 12, sous-titrée en français")}">
<source src="{FILM}-fr-1080.mp4" type="video/mp4" media="(min-width: 900px)">
<source src="{FILM}-fr-720.mp4" type="video/mp4">
{track_html}
</video>
<button type="button" class="film-play" data-film-play hidden aria-label="{t("Play the video (1 min 12, with sound and subtitles)", "Lire la vidéo (1 min 12, avec le son et les sous-titres)")}">
<span class="film-play-icon" aria-hidden="true"></span><span>{t("Play the video", "Lire la vidéo")}</span><span class="film-play-time" aria-hidden="true">1:12</span></button>
<button type="button" class="film-sound" data-film-sound hidden>{t("Turn on the sound", "Activer le son")}</button>
</figure>
</div>
<ol class="film-chapters" aria-label="{t("Chapters", "Chapitres")}">{chapters}</ol>
<div class="film-cta reveal">{cta}</div>
<details class="film-transcript"><summary>{t("Read the transcript", "Lire la transcription")}</summary>{text}</details>
</div></section>
'''
