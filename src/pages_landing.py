"""Campagne « Admissions 2027 » : pages d'arrivée des annonces, candidature par étapes, confirmation.

    /admissions-2027                  les deux programmes (indexée)
    /admissions-2027/master | phd     message adapté à l'annonce (noindex)
    /admissions-2027/apply            candidature en étapes, puis paiement Stripe
    /admissions-2027/confirmation     confirmation après vérification du paiement

Deux modes, réglés dans campaign.py. En mode « interest », le bouton principal mène au formulaire #notify
(gratuit, sans pièces ni paiement) et /apply affiche ce même formulaire au lieu de la candidature.
"""
import html
import json
import os

import campaign
import catalog
import kit
from campaign import INTEREST, BOOKING_URL
from kit import (SITE_URL, PHONE, TEL, EMAIL, ADDRESS, FORM_URL, t, url, wa_url, wa_icon, img, lanes,
                 hidden, field, HONEYPOT)
from pages_inner import TUITION, FEES

BASE = "admissions-2027"
VARIANTS = {None: "", "mgph": "master", "phd": "phd"}

# Identifiants publics de mesure (pas des secrets). Vides : aucun outil tiers n'est chargé, aucun bandeau.
PIXEL_ID = os.environ.get("AB_PIXEL_ID", "")
GA4_ID = os.environ.get("AB_GA4_ID", "")


def path(sub="", query=""):
    p = ("/fr/" if kit.LANG == "fr" else "/") + BASE + (f"/{sub}" if sub else "")
    return p + (f"?{query}" if query else "")


def apply_url(program=""):
    return path("apply", f"program={program}" if program else "")


def either_mode(interest, application):
    return interest if INTEREST else application


def goal(place, program="", cls="btn", label=""):
    """Le bouton principal, partout le même : laisser ses coordonnées ou candidater, selon le mode."""
    if INTEREST:
        pick = f' data-pick="{program}"' if program else ""
        return f'<a class="{cls}" data-cta="{place}"{pick} href="#notify">{label or t("Get notified", "Être informé de l’ouverture")}</a>'
    return f'<a class="{cls}" data-cta="{place}" href="{apply_url(program)}">{label or t("Start your application", "Commencer ma candidature")}</a>'


def goal_note():
    return either_mode(t("Free. No payment is requested.", "Gratuit. Aucun paiement ne vous est demandé."),
                       t("Online · Application fee USD 20, non-refundable", "En ligne · Frais de candidature 20 $ US, non remboursables"))


def booking(place, cls):
    """Second choix, jamais obligatoire. Rien tant que la page de réservation n'existe pas."""
    if not BOOKING_URL:
        return ""
    return (f'<a class="{cls}" data-booking="{place}" href="{html.escape(BOOKING_URL)}" target="_blank" rel="noopener">'
            f'{t("Book an Admissions Call", "Réserver un appel de 15 minutes")}</a>')


def policy(name):
    """Pages légales : en français quand la page l'est."""
    return ("/fr/" if kit.LANG == "fr" else "/") + name


# ------------------------------------------------------------------ gabarit
def shell(sub, title, description, body, *, key, robots="", share="lp-share.jpg", preload="", chrome="landing", extra_head=""):
    e = html.escape
    rel = BASE + (f"/{sub}" if sub else "")
    here = f'{SITE_URL}/{"fr/" if kit.LANG == "fr" else ""}{rel}'
    alternates = (f'<link rel="alternate" hreflang="en" href="{SITE_URL}/{rel}">'
                  f'<link rel="alternate" hreflang="fr" href="{SITE_URL}/fr/{rel}">'
                  f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/{rel}">')
    robot = f'<meta name="robots" content="{robots}">' if robots else ""
    config = json.dumps({"pixel": PIXEL_ID, "ga4": GA4_ID, "policy": policy("cookie-policy.html")})
    return f'''<!DOCTYPE html>
<html lang="{kit.LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">{robot}
<link rel="canonical" href="{here}">{alternates}
<meta property="og:type" content="website"><meta property="og:site_name" content="AmeriBridge University">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{here}"><meta property="og:image" content="{SITE_URL}/assets/img/{share}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#001F3F">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>{preload}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,500&family=PT+Mono&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<link rel="stylesheet" href="/assets/css/ab.css">
<link rel="stylesheet" href="/assets/css/lp.css">{extra_head}
<script>document.documentElement.classList.add("js");window.AB_MEASURE={config}</script>
<script src="/assets/js/ab.js" defer></script>
<script src="/assets/js/lp.js" defer></script>
</head>
<body data-page="{key}" class="lp {chrome}{" interest" if INTEREST else ""}">
<a class="skip" href="#main">{t("Skip to content", "Aller au contenu")}</a>
{body}
</body>
</html>
'''


def lang_switch(sub):
    other = "fr" if kit.LANG == "en" else "en"
    href = ("/fr/" if other == "fr" else "/") + BASE + (f"/{sub}" if sub else "")
    return (f'<a class="lang" data-keep-query href="{href}" hreflang="{other}" lang="{other}">'
            f'{"Français" if other == "fr" else "English"}</a>')


def logo(width=148):
    return (f'<a class="brand" href="{url("index.html")}"><img src="/assets/img/logo-white.svg" width="{width}" height="{round(width * 46 / 172)}" '
            f'alt="AmeriBridge University — {t("home page", "accueil du site")}"></a>')


def top(sub, program):
    return f'''<header class="lp-top"><div class="lp-top-in">
{logo()}
<div class="lp-top-side">{lang_switch(sub)}{goal("header", program or "", "btn small", either_mode(t("Get notified", "Être informé"), t("Apply", "Candidater")))}</div>
</div></header>'''


def foot():
    links = [(policy("admission-policy.html"), t("Admission policy", "Politique d’admission")),
             (policy("application-terms.html"), t("Application terms", "Conditions de candidature")),
             (policy("payment-refunds.html"), t("Payment and refunds", "Paiement et remboursements")),
             (policy("terms.html"), t("Terms of use", "Conditions d’utilisation")),
             (policy("privacy-policy.html"), t("Privacy policy", "Politique de confidentialité")),
             (policy("cookie-policy.html"), t("Cookie policy", "Politique des cookies"))]
    items = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in links)
    manage = f'<li data-measure hidden><button type="button" class="linkish" data-consent-open>{t("Measurement choices", "Choix de mesure")}</button></li>'
    return f'''<footer class="foot lp-foot"><div class="wrap">
<div class="lp-foot-cols">
<div><img src="/assets/img/logo-white.svg" width="200" height="53" alt="AmeriBridge University" loading="lazy">
<p>{t("An American online university in its launch phase.", "Une université américaine en ligne, en phase de lancement.")}</p>
<p><a href="{url("index.html")}">{t("Visit the university website", "Voir le site de l’université")}</a></p></div>
<div><h2>{t("Contact", "Contact")}</h2><ul>
<li><a href="{wa_url()}" rel="noopener">WhatsApp {PHONE}</a></li>
<li><a href="tel:{TEL}">{t("Call", "Appeler")} {PHONE}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<address>{"<br>".join(ADDRESS)}</address></div>
<div><h2>{t("Policies", "Politiques")}</h2><ul>{items}{manage}</ul></div>
</div>
<div class="base"><p>© 2026 AmeriBridge University</p></div>
</div></footer>'''


def dock(program):
    return (f'<div class="dock lp-dock">{goal("dock", program or "", "btn reg")}'
            f'<a class="float" href="{wa_url()}" rel="noopener" aria-label="{t("Ask a question on WhatsApp", "Poser une question sur WhatsApp")}">{wa_icon()}</a></div>')


# ------------------------------------------------------------------ 01 hero
def lazy_art(name, widths, view, route, cls, sizes, alt, media, position="xMidYMid"):
    """Fond, Double Voie, détourage : la voie passe derrière les personnes.

    Chaque version n'est téléchargée que pour la largeur d'écran concernée."""
    def source(stem, klass, text, first):
        srcset = ", ".join(f"/assets/img/{stem}-{w}.webp {w}w" for w in widths)
        blank = "data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="
        attr = f' class="{klass}"' if klass else ""
        priority = ' fetchpriority="high"' if first else ""
        return (f'<picture><source media="{media}" srcset="{srcset}" sizes="{sizes}">'
                f'<img{priority}{attr} src="{blank}" alt="{html.escape(text)}" decoding="async"></picture>')
    return (f'<div class="lp-art {cls}">{source(name, "", alt, True)}{lanes(view, route, 14, 150, fit=position + " slice")}'
            f'{source(name + "-cut", "cut", "", False)}</div>')


def hero_art(program):
    duo_alt = t("A health researcher and a graduate student in a laboratory", "Un chercheur en santé et une étudiante dans un laboratoire")
    woman_alt = t("A young health professional in a laboratory, looking at the camera", "Une jeune professionnelle de santé dans un laboratoire, face à l’objectif")
    man_alt = t("A health researcher in a white coat in a laboratory", "Un chercheur en santé en blouse blanche dans un laboratoire")
    if program == "phd":
        wide = lazy_art("lp-chercheur", (1280, 2200), (2200, 1228), ((-120, 400), 0, [("L", 1140), ("A", -90), ("L", 500)]),
                        "wide", "100vw", man_alt, "(min-width: 900px)", "xMinYMid")
        tall = lazy_art("lp-chercheur-m", (640, 1080), (1080, 1187), ((-120, 760), 0, [("L", 830), ("A", -90), ("L", 210), ("A", 90), ("L", 320)]),
                        "tall", "100vw", man_alt, "(max-width: 899px)", "xMidYMin")
    else:
        wide = lazy_art("lp-duo", (1280, 2200), (2200, 1142), ((-120, 385), 0, [("L", 1020), ("A", -90), ("L", 500)]),
                        "wide", "(max-width: 1700px) 120vw, 100vw", duo_alt, "(min-width: 900px)", "xMinYMid")
        tall = lazy_art("lp-femme", (640, 1080), (1080, 1193), ((-120, 735), 0, [("L", 780), ("A", -90), ("L", 175), ("A", 90), ("L", 320)]),
                        "tall", "100vw", woman_alt, "(max-width: 899px)", "xMidYMin")
    return wide + tall


def hero(program):
    titles = {
        None: t("Study at a U.S. university. <em>From your own country.</em>",
                "Étudiez dans une université américaine. <em>Depuis votre pays.</em>"),
        "mgph": t("A Master of Global Public Health, <em>from your own country.</em>",
                  "Un Master of Global Public Health, <em>depuis votre pays.</em>"),
        "phd": t("A PhD in Health Sciences, <em>from your own country.</em>",
                 "Un PhD in Health Sciences, <em>depuis votre pays.</em>"),
    }
    def pick(code, name):
        to = f'data-pick="{code}" href="#notify"' if INTEREST else f'href="{apply_url(code)}"'
        return f'<a data-cta="hero-{code}" {to}>{name}<i aria-hidden="true"></i></a>'

    if program is None:
        offer = (f'<ul class="lp-picks" aria-label="{either_mode(t("Programs starting in 2027", "Programmes de 2027"), t("Programs open for applications", "Programmes ouverts à la candidature"))}">'
                 + "".join(f'<li>{pick(code, name)}</li>' for code, name in (("mgph", "Master of Global Public Health"), ("phd", "PhD in Health Sciences"))) + '</ul>')
    else:
        facts = {"mgph": t("U.S. online university · Master’s · 36\u00a0credit\u00a0hours", "Université américaine en ligne · Master · 36\u00a0crédits"),
                 "phd": t("U.S. online university · Doctorate · research, three years minimum", "Université américaine en ligne · Doctorat · recherche, trois ans minimum")}[program]
        offer = f'<p class="lp-offer">{facts}</p>'
    return f'''<section class="lp-hero {"is-" + program if program else "is-all"}" data-hero>
{hero_art(program)}
<div class="lp-hero-copy">
<h1>{titles[program]}</h1>
{offer}
<p class="lp-date"><span>{t("English preparation starts January 18, 2027", "La préparation en anglais commence le 18 janvier 2027")}</span>
<span>{t("Your program begins June 18, 2027", "Votre programme commence le 18 juin 2027")}</span></p>
<div class="lp-actions">{goal("hero", program or "", "btn lp-main")}
{booking("hero", "lp-second") or f'<a class="lp-second" href="#eligibility">{t("Check your eligibility", "Vérifier mon éligibilité")}</a>'}</div>
<p class="lp-fee">{goal_note()}</p>
</div>
</section>'''


# ------------------------------------------------------------------ 01b vidéo (composant commun, kit.film)
def film(program):
    # La vidéo invite à candidater « aujourd'hui » et à payer 20 $ : elle contredirait le mode « interest ».
    if INTEREST:
        return ""
    return kit.film(goal("video", program or "") + f'<p class="lp-fee">{goal_note()}</p>')


# ------------------------------------------------------------------ 02 découvrir
def discover():
    rows = [(t("Based in", "Siège"), t("Wilmington, Delaware, United States", "Wilmington, Delaware, États-Unis")),
            (t("Status", "Statut"), t("In its launch phase", "En phase de lancement")),
            (t("Study", "Études"), t("Online, with international learners in mind", "En ligne, pensées pour des étudiants internationaux")),
            (t("Fields", "Domaines"), t("Health sciences, public health, research", "Sciences de la santé, santé publique, recherche"))]
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    return f'''<section class="lp-discover" id="discover">
<div class="lp-bridge wipe">{img("bridge", (800, 1600, 2400), "(max-width: 900px) 100vw, 55vw", t("A long road bridge crossing deep blue water, seen from above", "Un long pont routier traversant une eau bleu profond, vu du ciel"))}
{lanes((1000, 1200), ((-80, 900), 0, [("L", 700), ("A", -90), ("L", 900)]), 12)}</div>
<div class="lp-discover-text reveal">
<h2>{t("An American university, <em>a bridge to you.</em>", "Une université américaine, <em>un pont jusqu’à vous.</em>")}</h2>
<p class="lead">{t("AmeriBridge University connects American-style higher education with learners around the world, starting with health and research.",
                   "AmeriBridge University relie l’enseignement supérieur à l’américaine à des étudiants du monde entier, d’abord en santé et en recherche.")}</p>
<dl class="facts">{facts}</dl>
</div></section>'''


# ------------------------------------------------------------------ 03 programmes
def program_cards(program):
    per_credit = TUITION[0][1].replace("USD ", "")
    cards = {
        "mgph": dict(
            title="Master of Global Public Health",
            line=t("Understand and act on health challenges in an interconnected world.", "Comprendre les défis de santé d’un monde interconnecté, et agir."),
            photo=("care", (800, 1600), t("A health worker in scrubs listening to a woman outside her home", "Un soignant en tenue écoutant une femme devant sa maison")),
            facts=[(t("Degree", "Diplôme"), t("Master’s, 36 credit hours", "Master, 36 crédits")),
                   (t("Format", "Format"), t("Online. A 3-credit course runs about 8 to 10 weeks, mostly at your own hours", "En ligne. Un cours de 3 crédits dure environ 8 à 10 semaines, largement à vos horaires")),
                   (t("Entry", "Accès"), t("A previous degree, transcripts, English evidence and an interview", "Un diplôme antérieur, vos relevés, une preuve d’anglais et un entretien")),
                   (t("Tuition", "Scolarité"), t(f"USD {per_credit} per credit hour", f"{per_credit} $ US par crédit")),
                   (t("Starts", "Rentrée"), t("June 18, 2027, after English preparation from January 18", "18 juin 2027, après la préparation en anglais dès le 18 janvier"))],
            more_title=t("What you will learn to do", "Ce que vous apprendrez à faire"),
            more=[t("Analyze global health problems with epidemiological, social and political tools", "Analyser les problèmes de santé mondiale avec les outils de l’épidémiologie et des sciences sociales et politiques"),
                  t("Design, run and evaluate public health interventions", "Concevoir, mener et évaluer des interventions de santé publique"),
                  t("Use data and digital health tools to inform decisions", "Utiliser les données et la santé numérique pour éclairer les décisions"),
                  t("Lead teams and conduct ethical research", "Diriger des équipes et conduire une recherche éthique")],
            structure=t("21 core credits · 3 elective · 3 practicum · 9 dissertation, with a supervisor and a virtual defense",
                        "21 crédits obligatoires · 3 au choix · 3 de stage appliqué · 9 de mémoire, avec un directeur et une soutenance en ligne"),
            page="master-global-public-health.html",
            cta=either_mode(t("Get notified about the Master’s", "Être informé pour le Master"), t("Apply to the Master’s", "Candidater au Master"))),
        "phd": dict(
            title="PhD in Health Sciences",
            line=t("Become an independent researcher and a leader in health.", "Devenir un chercheur autonome et un responsable en santé."),
            photo=("microscope", (800, 1600), t("A researcher looking into a microscope", "Une chercheuse penchée sur un microscope")),
            facts=[(t("Degree", "Diplôme"), t("Doctorate by coursework and research", "Doctorat : cours et recherche")),
                   (t("Duration", "Durée"), t("Three years minimum", "Trois ans minimum")),
                   (t("Entry", "Accès"), t("Master’s in a health field, MD or PharmD, and a research project", "Master en santé, MD ou PharmD, et un projet de recherche")),
                   (t("Tuition", "Scolarité"), t(f"USD {per_credit} per credit hour", f"{per_credit} $ US par crédit")),
                   (t("Starts", "Rentrée"), t("June 18, 2027, after English preparation from January 18", "18 juin 2027, après la préparation en anglais dès le 18 janvier"))],
            more_title=t("What the doctorate asks of you", "Ce que le doctorat exige"),
            more=[t("Original research with local and international supervisors", "Une recherche originale avec des directeurs locaux et internationaux"),
                  t("A progress report every six months", "Un rapport d’avancement tous les six mois"),
                  t("At least two articles in MEDLINE-indexed journals with an impact factor above 1", "Au moins deux articles dans des revues indexées MEDLINE à facteur d’impact supérieur à 1"),
                  t("Three independent reviewers, then a public defense", "Trois évaluateurs indépendants, puis une soutenance publique")],
            structure=t("Fields: public health, biomedical science, clinical research, health policy", "Domaines : santé publique, sciences biomédicales, recherche clinique, politiques de santé"),
            page="phd-health-sciences.html",
            cta=either_mode(t("Get notified about the PhD", "Être informé pour le PhD"), t("Apply to the PhD", "Candidater au PhD"))),
    }
    order = ["phd", "mgph"] if program == "phd" else ["mgph", "phd"]
    out = []
    for code in order:
        c = cards[code]
        name, widths, alt = c["photo"]
        facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["facts"])
        more = "".join(f"<li>{x}</li>" for x in c["more"])
        chosen = " chosen" if code == program else ""
        out.append(f'''<article class="lp-program {code}{chosen} reveal" data-program="{code}">
<div class="lp-program-photo">{img(name, widths, "(max-width: 900px) 100vw, 50vw", alt)}
{lanes((1000, 760), ((1100, 640), 180, [("L", 760), ("A", 90), ("L", 760)]), 10)}</div>
<div class="lp-program-body">
<h3>{c["title"]}</h3>
<p class="lp-program-line">{c["line"]}</p>
<dl class="facts">{facts}</dl>
<details class="lp-more" data-open-event="view_program" data-program="{code}"><summary>{c["more_title"]}</summary><ul class="marks">{more}</ul><p class="data">{c["structure"]}</p>
<p><a class="more" href="{url(c["page"])}">{t("Full program page", "Fiche complète du programme (en anglais)")}<i></i></a></p></details>
{goal("card-" + code, code, label=c["cta"])}
</div></article>''')
    return f'''<section class="lp-programs navy" id="programs"><div class="wrap">
<div class="lp-head reveal"><h2>{t("Choose <em>your program.</em>", "Choisissez <em>votre programme.</em>")}</h2>
<p class="lead">{either_mode(t("Two programs begin in June 2027. Your choice follows you into the form.", "Deux programmes commencent en juin 2027. Votre choix vous suit dans le formulaire."), t("Everyone starts with English on January 18, 2027. Apply for English only, or for English then one of these two programs.", "Tout le monde commence par l’anglais le 18 janvier 2027. Candidatez à l’anglais seul, ou à l’anglais puis l’un de ces deux programmes."))}</p></div>
<div class="lp-program-grid">{"".join(out)}</div>
<p class="lp-english-only reveal">{t("Only English for now?", "Seulement l’anglais pour l’instant ?")} {goal("english-only", "english", "more", t("Apply for English only", "Candidater à l’anglais seul"))}</p>
</div></section>'''


# ------------------------------------------------------------------ 04 pourquoi
def why():
    points = [
        (t("You study where you live", "Vous étudiez là où vous vivez"),
         t("The university is online. No relocation to the United States is needed to follow your courses.", "L’université est en ligne. Suivre vos cours ne demande pas de partir aux États-Unis.")),
        (t("An American academic framework", "Un cadre académique américain"),
         t("Credit hours, an admissions committee, written policies and an academic calendar you can read before applying.", "Des crédits, un comité d’admission, des règles écrites et un calendrier académique consultables avant de candidater.")),
        (t("Built around health", "Pensé pour la santé"),
         t("Epidemiology, biostatistics, health systems, ethics and research methods at the center.", "Épidémiologie, biostatistiques, systèmes de santé, éthique et méthodes de recherche au centre.")),
        (t("Research with supervision", "Une recherche encadrée"),
         t("A supervised dissertation in the Master’s; supervisors and progress reviews in the PhD.", "Un mémoire encadré au Master ; des directeurs et des bilans réguliers au PhD.")),
        (t("English comes first, with you", "L’anglais d’abord, avec vous"),
         t("Your path opens with academic and medical English from January 18, 2027, before your program.", "Votre parcours s’ouvre par l’anglais académique et médical dès le 18 janvier 2027, avant votre programme.")),
    ]
    items = "".join(f'<li class="reveal"><h3>{h}</h3><p>{p}</p></li>' for h, p in points)
    return f'''<section class="lp-why mist" id="why">
<div class="lp-why-photo">{img("night", (640, 1080), "(max-width: 900px) 100vw, 42vw", t("A man wearing headphones studying on his laptop in the evening", "Un homme au casque qui étudie le soir sur son ordinateur"))}
{lanes((1080, 1350), ((-80, 1180), 0, [("L", 820), ("A", -90), ("L", 1400)]), 12)}</div>
<div class="lp-why-text"><h2 class="reveal">{t("Why AmeriBridge <em>fits your life.</em>", "Pourquoi AmeriBridge <em>s’adapte à votre vie.</em>")}</h2>
<ul class="lp-points">{items}</ul></div>
</section>'''


# ------------------------------------------------------------------ 05 parcours
def journey(program):
    which = {"mgph": "Master of Global Public Health", "phd": "PhD in Health Sciences",
             None: t("Master’s or PhD", "Master ou PhD")}[program]
    steps = [
        (t("Today", "Aujourd’hui"), t("Choose your program", "Vous choisissez"),
         either_mode(t("Master’s or PhD. Leave your details: it is free.", "Master ou PhD. Vous laissez vos coordonnées : c’est gratuit."),
                     t("English only, or English then the Master’s or the PhD.", "Anglais seul, ou anglais puis Master ou PhD."))),
        (either_mode(t("When applications open", "À l’ouverture"), t("Today", "Aujourd’hui")), t("You apply", "Vous candidatez"),
         t("Your details, your documents and the USD 20 fee, online.", "Vos informations, vos pièces et les 20 $ US de frais, en ligne.")),
        (t("From January 18, 2027", "Dès le 18 janvier 2027"), t("English preparation", "Préparation en anglais"), t("Academic and medical English, online, in the language of your studies.", "Anglais académique et médical, en ligne, dans la langue de vos études.")),
        (t("Before the program", "Avant le programme"), t("Meet the requirements", "Vous remplissez les conditions"), t("Complete your file, show your English level, attend your interview.", "Vous complétez le dossier, justifiez votre anglais, passez l’entretien.")),
        (t("June 18, 2027", "18 juin 2027"), t("Join your program", "Vous intégrez"), t(f"{which}, once admission is granted.", f"{which}, une fois l’admission accordée.")),
    ]
    items = "".join(f'<li><p class="when">{w}</p><h3>{h}</h3><p>{p}</p></li>' for w, h, p in steps)
    return f'''<section class="lp-journey navy" id="journey"><div class="wrap">
<div class="lp-head reveal"><h2>{t("From today <em>to your first course.</em>", "D’aujourd’hui <em>à votre premier cours.</em>")}</h2>
<p class="lead">{t("English is the first stretch of the road. The program is the destination.", "L’anglais est la première portion du chemin. Le programme est la destination.")}</p></div>
<ol class="lp-road" data-road>{items}</ol>
<p class="lp-note reveal">{t("The English preparation does not guarantee admission. The admissions committee decides after reviewing your complete file.",
                             "La préparation en anglais ne garantit pas l’admission. Le comité d’admission décide après examen de votre dossier complet.")}</p>
</div></section>'''


# ------------------------------------------------------------------ 06 conditions
def requirements(program):
    common = [t("You are at least 18 years old", "Vous avez au moins 18 ans"),
              t("Diplomas and transcripts from recognized institutions, in English or translated", "Diplômes et relevés d’établissements reconnus, en anglais ou traduits"),
              t("Evidence of your English level", "Une preuve de votre niveau d’anglais"),
              t("CV, motivation letter, two recommendation letters, ID or passport, financial declaration", "CV, lettre de motivation, deux lettres de recommandation, pièce d’identité ou passeport, déclaration financière"),
              t("An online interview with the Admissions Committee", "Un entretien en ligne avec le comité d’admission")]
    own = {"mgph": [t("A previous degree certificate and official transcripts", "Un diplôme antérieur et vos relevés officiels")],
           "phd": [t("A master’s degree in a health field, an MD or a PharmD", "Un master dans un domaine de la santé, un MD ou un PharmD"),
                   t("A research project proposal approved by a doctoral supervisor", "Un projet de recherche approuvé par un directeur de thèse")]}
    names = {"mgph": t("Master’s", "Master"), "phd": "PhD"}
    active = program or "mgph"
    tabs, panels = "", ""
    for code in ("mgph", "phd"):
        on = code == active
        tabs += (f'<button type="button" role="tab" id="tab-{code}" aria-controls="panel-{code}" aria-selected="{str(on).lower()}" '
                 f'tabindex="{0 if on else -1}">{names[code]}</button>')
        specific = "".join(f"<li><strong>{x}</strong></li>" for x in own[code])
        rest = "".join(f"<li>{x}</li>" for x in common)
        panels += (f'<div class="lp-panel" role="tabpanel" id="panel-{code}" aria-labelledby="tab-{code}" data-panel="{code}">'
                   f'<h3 class="lp-panel-title">{names[code]}</h3><ul class="marks">{specific}{rest}</ul></div>')
    return f'''<section class="lp-reqs" id="eligibility"><div class="wrap">
<div class="lp-reqs-grid">
<div class="reveal"><h2>{t("Can you apply? <em>Check first.</em>", "Pouvez-vous candidater ? <em>Vérifiez.</em>")}</h2>
<p class="lead">{either_mode(t("When applications open, you send your CV with your ID and your last diploma, in PDF. The other items are requested as your file is reviewed.", "À l’ouverture, vous envoyez votre CV avec votre pièce d’identité et votre dernier diplôme, en PDF. Les autres pièces sont demandées pendant l’examen du dossier."), t("Applying sends your CV with your ID and your last diploma, in PDF. The other items are requested as your file is reviewed.", "La candidature envoie votre CV avec votre pièce d’identité et votre dernier diplôme, en PDF. Les autres pièces sont demandées pendant l’examen du dossier."))}</p>
<div class="lp-tabs" role="tablist" aria-label="{t("Requirements by program", "Conditions par programme")}">{tabs}</div>
{panels}
<p><a class="more" href="{policy("admission-policy.html")}">{t("Full admission policy", "Politique d’admission complète")}<i></i></a></p></div>
{checker(program)}
</div></div></section>'''


def checker(program):
    """Quatre questions, une réponse indicative (lp.js) : ne collecte rien, ne décide de rien."""
    def choice(name, label, options, preset="", only=""):
        buttons = "".join(
            f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == preset else ""}><span>{text}</span></label>'
            for v, text in options)
        extra = f' data-only="{only}"' + ("" if program == only else " hidden") if only else ""
        return f'<fieldset{extra}><legend>{label}</legend><div class="lp-seg">{buttons}</div></fieldset>'
    return f'''<form class="lp-check reveal" data-check="{campaign.MODE}" novalidate aria-labelledby="check-title">
<h3 id="check-title">{t("A one-minute self-check", "Une vérification en une minute")}</h3>
{choice("c_program", t("Which program?", "Quel programme ?"), [("mgph", t("Master’s", "Master")), ("phd", "PhD")], program or "")}
{choice("c_degree", t("Your highest degree", "Votre diplôme le plus élevé"),
        [("bachelor", t("Bachelor’s", "Licence")), ("master-health", t("Master’s in health", "Master en santé")),
         ("master-other", t("Master’s, other field", "Autre master")), ("md", t("MD or PharmD", "MD ou PharmD")), ("other", t("Other", "Autre"))])}
{choice("c_docs", t("Do you have your transcripts?", "Avez-vous vos relevés de notes ?"), [("yes", t("Yes", "Oui")), ("soon", t("Soon", "Bientôt")), ("no", t("No", "Non"))])}
{choice("c_research", t("Do you have a research idea?", "Avez-vous une idée de recherche ?"), [("yes", t("Yes", "Oui")), ("no", t("Not yet", "Pas encore"))], only="phd")}
<div class="lp-result" role="status" aria-live="polite" data-result></div>
<p class="data">{t("Indicative only. Nothing is recorded, and only the Admissions Committee decides.", "À titre indicatif. Rien n’est enregistré, et seul le comité d’admission décide.")}</p>
</form>'''


# ------------------------------------------------------------------ 07 frais
def fees():
    per_credit = TUITION[0][1].replace("USD ", "")
    later = [
        (t("Tuition, Master’s and PhD", "Scolarité, Master et PhD"), t(f"USD {per_credit} per credit hour", f"{per_credit} $ US par crédit"),
         t("Charged before classes start. The Master’s is 36 credit hours.", "Facturée avant le début des cours. Le Master compte 36 crédits.")),
        (t("Technology fee", "Frais de technologie"), t("USD 150 per year", "150 $ US par an"), t("Learning platform and student services.", "Plateforme d’enseignement et services aux étudiants.")),
        (t("Library fee", "Frais de bibliothèque"), t("USD 50 per year", "50 $ US par an"), t("Including the electronic library. Non-refundable.", "Bibliothèque électronique comprise. Non remboursables.")),
        (t("Graduation fee", "Frais de diplôme"), t("USD 200 once", "200 $ US une fois"), t("Only when all graduation requirements are met.", "Seulement quand toutes les conditions de diplomation sont remplies.")),
        (t("English preparation", "Préparation en anglais"), t("Ask admissions", "À demander"), t("Not included in the figures above. Ask for current information before you enroll in it.", "Non comprise dans les montants ci-dessus. Demandez les informations à jour avant de vous y inscrire.")),
    ]
    if INTEREST:
        later.insert(0, (t("Application fee", "Frais de candidature"), t("USD 20 once", "20 $ US une fois"),
                         t("When applications open. Non-refundable. It does not guarantee admission.", "À l’ouverture des candidatures. Non remboursables. Ils ne garantissent pas l’admission.")))
    rows = "".join(f'<tr><th scope="row">{a}<span>{c}</span></th><td>{b}</td></tr>' for a, b, c in later)
    now = either_mode(f'''<p class="lp-now-label">{t("To pay today", "À payer aujourd’hui")}</p>
<p class="lp-now-sum">{t("Nothing", "Rien")}</p>
<p>{t("Being notified is free and without commitment. No card, no documents.", "Être informé est gratuit et sans engagement. Ni carte, ni documents.")}</p>''', f'''<p class="lp-now-label">{t("Required to apply", "Obligatoire pour candidater")}</p>
<p class="lp-now-sum">{t("USD 20", "20 $ US")}</p>
<p>{t("Application fee. Non-refundable. It pays for the review of your file: it is not an admission and not part of tuition.",
      "Frais de candidature. Non remboursables. Ils couvrent l’examen de votre dossier : ce n’est ni une admission ni une partie de la scolarité.")}</p>
<p class="data">{t("Card payment on Stripe’s secure page. No card? Write to us before you apply.", "Paiement par carte sur la page sécurisée de Stripe. Pas de carte ? Écrivez-nous avant de candidater.")}</p>''')
    return f'''<section class="lp-fees white" id="fees"><div class="wrap">
<div class="lp-head reveal"><h2>{t("Every fee, <em>before you start.</em>", "Tous les frais, <em>avant de commencer.</em>")}</h2>
<p class="lead">{either_mode(t("Nothing is paid today. Here is what comes later, so you know before you decide.", "Rien ne se paie aujourd’hui. Voici ce qui vient ensuite, pour le savoir avant de décider."), t("Only the application fee is paid today. Everything else comes later, and only if you are admitted and enroll.", "Seuls les frais de candidature se paient aujourd’hui. Le reste vient plus tard, et seulement si vous êtes admis et inscrit."))}</p></div>
<div class="lp-fees-grid">
<div class="lp-now reveal">{now}
<div class="actions">{goal("fees", cls="btn dark")}</div></div>
<div class="lp-later reveal"><h3>{either_mode(t("Later, if you apply and enroll", "Plus tard, si vous candidatez puis vous inscrivez"), t("Later, if you enroll", "Plus tard, si vous vous inscrivez"))}</h3>
<table><tbody>{rows}</tbody></table>
<details class="lp-more"><summary>{t("Refunds of tuition and fees", "Remboursement de la scolarité et des frais")}</summary>
<ul class="marks"><li>{t("Within 7 days of the course start date: full refund of tuition and related fees, excluding the non-refundable enrolment fee.", "Dans les 7 jours suivant le début du cours : remboursement intégral de la scolarité et des frais liés, hors frais d’inscription non remboursables.")}</li>
<li>{t("Days 8 to 14: refund less the enrolment fee and any library fees.", "Du 8e au 14e jour : remboursement diminué des frais d’inscription et de bibliothèque.")}</li>
<li>{t("After 14 days: no refund.", "Après 14 jours : aucun remboursement.")}</li></ul>
<p><a class="more" href="{policy("payment-refunds.html")}">{t("Payment and refund policy", "Politique de paiement et de remboursement")}<i></i></a></p></details>
</div></div></div></section>'''


# ------------------------------------------------------------------ 08 comment candidater
def how():
    steps = [(t("Program", "Programme"), t("English only, or English then a Master’s or a PhD.", "Anglais seul, ou anglais puis Master ou PhD.")),
             (t("About you", "Vous"), t("Name, e-mail, WhatsApp and country.", "Nom, e-mail, WhatsApp et pays.")),
             (t("Background", "Parcours"), t("Your degree, your work and why this program.", "Votre diplôme, votre métier et vos raisons.")),
             (t("Documents", "Pièces"), t("CV and ID, last diploma. PDF files.", "CV et pièce d’identité, dernier diplôme. En PDF.")),
             (t("Review", "Vérification"), t("Check your file and the fee before paying.", "Relisez votre dossier et les frais avant de payer.")),
             (t("Payment", "Paiement"), t("USD 20 on Stripe. Confirmation by e-mail with your reference.", "20 $ US sur Stripe. Confirmation par e-mail avec votre référence."))]
    items = "".join(f'<li class="reveal"><h3>{h}</h3><p>{p}</p></li>' for h, p in steps)
    return f'''<section class="lp-how mist" id="how"><div class="wrap">
<div class="lp-head reveal"><h2>{t("Apply from your phone <em>in six steps.</em>", "Candidatez depuis votre téléphone <em>en six étapes.</em>")}</h2>
<p class="lead">{t("Your answers are saved on your device as you go, so you can stop and come back.", "Vos réponses sont enregistrées sur votre appareil au fur et à mesure : vous pouvez vous arrêter et revenir.")}</p></div>
<ol class="lp-steps">{items}</ol>
<div class="actions reveal">{goal("how", cls="btn dark")}
<a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}{t("Ask a question first", "Poser une question avant")}</a></div>
</div></section>'''


# ------------------------------------------------------------------ 08 bis être informé (mode « interest »)
def notify_form(program):
    """Programme, nom, e-mail, pays. Le numéro WhatsApp est facultatif. Envoi : /api/lead ; Formspree si les e-mails ne sont pas réglés."""
    cards = "".join(
        f'<label class="choice"><input type="radio" name="program" value="{code}" required{" checked" if code == program else ""}>'
        f'<span class="choice-box"><strong>{name}</strong></span></label>'
        for code, name in (("mgph", "Master of Global Public Health"), ("phd", "PhD in Health Sciences")))
    agree = t("AmeriBridge University may write to me about the opening of applications and this program, by e-mail, and on WhatsApp if I give my number. I can stop at any time.",
              "AmeriBridge University peut m’écrire au sujet de l’ouverture des candidatures et de ce programme, par e-mail, et sur WhatsApp si je donne mon numéro. Je peux arrêter à tout moment.")
    ready = t("You can start preparing your CV, your ID and your last diploma, in PDF. Keep them with you for now.", "Vous pouvez déjà préparer votre CV, votre pièce d’identité et votre dernier diplôme, en PDF. Gardez-les chez vous pour l’instant.")
    look = t("If it does not arrive, look in your spam folder.", "S’il n’arrive pas, regardez dans les indésirables.")

    def result(name, title, text):
        return (f'<div class="done lp-noted" id="{name}" tabindex="-1" role="status"><h3>{title}</h3><p>{text}</p>'
                f'<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{t("Ask a question", "Poser une question")}</a></div></div>')
    noted = t("You’re on the list.", "C’est noté.")
    return f'''<form class="form lp-notify-form" action="/api/lead" method="POST" data-form="interest" data-done="notified" data-received="noted" data-fallback="{FORM_URL}">
{hidden([("interest", "on"), ("language", kit.LANG), ("source", "")])}
{HONEYPOT}
<fieldset class="field full choices" id="program-field"><legend>{t("Your program", "Votre programme")}</legend><div class="choice-row">{cards}</div></fieldset>
{field("full_name", t("First and last name", "Prénom et nom"), extra='autocomplete="name" maxlength="120"')}
{field("email", t("E-mail address", "Adresse e-mail"), "email", extra='autocomplete="email" inputmode="email" autocapitalize="off" maxlength="160"')}
{field("country", t("Country of residence", "Pays de résidence"), extra='autocomplete="country-name" maxlength="80"')}
{field("phone", t("WhatsApp number", "Numéro WhatsApp"), "tel", required=False, extra='autocomplete="tel" inputmode="tel" maxlength="30"', hint=t("With your country code: +221…", "Avec l’indicatif : +221…"))}
{kit.consent(agree + f' <a href="{policy("privacy-policy.html")}" target="_blank" rel="noopener">{t("Privacy policy", "Politique de confidentialité")}</a>')}
<div class="status" role="alert" aria-live="assertive"></div>
<div class="full lp-notify-send"><button class="btn" type="submit">{t("Get notified", "Être informé de l’ouverture")}</button>
<p>{goal_note()}</p></div>
</form>
{result("notified", noted, t("A confirmation e-mail is on its way.", "Un e-mail de confirmation vient de partir.") + f" {look} {ready}")}
{result("noted", noted, t("Our team has your details and will write to you when applications open.", "Notre équipe a vos coordonnées et vous écrira à l’ouverture des candidatures.") + f" {ready}")}
{result("notify-error", t("Your details were not sent.", "Vos coordonnées ne sont pas parties."), t("Check the form and try again, or write to us on WhatsApp.", "Vérifiez le formulaire et réessayez, ou écrivez-nous sur WhatsApp."))}'''


def notify(program):
    steps = [(t("Choose and leave your details", "Vous laissez vos coordonnées"), t("One minute, from your phone. It is free.", "Une minute, depuis votre téléphone. C’est gratuit.")),
             (t("Gather your documents", "Vous préparez vos documents"), t("CV with your ID, last diploma, in PDF. For the PhD, a summary of your research project.", "CV avec pièce d’identité, dernier diplôme, en PDF. Pour le PhD, un résumé de votre projet de recherche.")),
             (t("We write to you", "Nous vous écrivons"), t("By e-mail, when applications open.", "Par e-mail, à l’ouverture des candidatures.")),
             (t("You decide", "Vous décidez"), t("Applying stays your choice, with every fee known.", "Candidater reste votre choix, tous frais connus."))]
    items = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in steps)
    call = booking("notify", "more")
    talk = f'<p class="lp-notify-call">{t("Prefer to talk first?", "Vous préférez en parler d’abord ?")} {call}</p>' if call else ""
    return f'''<section class="lp-notify mist" id="notify"><div class="wrap lp-notify-grid">
<div class="lp-notify-head"><h2>{t("Know the day <em>applications open.</em>", "Soyez informé <em>de l’ouverture.</em>")}</h2>
<p class="lead">{t("Leave your details. We will write to you when applications open.", "Laissez vos coordonnées. Nous vous écrivons à l’ouverture des candidatures.")}</p></div>
<div class="formbox">{notify_form(program)}</div>
<div class="lp-notify-next"><ol class="lp-steps">{items}</ol>{talk}</div>
</div></section>'''


# ------------------------------------------------------------------ 09 confiance
def trust():
    docs = [(policy("admission-policy.html"), t("Admission policy", "Politique d’admission")),
            (policy("application-terms.html"), t("Application terms", "Conditions de candidature")),
            (policy("payment-refunds.html"), t("Payment and refunds", "Paiement et remboursements")),
            ("/admissions.html#calendar", t("Academic calendar", "Calendrier académique (en anglais)")),
            (policy("privacy-policy.html"), t("Privacy policy", "Politique de confidentialité"))]
    links = "".join(f'<li><a class="more" href="{h}">{label}<i></i></a></li>' for h, label in docs)
    safety = either_mode(f'''<h3>{t("Your details", "Vos coordonnées")}</h3>
<p>{t("They go to the admissions team, to tell you about the opening and this program. You can stop at any time.", "Elles vont à l’équipe des admissions, pour vous parler de l’ouverture et de ce programme. Vous pouvez arrêter à tout moment.")}</p>
<h3>{t("Your documents and your card", "Vos documents et votre carte")}</h3>
<p>{t("Keep them with you for now. When applications open, you will upload your documents on this website and pay on a page run by Stripe, never by message.", "Gardez-les pour l’instant. À l’ouverture, vous déposerez vos documents sur ce site et paierez sur une page gérée par Stripe, jamais par message.")}</p>''', f'''<h3>{t("Your payment", "Votre paiement")}</h3>
<p>{t("The fee is paid on a page run by Stripe. Your card number is typed there and never reaches AmeriBridge or this website.",
      "Les frais se paient sur une page gérée par Stripe. Votre numéro de carte y est saisi et ne parvient jamais à AmeriBridge ni à ce site.")}</p>
<h3>{t("Your documents", "Vos documents")}</h3>
<p>{t("They are sent to the admissions team to review your application, and for nothing else.", "Ils sont transmis à l’équipe des admissions pour examiner votre candidature, et rien d’autre.")}</p>''')
    return f'''<section class="lp-trust" id="trust"><div class="wrap">
<div class="lp-head reveal"><h2>{either_mode(t("Know who <em>is writing to you.</em>", "Sachez <em>qui vous écrit.</em>"), t("Know who <em>you are applying to.</em>", "Sachez <em>à qui vous candidatez.</em>"))}</h2></div>
<div class="lp-trust-grid">
<div class="reveal"><h3>{t("A real address and real contacts", "Une adresse et des contacts réels")}</h3>
<address>AmeriBridge University<br>{"<br>".join(ADDRESS)}</address>
<ul class="lp-contacts"><li><a href="{wa_url()}" rel="noopener">{wa_icon()}WhatsApp {PHONE}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{t("Monday to Friday. Reply within 24 to 48 hours.", "Du lundi au vendredi. Réponse sous 24 à 48 heures.")}</li></ul></div>
<div class="reveal">{safety}</div>
<div class="reveal"><h3>{t("Read before you apply", "À lire avant de candidater")}</h3><ul class="lp-docs">{links}</ul></div>
</div></div></section>'''


# ------------------------------------------------------------------ 10 questions
def questions(program):
    items = [
        (t("Is AmeriBridge a U.S. university?", "AmeriBridge est-elle une université américaine ?"),
         t("AmeriBridge University is an online university based in Wilmington, Delaware, in the United States. It is in its launch phase.",
           "AmeriBridge University est une université en ligne basée à Wilmington, dans le Delaware (États-Unis). Elle est en phase de lancement.")),
        (t("Will my degree be recognized in my country?", "Mon diplôme sera-t-il reconnu dans mon pays ?"),
         t("We do not promise accreditation, recognition or equivalence. If recognition matters for your job or your country, check with the competent authority and ask admissions for current institutional documents before applying.",
           "Nous ne promettons ni accréditation, ni reconnaissance, ni équivalence. Si la reconnaissance compte pour votre emploi ou votre pays, vérifiez auprès de l’autorité compétente et demandez aux admissions les documents institutionnels à jour avant de candidater.")),
        (t("Which programs can I apply to now?", "À quels programmes puis-je candidater ?"),
         t("The Master of Global Public Health and the PhD in Health Sciences.", "Le Master of Global Public Health et le PhD in Health Sciences.")),
        (t("Do I have to speak English already?", "Faut-il déjà parler anglais ?"),
         t("Your program is taught in English and admission asks for evidence of your level. Your path starts with academic and medical English from January 18, 2027. All levels can apply.",
           "Votre programme est enseigné en anglais et l’admission demande une preuve de niveau. Votre parcours commence par l’anglais académique et médical dès le 18 janvier 2027. Tous les niveaux peuvent candidater.")),
        (t("Can I take only the English preparation?", "Puis-je suivre seulement la préparation en anglais ?"),
         t("No. The preparation is the first step toward the Master’s or the PhD, not a separate course.", "Non. La préparation est la première étape vers le Master ou le PhD, pas une formation à part.")),
        (t("How long do the programs take?", "Combien de temps durent les programmes ?"),
         t("The PhD takes at least three years. The Master’s is 36 credit hours; a 3-credit course typically runs 8 to 10 weeks.",
           "Le PhD dure au moins trois ans. Le Master compte 36 crédits ; un cours de 3 crédits dure en général 8 à 10 semaines.")),
        (t("How do I pay, and can I get the fee back?", "Comment payer, et les frais sont-ils remboursables ?"),
         t("By card in US dollars on Stripe. The USD 20 application fee is not refundable. Tuition and fees follow the published refund schedule.",
           "Par carte, en dollars américains, sur Stripe. Les 20 $ US de frais de candidature ne sont pas remboursables. La scolarité suit le barème de remboursement publié.")),
        (t("I have no international card. What can I do?", "Je n’ai pas de carte internationale. Que faire ?"),
         t(f"Write to admissions before you apply, on WhatsApp or at {EMAIL}, to ask about another way to pay. We cannot confirm a method until they reply.",
           f"Écrivez aux admissions avant de candidater, sur WhatsApp ou à {EMAIL}, pour demander une autre façon de payer. Aucune méthode n’est confirmée avant leur réponse.")),
        (t("What happens after I pay?", "Que se passe-t-il après le paiement ?"),
         t("You receive an e-mail with your reference. Admissions writes to you within 5 business days to arrange an online interview; a decision can take up to 3 weeks after it.",
           "Vous recevez un e-mail avec votre référence. Les admissions vous écrivent sous 5 jours ouvrés pour fixer un entretien en ligne ; la décision peut prendre jusqu’à 3 semaines ensuite.")),
    ]
    if INTEREST:
        items[2] = (t("Can I apply now?", "Puis-je candidater maintenant ?"),
                    t("Not on this page yet. Leave your details: we will write to you when applications open for the Master of Global Public Health and the PhD in Health Sciences.",
                      "Pas encore sur cette page. Laissez vos coordonnées : nous vous écrivons à l’ouverture des candidatures au Master of Global Public Health et au PhD in Health Sciences."))
        items.insert(3, (t("Does leaving my details commit me to anything?", "Laisser mes coordonnées m’engage-t-il ?"),
                         t("No. It is free, no payment is requested, and it is neither an application nor an admission. You can ask us to stop writing at any time.",
                           "Non. C’est gratuit, aucun paiement ne vous est demandé, et ce n’est ni une candidature ni une admission. Vous pouvez nous demander d’arrêter à tout moment.")))
        items[-3] = (t("What will applying cost?", "Combien coûtera la candidature ?"),
                     t("USD 20, by card in US dollars on Stripe, when applications open. It is non-refundable and does not guarantee admission. Tuition and fees follow the published refund schedule.",
                       "20 $ US, par carte, en dollars américains, sur Stripe, à l’ouverture. Ils ne sont pas remboursables et ne garantissent pas l’admission. La scolarité suit le barème de remboursement publié."))
        items.pop()
    out = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f'''<section class="lp-faq" id="faq"><div class="wrap lp-faq-grid">
<div class="reveal"><h2>{t("Straight <em>answers.</em>", "Des réponses <em>nettes.</em>")}</h2>
<p>{t("Another question?", "Une autre question ?")}<br><a class="lp-faq-wa" href="{wa_url()}" rel="noopener">{wa_icon()}{PHONE}</a></p></div>
<div class="faq reveal">{out}</div></div></section>''', items


# ------------------------------------------------------------------ 11 appel final
def final(program):
    route = ((-60, 1010), 0, [("L", 820), ("A", -90), ("L", 1200)])
    picture = (f'<div class="layered">{img("closing", (640, 1080), "(max-width: 900px) 90vw, 40vw", t("A smiling young woman looking over her shoulder", "Une jeune femme souriante qui regarde par-dessus son épaule"))}'
               f'{lanes((1080, 1350), route, 12)}{img("closing-cut", (640, 1080), "(max-width: 900px) 90vw, 40vw", "", cls="cut")}</div>')
    return f'''<section class="lp-final"><div class="wrap lp-final-grid">
<div class="lp-final-text reveal"><h2>{t("January starts <em>your path.</em>", "Janvier ouvre <em>votre parcours.</em>")}</h2>
<p class="lead">{either_mode(t("English preparation begins January 18, 2027. Leave your details: we will write to you when applications open.", "La préparation en anglais commence le 18 janvier 2027. Laissez vos coordonnées : nous vous écrivons à l’ouverture des candidatures."), t("English preparation begins January 18, 2027. Send your application now so your file can be reviewed.", "La préparation en anglais commence le 18 janvier 2027. Envoyez votre candidature pour que votre dossier soit examiné."))}</p>
<div class="actions">{goal("final", program or "")}
<a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}WhatsApp</a></div></div>
{picture}</div></section>'''


def structured(program, faq_items):
    graph = [{"@type": "CollegeOrUniversity", "@id": f"{SITE_URL}/#university", "name": "AmeriBridge University", "url": f"{SITE_URL}/",
              "address": {"@type": "PostalAddress", "streetAddress": f"{ADDRESS[0]}, {ADDRESS[1]}", "addressLocality": "Wilmington",
                          "addressRegion": "DE", "postalCode": "19801", "addressCountry": "US"},
              "email": EMAIL, "telephone": TEL}]
    for slug in ("master-global-public-health", "phd-health-sciences"):
        p = catalog.BY_SLUG[slug]
        if program and p["code"] != program:
            continue
        graph.append({"@type": "EducationalOccupationalProgram", "name": p["name"], "url": f"{SITE_URL}/{slug}.html",
                      "provider": {"@id": f"{SITE_URL}/#university"}, "educationalProgramMode": "online",
                      "startDate": "2027-06-18"})
    graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]})
    return ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
            .replace("<", "\\u003c") + "</script>")


def landing(program=None):
    faq_html, faq_items = questions(program)
    body = f'''{top(VARIANTS[program], program)}
<main id="main" data-landing="{program or "all"}">
{hero(program)}
{film(program)}{discover()}
{program_cards(program)}
{why()}
{journey(program)}
{requirements(program)}
{fees()}
{notify(program) if INTEREST else how()}
{trust()}
{faq_html}
{final(program)}
</main>
{foot()}
{dock(program)}'''
    titles = {
        None: t("Admissions 2027: Master’s in Global Public Health and PhD in Health Sciences online | AmeriBridge",
                "Admissions 2027 : Master en santé publique mondiale et PhD en sciences de la santé en ligne | AmeriBridge"),
        "mgph": t("Online Master of Global Public Health, apply for 2027 | AmeriBridge University",
                  "Master of Global Public Health en ligne : candidatez pour 2027 | AmeriBridge University"),
        "phd": t("Online PhD in Health Sciences, apply for 2027 | AmeriBridge University",
                 "PhD in Health Sciences en ligne : candidatez pour 2027 | AmeriBridge University"),
    }
    descriptions = {
        None: t("Apply online to a U.S. university from your country. English preparation from January 18, 2027; programs begin June 18. Application fee USD 20.",
                "Candidatez en ligne à une université américaine depuis votre pays. Préparation en anglais dès le 18 janvier 2027 ; programmes le 18 juin. Frais : 20 $ US."),
        "mgph": t("36 credit hours online, from your own country. English preparation from January 18, 2027. Apply now: USD 20 application fee.",
                  "36 crédits en ligne, depuis votre pays. Préparation en anglais dès le 18 janvier 2027. Candidatez : 20 $ US de frais."),
        "phd": t("A research doctorate in health sciences from a U.S. online university. Master’s, MD or PharmD required. Apply now.",
                 "Un doctorat de recherche en sciences de la santé, université américaine en ligne. Master, MD ou PharmD requis."),
    }
    if INTEREST:
        titles |= {
            "mgph": t("Online Master of Global Public Health, 2027 | AmeriBridge University", "Master of Global Public Health en ligne, 2027 | AmeriBridge University"),
            "phd": t("Online PhD in Health Sciences, 2027 | AmeriBridge University", "PhD in Health Sciences en ligne, 2027 | AmeriBridge University"),
        }
        descriptions = {
            None: t("Study at a U.S. university from your country. English preparation from January 18, 2027; programs begin June 18. Get notified when applications open: it is free.",
                    "Étudiez dans une université américaine depuis votre pays. Préparation en anglais dès le 18 janvier 2027 ; programmes le 18 juin. Soyez informé de l’ouverture : c’est gratuit."),
            "mgph": t("36 credit hours online, from your own country. English preparation from January 18, 2027. Get notified when applications open: it is free.",
                      "36 crédits en ligne, depuis votre pays. Préparation en anglais dès le 18 janvier 2027. Soyez informé de l’ouverture : c’est gratuit."),
            "phd": t("A research doctorate in health sciences from a U.S. online university. Master’s, MD or PharmD required. Get notified when applications open.",
                     "Un doctorat de recherche en sciences de la santé, université américaine en ligne. Master, MD ou PharmD requis. Soyez informé de l’ouverture."),
        }
    share = "lp-share-phd.jpg" if program == "phd" else "lp-share.jpg"
    first = "lp-chercheur" if program == "phd" else "lp-duo"
    tall = "lp-chercheur-m" if program == "phd" else "lp-femme"
    preload = (f'<link rel="preload" as="image" imagesrcset="/assets/img/{tall}-640.webp 640w, /assets/img/{tall}-1080.webp 1080w" imagesizes="100vw" media="(max-width: 899px)" fetchpriority="high">'
               f'<link rel="preload" as="image" imagesrcset="/assets/img/{first}-1280.webp 1280w, /assets/img/{first}-2200.webp 2200w" imagesizes="100vw" media="(min-width: 900px)" fetchpriority="high">')
    return shell(VARIANTS[program], titles[program], descriptions[program], body, key=f"lp-{program or 'all'}",
                 robots="noindex, follow", share=share, preload=preload,
                 extra_head=structured(program, faq_items))


# ------------------------------------------------------------------ candidature par étapes
def funnel_foot():
    links = [(policy("application-terms.html"), t("Application terms", "Conditions de candidature")),
             (policy("payment-refunds.html"), t("Payment and refunds", "Paiement et remboursements")),
             (policy("privacy-policy.html"), t("Privacy", "Confidentialité")),
             (policy("cookie-policy.html"), t("Cookies", "Cookies"))]
    items = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in links)
    return f'''<footer class="lp-minifoot"><div class="wrap"><ul>{items}
<li data-measure hidden><button type="button" class="linkish" data-consent-open>{t("Measurement choices", "Choix de mesure")}</button></li></ul>
<p>AmeriBridge University · {", ".join(ADDRESS)} · <a href="mailto:{EMAIL}">{EMAIL}</a></p></div></footer>'''


def funnel_top(sub):
    help_text = t("Hello, I have a question about my AmeriBridge application.", "Bonjour, j’ai une question sur ma candidature AmeriBridge.")
    return f'''<header class="lp-top solid"><div class="lp-top-in">
{logo(132)}
<div class="lp-top-side">{lang_switch(sub)}<a class="lp-help" href="{wa_url(help_text)}" target="_blank" rel="noopener">{wa_icon()}<span>{t("Help", "Aide")}</span></a></div>
</div></header>'''


def notify_page():
    """/apply en mode « interest » : les liens déjà partagés mènent au même formulaire, sans candidature ni paiement."""
    call = booking("apply", "more")
    body = f'''{funnel_top("apply")}
<main id="main" data-notify>
<div class="wrap lp-funnel-grid">
<div class="lp-funnel-main"><h1>{t("Know the day applications open", "Soyez informé de l’ouverture des candidatures")}</h1>
<p class="lp-notify-lead">{t("Leave your details and we will write to you when applications open. Nothing to pay or upload today.", "Laissez vos coordonnées : nous vous écrivons à l’ouverture. Rien à payer ni à joindre aujourd’hui.")}</p>
<div class="formbox" id="notify">{notify_form(None)}</div></div>
<aside class="lp-aside" aria-label="{t("Summary", "Récapitulatif")}">
<h2>{t("Your path", "Votre parcours")}</h2>
<ol>
<li><span>{t("January 18, 2027", "18 janvier 2027")}</span>{t("English preparation starts", "Début de la préparation en anglais")}</li>
<li><span>{t("June 18, 2027", "18 juin 2027")}</span>{t("Your program starts, once admitted", "Début du programme, après admission")}</li>
</ol>
<p><a href="{path()}">{t("Programs, requirements and fees", "Programmes, conditions et frais")}</a></p>
<p><a href="{wa_url()}" target="_blank" rel="noopener">WhatsApp {PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>{f"<p>{call}</p>" if call else ""}
</aside>
</div>
</main>
{funnel_foot()}'''
    return shell("apply", t("Get notified for 2027 | AmeriBridge University", "Être informé pour 2027 | AmeriBridge University"),
                 t("Get notified when applications open for the Master of Global Public Health and the PhD in Health Sciences.", "Soyez informé de l’ouverture des candidatures au Master of Global Public Health et au PhD in Health Sciences."),
                 body, key="lp-notify", robots="noindex, follow", chrome="funnel")


def funnel():
    if INTEREST:
        return notify_page()
    from pages_main import program_choice, committee_note
    levels = [("Beginner", t("Beginner", "Débutant")), ("Elementary", t("Elementary", "Élémentaire")),
              ("Intermediate", t("Intermediate", "Intermédiaire")), ("Upper Intermediate", t("Upper intermediate", "Intermédiaire avancé")),
              ("Advanced", t("Advanced", "Avancé")), ("Not sure", t("I am not sure", "Je ne sais pas"))]
    degrees = [("Bachelor's degree", t("Bachelor’s degree", "Licence (bachelor)")), ("Master's degree", t("Master’s degree", "Master")),
               ("Doctor of Medicine (MD)", t("Doctor of Medicine (MD)", "Doctorat en médecine (MD)")),
               ("Doctor of Pharmacy (PharmD)", t("Doctor of Pharmacy (PharmD)", "Doctorat en pharmacie (PharmD)")),
               ("Other doctorate", t("Other doctorate", "Autre doctorat")), ("Other", t("Other", "Autre"))]
    docs_hint = t("Photo or scan. JPG, PNG or PDF, 3 MB at most.", "Photo ou scan. JPG, PNG ou PDF, 3 Mo maximum.")
    multi_hint = t("Several pages? One PDF. JPG, PNG or PDF, 3 MB at most.", "Plusieurs pages ? Un seul PDF. JPG, PNG ou PDF, 3 Mo maximum.")
    names = [t("Program", "Programme"), t("You", "Vous"), t("Background", "Parcours"), t("Documents", "Pièces"), t("Review", "Vérification"), t("Payment", "Paiement")]
    progress = "".join(f"<li><span>{n}</span></li>" for n in names)

    # Tant que le paiement en ligne n'est pas réglé (/api/apply répond 503), lp.js montre
    # les variantes « closed » : informations seulement, sans pièces ni paiement.
    def either(open_text, closed_text):
        return f'<span data-when="open">{open_text}</span><span data-when="closed">{closed_text}</span>'

    def step(n, title, inner, note=""):
        lead = f'<p class="full lp-step-lead">{note}</p>' if note else ""
        return (f'<section class="part full lp-step" data-step="{n}" aria-labelledby="step-{n}">'
                f'<h2 class="part-title" id="step-{n}" tabindex="-1">{title}</h2>{lead}{inner}</section>')

    one = step(1, t("Choose your program", "Choisissez votre programme"),
               program_choice() + f'<p class="full data">{either(t("The USD 20 application fee is paid at the end and is non-refundable.", "Les 20 $ US de frais de candidature se paient à la fin et ne sont pas remboursables."), t("No payment today. The USD 20 application fee is non-refundable.", "Aucun paiement aujourd’hui. Les 20 $ US de frais de candidature ne sont pas remboursables."))} '
               f'<a href="{policy("application-terms.html")}" target="_blank" rel="noopener">{t("Application terms", "Conditions de candidature")}</a></p>')
    two = step(2, t("About you", "Vous"), "".join([
        field("full_name", t("Full name, as on your diplomas", "Nom complet, comme sur vos diplômes"), extra='autocomplete="name"', full=True),
        field("email", t("E-mail address", "Adresse e-mail"), "email", extra='autocomplete="email" inputmode="email" autocapitalize="off"', hint=either(t("Your confirmation is sent here.", "Votre confirmation arrive ici."), t("Our team uses it to contact you.", "Notre équipe s’en sert pour vous contacter."))),
        field("phone", t("WhatsApp number", "Numéro WhatsApp"), "tel", extra='autocomplete="tel" inputmode="tel"', hint=t("Start with your country code: +221…", "Commencez par l’indicatif : +221…")),
        field("country", t("Country of residence", "Pays de résidence"), extra='autocomplete="country-name"', full=True),
        f'<div class="consent-wrap full lp-follow" data-when="open"><label class="consent"><input type="checkbox" id="follow_up" name="follow_up">'
        f'<span>{t("Optional: if I do not finish, AmeriBridge may contact me by e-mail or WhatsApp to help me complete my application.", "Facultatif : si je ne termine pas, AmeriBridge peut me contacter par e-mail ou WhatsApp pour m’aider à finir ma candidature.")}</span></label></div>',
    ]))
    three = step(3, t("Your background", "Votre parcours"), "".join([
        field("highest_degree", t("Your highest degree", "Votre diplôme le plus élevé"), "select", options=degrees, full=True),
        f'<p class="full lp-hint" data-phd-hint hidden role="status">{t("The PhD normally requires a master’s in a health field, an MD or a PharmD. Exceptional applicants may be accepted provisionally. You can ask admissions before paying.", "Le PhD demande en principe un master en santé, un MD ou un PharmD. Des profils exceptionnels peuvent être admis à titre provisoire. Vous pouvez interroger les admissions avant de payer.")}</p>',
        field("profession", t("Your profession", "Votre profession"), extra='autocomplete="organization-title"', hint=t("Nurse, pharmacist, physician, researcher…", "Infirmier, pharmacien, médecin, chercheur…")),
        field("english_level", t("Your English today", "Votre anglais aujourd’hui"), "select", options=levels, hint=t("All levels can apply.", "Tous les niveaux peuvent candidater.")),
        field("motivation", t("Why this program?", "Pourquoi ce programme ?"), "textarea", full=True, maxlength=3000,
              hint=t("Your motivation letter: a few sentences, 50 characters at least.", "Votre lettre de motivation : quelques phrases, 50 caractères au moins.")),
        f'<div class="field full" data-for="phd"><label for="research_summary">{t("Your research project, in brief", "Votre projet de recherche, en bref")}</label>'
        f'<textarea id="research_summary" name="research_summary" maxlength="3000"></textarea>'
        f'<small>{t("The question you want to study and why it matters, 50 characters at least.", "La question que vous voulez étudier et son intérêt, 50 caractères au moins.")}</small></div>',
    ]))
    four = step(4, t("Your documents", "Vos pièces"), "".join([
        field("cv", t("Your CV and your ID", "Votre CV et votre pièce d’identité"), "file", full=True, hint=t("Your up-to-date CV and your passport or national ID card, together in one PDF. Up to 3 MB.", "Votre CV à jour et votre passeport ou carte d’identité, réunis dans un seul PDF. 3 Mo maximum.")),
        field("diplomas", t("Your last diploma", "Votre dernier diplôme"), "file", full=True, hint=t("Your most recent diploma, in one PDF. Up to 3 MB.", "Votre diplôme le plus récent, en un seul PDF. 3 Mo maximum.")),
        field("other_documents", t("Documents related to your program", "Documents liés à la formation"), "file", full=True, required=False, hint=t("Any document related to the program you apply to (certificates, attestations…), together in one PDF. Up to 3 MB.", "Tout document en rapport avec la formation demandée (certificats, attestations…), réunis dans un seul PDF. 3 Mo maximum.")),
        f'<div class="full lp-meter" data-meter><div><i></i></div><p class="data" aria-live="polite">{t("All files together: 4 MB at most.", "Tous les fichiers ensemble : 4 Mo au maximum.")}</p></div>',
    ]), t("PDF files only. Your files go to the admissions team only.",
          "Fichiers PDF uniquement. Vos fichiers vont à l’équipe des admissions uniquement."))
    five = step(5, either(t("Check, then pay", "Vérifiez, puis payez"), t("Check, then send", "Vérifiez, puis envoyez")), f'''<dl class="facts full lp-review" data-review></dl>
<p class="full prep-note" data-when="closed">{t("Nothing is charged today. Your application is complete once your documents and the non-refundable USD 20 fee are received. Our team will contact you.", "Rien n’est débité aujourd’hui. Votre candidature est complète une fois vos pièces et les 20 $ US de frais, non remboursables, reçus. Notre équipe vous contactera.")}</p>
<div class="full lp-bill" data-when="open">
<div><span>{t("Application fee", "Frais de candidature")}</span><strong>{t("USD 20.00", "20,00 $ US")}</strong></div>
<ul class="marks">
<li>{t("Paid once, in US dollars, by card on Stripe’s secure page.", "Payés une fois, en dollars américains, par carte sur la page sécurisée Stripe.")}</li>
<li>{t("Non-refundable. It is not an admission and not part of tuition.", "Non remboursables. Ce n’est ni une admission ni une partie de la scolarité.")}</li>
<li>{t("Tuition and other fees come later, only if you are admitted and enroll.", "La scolarité et les autres frais viennent plus tard, seulement si vous êtes admis et inscrit.")}</li>
</ul></div>
<p class="full prep-note">{committee_note()}</p>
<div class="consent-wrap full"><label class="consent"><input type="checkbox" id="application_consent" name="application_consent" required>
<span>{either(t("The information and documents are mine.", "Les informations et documents sont les miens."), t("The information is mine.", "Les informations sont les miennes."))} {t("AmeriBridge University may use them to review my application. I accept the", "AmeriBridge University peut les utiliser pour examiner ma candidature. J’accepte les")} <a href="{policy("application-terms.html")}" target="_blank" rel="noopener">{t("application terms", "conditions de candidature")}</a> {t("and the", "et la")} <a href="{policy("payment-refunds.html")}" target="_blank" rel="noopener">{t("payment and refund policy", "politique de paiement et de remboursement")}</a>.</span></label></div>
<div class="consent-wrap full"><label class="consent"><input type="checkbox" id="marketing_consent" name="marketing_consent">
<span>{t("Optional: send me news about AmeriBridge programs. I can stop at any time.", "Facultatif : envoyez-moi des nouvelles des programmes AmeriBridge. Je peux arrêter à tout moment.")}</span></label></div>''')

    send = t("<span>Send and pay <span class='nowrap'>USD 20</span></span>", "<span>Envoyer et payer <span class='nowrap'>20 $ US</span></span>")
    form = f'''<form class="form apply lp-form" action="/api/apply" method="POST" enctype="multipart/form-data" data-form="apply" data-fallback="{FORM_URL}">
{hidden([("language", kit.LANG), ("source", ""), ("flow", "2027"), ("submission_id", ""), ("consent_ads", ""), ("fbp", ""), ("fbc", "")])}
{HONEYPOT}
<div class="status top" role="alert" aria-live="assertive"></div>
{one}{two}{three}{four}{five}
<div class="status" role="alert" aria-live="assertive"></div>
<div class="full lp-nav">
<button class="btn ghost" type="button" data-back>{t("Back", "Retour")}</button>
<button class="btn" type="button" data-next>{t("Continue", "Continuer")}</button>
<button class="btn" type="submit">{either(send, t("Send my details", "Envoyer mes informations"))}</button>
</div>
<p class="full lp-saved data"><span data-saved></span> <button type="button" class="linkish" data-erase hidden>{t("Erase my saved answers", "Effacer mes réponses enregistrées")}</button></p>
</form>'''
    fallback = f'''<div class="done" id="apply-fallback" tabindex="-1" hidden role="status">
<h2>{t("We have your details.", "Nous avons bien reçu vos informations.")}</h2>
<p>{t("Sending documents and paying online is not available right now. Our team will contact you to complete your application. No payment has been taken.", "L’envoi des pièces et le paiement en ligne sont indisponibles pour le moment. Notre équipe vous contactera pour compléter votre candidature. Aucun paiement n’a été effectué.")}</p>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{t("Write to us now", "Nous écrire maintenant")}</a></div></div>'''
    pending = f'''<div class="lp-pending" data-pending hidden tabindex="-1">
<h2>{t("Your payment is waiting.", "Votre paiement vous attend.")}</h2>
<p>{t("Your documents were received. Reference", "Vos pièces ont été reçues. Référence")} <strong data-pending-ref></strong>. {t("The application is complete once the USD 20 fee is paid.", "La candidature est complète une fois les 20 $ US payés.")}</p>
<div class="actions"><a class="btn" data-pending-pay href="#">{t("Return to the payment page", "Revenir à la page de paiement")}</a>
<button type="button" class="btn ghost" data-pending-restart>{t("Start again", "Recommencer")}</button></div>
<p class="data" data-pending-gone hidden>{t("This payment page has expired. Write to us on WhatsApp and we will send you a new link, or start again.", "Cette page de paiement a expiré. Écrivez-nous sur WhatsApp pour recevoir un nouveau lien, ou recommencez.")}</p></div>'''
    body = f'''{funnel_top("apply")}
<main id="main" data-funnel>
<div class="lp-progress" data-progress><div class="wrap"><ol aria-hidden="true">{progress}</ol>
<p class="data" data-step-count aria-live="polite"></p></div></div>
<div class="wrap lp-funnel-grid">
<div class="lp-funnel-main"><h1>{t("Your application", "Votre candidature")}</h1>
<p class="lp-closed" data-when="closed" role="status"><strong>{t("Online payment is not open yet.", "Le paiement en ligne n’est pas encore ouvert.")}</strong> {t("Send your details: our team will contact you to complete your application. Nothing to pay or upload today.", "Envoyez vos informations : notre équipe vous contactera pour compléter votre candidature. Rien à payer ni à joindre aujourd’hui.")}</p>
{pending}
<div class="formbox" data-formbox>{form}{fallback}</div></div>
<aside class="lp-aside" aria-label="{t("Summary", "Récapitulatif")}">
<h2>{t("Your path", "Votre parcours")}</h2>
<p class="lp-aside-program" data-aside-program>{t("Choose a program", "Choisissez un programme")}</p>
<ol>
<li><span>{t("January 18, 2027", "18 janvier 2027")}</span>{t("English preparation starts", "Début de la préparation en anglais")}</li>
<li><span>{t("June 18, 2027", "18 juin 2027")}</span>{t("Your program starts, once admitted", "Début du programme, après admission")}</li>
</ol>
<p>{either(t("Today: USD 20, non-refundable.", "Aujourd’hui : 20 $ US, non remboursables."), t("Today: nothing to pay.", "Aujourd’hui : rien à payer."))}</p>
<p><a href="{wa_url()}" target="_blank" rel="noopener">WhatsApp {PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</aside>
</div>
<noscript><p class="wrap">{t("The form below works without JavaScript: fill in every part, then send.", "Le formulaire fonctionne sans JavaScript : remplissez toutes les parties, puis envoyez.")}</p></noscript>
</main>
{funnel_foot()}'''
    return shell("apply", t("Apply for 2027 | AmeriBridge University", "Candidater pour 2027 | AmeriBridge University"),
                 t("Apply online to the Master of Global Public Health or the PhD in Health Sciences.", "Candidatez en ligne au Master of Global Public Health ou au PhD in Health Sciences."),
                 body, key="lp-apply", robots="noindex, follow", chrome="funnel")


# ------------------------------------------------------------------ confirmation
def confirmation():
    next_steps = "".join(f"<li>{x}</li>" for x in [
        t("Check your inbox for the confirmation e-mail. Look in spam too.", "Vérifiez votre boîte pour l’e-mail de confirmation, y compris les indésirables."),
        t("Admissions writes within 5 business days to arrange your online interview.", "Les admissions vous écrivent sous 5 jours ouvrés pour fixer votre entretien en ligne."),
        t("Prepare two recommendation letters, your ID and your proof of English.", "Préparez deux lettres de recommandation, votre pièce d’identité et votre preuve d’anglais."),
        t("Your path begins with English preparation on January 18, 2027, subject to enrollment.", "Votre parcours commence par la préparation en anglais le 18 janvier 2027, sous réserve d’inscription."),
    ])
    body = f'''{funnel_top("confirmation")}
<main id="main" data-confirmation data-state="checking">
<div class="wrap lp-confirm">
<div data-when="checking" role="status"><h1>{t("Checking your <em>payment…</em>", "Vérification du <em>paiement…</em>")}</h1>
<p>{t("A few seconds. Do not pay again.", "Quelques secondes. Ne payez pas une seconde fois.")}</p></div>
<div data-when="paid" hidden><h1>{t("Application received. <em>Fee paid.</em>", "Candidature reçue. <em>Frais payés.</em>")}</h1>
<dl class="facts"><div><dt>{t("Reference", "Référence")}</dt><dd data-ref></dd></div>
<div><dt>{t("Program", "Programme")}</dt><dd data-program></dd></div>
<div><dt>{t("Amount", "Montant")}</dt><dd data-amount></dd></div></dl>
<h2>{t("What happens next", "La suite")}</h2><ul class="marks">{next_steps}</ul>
<p>{t("Paying the fee is not an admission: the committee decides after reviewing your file.", "Le paiement des frais ne vaut pas admission : le comité décide après examen du dossier.")}</p></div>
<div data-when="open" hidden><h1>{t("The payment is <em>not completed.</em>", "Le paiement <em>n’est pas terminé.</em>")}</h1>
<p>{t("Nothing has been confirmed. If you were charged, do not pay again: write to us with your reference.", "Rien n’est confirmé. Si vous avez été débité, ne payez pas à nouveau : écrivez-nous avec votre référence.")} <strong data-ref></strong></p>
<div class="actions"><a class="btn" href="{path("apply")}">{t("Back to my application", "Revenir à ma candidature")}</a></div></div>
<div data-when="unknown" hidden><h1>{t("We could not check <em>your payment.</em>", "Impossible de vérifier <em>le paiement.</em>")}</h1>
<p>{t("This does not mean it failed. Do not pay again. If you paid, a confirmation e-mail follows; otherwise write to us.", "Cela ne signifie pas qu’il a échoué. Ne payez pas à nouveau. Si vous avez payé, un e-mail de confirmation suit ; sinon écrivez-nous.")}</p>
<div class="actions"><button type="button" class="btn" data-retry>{t("Check again", "Vérifier à nouveau")}</button></div></div>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{PHONE}</a><a class="btn ghost" href="{url("index.html")}">{t("University website", "Site de l’université")}</a></div>
<noscript><p>{t("Your payment is confirmed by e-mail. Do not pay again.", "Votre paiement est confirmé par e-mail. Ne payez pas à nouveau.")}</p></noscript>
</div></main>
{funnel_foot()}'''
    return shell("confirmation", t("Your application | AmeriBridge University", "Votre candidature | AmeriBridge University"),
                 t("Confirmation of your application to AmeriBridge University.", "Confirmation de votre candidature à AmeriBridge University."),
                 body, key="lp-confirmation", robots="noindex, nofollow", chrome="funnel")
