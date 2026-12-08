"""Accueil et programme d'anglais (anglais et français)."""
from kit import *  # noqa: F401,F403
import kit
from about_home import about_section

# Voies de chaque diapositive, dans le repère de l'image (jamais sur un visage ni sous un texte).
HERO_ROUTES = [
    # ordinateur (2400 × 1350), mobile (1080 × 1350)
    (((-60, 1180), 0, [("L", 2180), ("A", -90), ("L", 1180)]), ((-600, 950), 0, [("L", 1462), ("A", -90), ("L", 960)])),
    (((-60, 1190), 0, [("L", 2070), ("A", -90), ("L", 70), ("A", 90), ("L", 300)]), ((-600, 965), 0, [("L", 1390), ("A", -90), ("L", 20), ("A", 90), ("L", 180)])),
    (((-60, 1170), 0, [("L", 1960), ("A", -90), ("L", 230), ("A", 90), ("L", 360)]), ((-600, 950), 0, [("L", 1270), ("A", -90), ("L", 100), ("A", 90), ("L", 280)])),
    (((-60, 1190), 0, [("L", 2220), ("A", -90), ("L", 1220)]), ((-600, 965), 0, [("L", 1492), ("A", -90), ("L", 980)])),
]


def slide_data():
    return [
        dict(title=t("Your public health Master’s <em>starts with English.</em>", "Votre Master en santé publique <em>commence par l’anglais.</em>"),
             text=t("Master of Global Public Health, online. English preparation from January 18, 2027, then the Master from June 18, 2027.",
                    "Master of Global Public Health, en ligne. Préparation en anglais dès le 18 janvier 2027, puis le Master dès le 18 juin 2027."),
             data=t("Applications open", "Candidatures ouvertes"),
             a=(register_url("mgph"), t("Apply", "Candidater")),
             b=(url("master-global-public-health.html"), t("Discover the Master’s", "Découvrir le Master"))),
        dict(title=t("A doctorate in <em>health sciences.</em>", "Un doctorat en <em>sciences de la santé.</em>"),
             text=t("PhD in Health Sciences, for holders of a health science master’s, doctors (MD) and pharmacists (PharmD). Starts June 18, 2027.",
                    "PhD in Health Sciences, pour les titulaires d’un master en santé, les médecins (MD) et les pharmaciens (PharmD). Début le 18 juin 2027."),
             data=t("Applications open", "Candidatures ouvertes"),
             a=(register_url("phd"), t("Apply", "Candidater")),
             b=(url("phd-health-sciences.html"), t("Discover the PhD", "Découvrir le PhD"))),
        dict(title=t("January: English. <em>June: your program.</em>", "Janvier : l’anglais. <em>Juin : votre programme.</em>"),
             text=t("From January to June 2027, you prepare the academic and medical English your program is taught in.",
                    "De janvier à juin 2027, vous préparez l’anglais académique et médical dans lequel votre programme est enseigné."),
             data=t("January 18 → June 18, 2027", "18 janvier → 18 juin 2027"),
             a=(register_url(), t("Apply", "Candidater")),
             b=(url("index.html", "path"), t("See your path", "Voir le parcours"))),
        dict(title=t("An American <em>online</em> university.", "Une université américaine <em>en ligne.</em>"),
             text=t("Health sciences, public health and research, studied from where you are.",
                    "Sciences de la santé, santé publique et recherche, étudiées d’où vous êtes."),
             data="Wilmington, Delaware",
             a=(url("about.html"), t("Discover AmeriBridge", "Découvrir AmeriBridge")),
             b=(url("programs.html"), t("All programs", "Toutes les formations"))),
    ]


def hero():
    blank = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
    media = "(max-width: 899px), (max-aspect-ratio: 1/1)"
    out, dots = [], []
    for k, (s, (desk, mob)) in enumerate(zip(slide_data(), HERO_ROUTES), 1):
        def layer(cut, alt):
            suffix = "-cut" if cut else ""
            m = f"/assets/img/hero-{k}-m{suffix}"
            d = f"/assets/img/hero-{k}-d{suffix}"
            lazy = k > 1
            attr = "data-srcset" if lazy else "srcset"
            src = f'src="{blank}" data-src="{d}-1600.webp"' if lazy else f'src="{d}-1600.webp"'
            priority = ' fetchpriority="high"' if k == 1 else ""
            return (f'<picture><source media="{media}" {attr}="{m}-720.webp 720w, {m}-1080.webp 1080w" sizes="100vw">'
                    f'<img {src} {attr}="{d}-1600.webp 1600w, {d}-2400.webp 2400w" sizes="100vw" alt="{alt}"{priority}></picture>')
        art = (f'<div class="art">{layer(False, "")}'
               f'{lanes((2400, 1350), desk, 8, 120, "desk", "xMaxYMax slice")}'
               f'{lanes((1080, 1350), mob, 9, 110, "mob", "xMidYMax slice")}'
               f'{layer(True, "")}</div>')
        tag = "h1" if k == 1 else "h2"
        (ha, la), (hb, lb) = s["a"], s["b"]
        out.append(
            f'<div class="slide{" on" if k == 1 else ""}" role="group" aria-roledescription="slide" aria-label="{k} / 4">{art}'
            f'<div class="copy"><{tag}>{s["title"]}</{tag}><p class="lead">{s["text"]}</p><p class="data">{s["data"]}</p>'
            f'<div class="actions"><a class="btn" href="{ha}">{la}</a><a class="btn ghost" href="{hb}">{lb}</a></div></div></div>')
        dots.append(f'<button type="button" aria-current="{"true" if k == 1 else "false"}" '
                    f'aria-label="{t("Show slide", "Afficher la diapositive")} {k}"><span></span></button>')
    chevron = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="{}"/></svg>'
    controls = (
        f'<div class="controls">'
        f'<button type="button" class="prev" aria-label="{t("Previous slide", "Diapositive précédente")}">{chevron.format("M10.5 1.5 4 8l6.500 6.5 1.5-1.5L7 8l5-5z")}</button>'
        f'<div class="dots">{"".join(dots)}</div>'
        f'<button type="button" class="next" aria-label="{t("Next slide", "Diapositive suivante")}">{chevron.format("M5.500 1.500 12 8l-6.500 6.500L4 13l5-5-5-5z")}</button>'
        f'<button type="button" class="play" data-pause="{t("Pause slideshow", "Mettre en pause")}" data-play="{t("Play slideshow", "Reprendre le défilement")}" aria-label="{t("Pause slideshow", "Mettre en pause")}">'
        f'<svg class="i-pause" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 2h4v12H3zM9 2h4v12H9z"/></svg>'
        f'<svg class="i-play" viewBox="0 0 16 16" aria-hidden="true" style="display:none"><path d="M4 2l10 6-10 6z"/></svg></button></div>')
    return (f'<section class="hero" aria-roledescription="carousel" aria-label="{t("AmeriBridge highlights", "À la une")}">'
            f'<div class="slides">{"".join(out)}</div>{controls}</section>')


def steps():
    """Le processus officiel d'admission, en sept étapes (donné par la direction le 6 décembre 2026)."""
    return [
        (t("Selection of the academic program", "Choix du programme"),
         t("Master of Global Public Health or PhD in Health Sciences. Your path begins with English preparation on January 18, 2027.",
           "Master of Global Public Health ou PhD in Health Sciences. Votre parcours commence par la préparation en anglais le 18 janvier 2027.")),
        (t("Online application and document submission", "Candidature en ligne et envoi des documents"),
         t("One form on this website: your details and documents, then the USD 20 application fee on a secure Stripe page. An automatic e-mail confirms it.",
           "Un seul formulaire sur ce site : vos informations et vos documents, puis les frais de candidature (20 $ US) sur une page sécurisée Stripe. Un e-mail automatique le confirme.")),
        (t("Evaluation by the Admissions Committee", "Évaluation par le comité d’admission"),
         t("The Admissions Committee evaluates your application.", "La commission d’admission évalue votre dossier de candidature.")),
        (t("Interview or additional documents, if required", "Entretien ou documents complémentaires, si nécessaire"),
         t("If necessary, the committee may invite you to an evaluation interview and/or ask for additional documents before deciding on your final admission.",
           "Si nécessaire, la commission peut solliciter un entretien d’évaluation avec vous et/ou demander des documents complémentaires avant de se prononcer sur votre admission définitive.")),
        (t("Official admission letter", "Lettre officielle d’admission"),
         t("You receive the committee’s decision in an official letter.", "Vous recevez la décision du comité par lettre officielle.")),
        (t("Tuition payment and official receipt", "Paiement des frais de scolarité et reçu officiel"),
         t("You pay your tuition and receive an official receipt.", "Vous réglez vos frais de scolarité et recevez un reçu officiel.")),
        (t("Student registration and LMS access", "Inscription et accès à la plateforme"),
         t("You are registered as a student and receive your access to the learning platform (LMS).",
           "Vous êtes inscrit comme étudiant et recevez votre accès à la plateforme d’apprentissage (LMS).")),
    ]


def route():
    items = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in steps())
    return f'<ol class="route"><span class="fill" aria-hidden="true"></span>{items}</ol>'


def steps_section(anchor="steps"):
    return f'''<section class="sec navy" id="{anchor}"><div class="wrap split top-align">
<div class="sticky"><h2>{t("Seven steps to <em>your program.</em>", "Sept étapes jusqu’à <em>votre programme.</em>")}</h2>
<p class="lead">{t("The admission process, from your choice of program to your first login.", "La procédure d’admission, du choix du programme à votre première connexion.")}</p>
<div class="actions"><a class="btn" href="{register_url()}">{t("Apply", "Candidater")}</a><a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}{t("Ask a question", "Poser une question")}</a></div></div>
{route()}
</div></section>'''


def faq_items():
    return [
        (t("Which programs can I apply to?", "À quels programmes puis-je candidater ?"),
         t("The Master of Global Public Health and the PhD in Health Sciences. Applications are open for both.",
           "Au Master of Global Public Health et au PhD in Health Sciences. Les candidatures sont ouvertes pour les deux.")),
        (t("Why does my path start with English?", "Pourquoi mon parcours commence-t-il par l’anglais ?"),
         t("Both programs are taught in English. From January 18, 2027, the preparation builds the academic and medical English you will study in. For the PhD, Advanced English 2 and 3 are core courses for non-native speakers without a graduate degree in English.",
           "Les deux programmes sont enseignés en anglais. Dès le 18 janvier 2027, la préparation développe l’anglais académique et médical dans lequel vous étudierez. Pour le PhD, Advanced English 2 et 3 font partie des cours obligatoires pour les non-anglophones sans diplôme de troisième cycle en anglais.")),
        (t("Does the preparation guarantee my admission?", "La préparation garantit-elle mon admission ?"),
         t("No. Admission to the Master’s or the PhD is decided by the Admissions Committee, on the basis of your full application.",
           "Non. L’admission au Master ou au PhD est décidée par le comité d’admission, sur la base de votre dossier complet.")),
        (t("When do the programs start?", "Quand commencent les programmes ?"),
         t("The English preparation starts January 18, 2027. The Master of Global Public Health starts June 18, 2027. The PhD in Health Sciences also starts June 18, 2027.",
           "La préparation en anglais commence le 18 janvier 2027. Le Master of Global Public Health commence le 18 juin 2027. Le PhD in Health Sciences commence aussi le 18 juin 2027.")),
        (t("Who can apply to the PhD?", "Qui peut candidater au PhD ?"),
         t("Holders of a master’s degree in a health science field, doctors (MD) and pharmacists (PharmD), with a research project.",
           "Les titulaires d’un master dans une discipline de santé, les médecins (MD) et les pharmaciens (PharmD), avec un projet de recherche.")),
        (t("How much does it cost?", "Combien ça coûte ?"),
         t("The application fee is USD 20, non-refundable. Tuition for the Master’s and the PhD is USD 250 per credit. University fees and the payment terms are on the Admissions page.",
           "Les frais de candidature sont de 20 $ US, non remboursables. La scolarité du Master et du PhD est de 250 $ US par crédit. Les frais universitaires et les modalités de paiement sont sur la page Admissions.")),
        (t("How do I apply?", "Comment candidater ?"),
         t("Choose your program, fill in the online form, add your CV, your diplomas, your transcripts and any other relevant document, write your motivation letter, then pay the USD 20 application fee on a secure Stripe page. It is one continuous process, confirmed by an automatic e-mail.",
           "Choisissez votre programme, remplissez le formulaire en ligne, ajoutez votre CV, vos diplômes, vos relevés de notes et tout autre document pertinent, rédigez votre lettre de motivation, puis payez les frais de candidature (20 $ US) sur une page sécurisée Stripe. C’est un seul parcours, confirmé par un e-mail automatique.")),
        (t("Is applying the same as admission?", "Candidater, est-ce être admis ?"),
         t("No. Your application is evaluated by the Admissions Committee first. Admission is confirmed by an official letter.",
           "Non. Votre dossier est d’abord évalué par le comité d’admission. L’admission est confirmée par une lettre officielle.")),
    ]


def faq_section(title=None):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq_items())
    return f'''<section class="sec" id="faq"><div class="wrap split top-align">
<div><h2>{title or t("Your questions, <em>answered.</em>", "Vos questions, <em>nos réponses.</em>")}</h2>
<p>{t("Something else?", "Une autre question ?")} <a href="{wa_url()}" rel="noopener">{t("Write to us on WhatsApp", "Écrivez-nous sur WhatsApp")}</a> {t("or", "ou")} <a href="mailto:{EMAIL}">{t("by e-mail", "par e-mail")}</a>.</p></div>
<div class="faq">{items}</div></div></section>'''


def final_cta():
    person = layered("closing", t("A smiling young woman looking back over her shoulder", "Une jeune femme souriante qui se retourne"),
                     ((170, -60), 90, [("L", 700), ("A", -90), ("L", 900)]), "(max-width: 860px) 80vw, 40vw")
    return f'''<section class="final"><div class="wrap split">
<div class="text"><h2>{t("Your path starts <em>January 18.</em>", "Votre parcours commence <em>le 18 janvier.</em>")}</h2>
<p class="lead">{t("Apply now to the Master of Global Public Health or the PhD in Health Sciences.", "Candidatez dès maintenant au Master of Global Public Health ou au PhD in Health Sciences.")}</p>
<div class="actions"><a class="btn" href="{register_url()}">{t("Apply", "Candidater")}</a><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{PHONE}</a></div></div>
{person}</div></section>'''


def prep_courses():
    detail = t("Course details", "Détail du cours (en anglais)")
    facts = t("12 weeks · 80% online · 3 credits · general and medical vocabulary",
              "12 semaines · 80 % en ligne · 3 crédits · vocabulaire général et médical")
    return f'''<ul class="rows">
<li><h3>Advanced English 2</h3><p>{t("Speaking and writing for work and study: meetings, presentations, e-mails, short reports.", "Parler et écrire pour le travail et les études : réunions, présentations, e-mails, rapports courts.")}<br><span class="data">{facts}</span></p><a class="more" href="/advanced-english-2.html">{detail}<i></i></a></li>
<li><h3>Advanced English 3</h3><p>{t("Clearer, more confident English for academic and professional use: reports, proposals, presentations.", "Un anglais plus clair et plus assuré pour l’usage académique et professionnel : rapports, propositions, présentations.")}<br><span class="data">{facts}</span></p><a class="more" href="/advanced-english-3.html">{detail}<i></i></a></li>
</ul>'''


# ---------------------------------------------------------------- les deux programmes ouverts
OFFERS = [
    dict(code="mgph", slug="master-global-public-health", photo="m-public-health",
         level=("Master’s degree", "Master"),
         line=("Understand and act on health challenges in an interconnected world.", "Comprendre et agir sur les défis de santé d’un monde interconnecté."),
         facts=[(("Format", "Format"), ("Online · 36 credits", "En ligne · 36 crédits")),
                (("English preparation", "Préparation en anglais"), ("From January 18, 2027", "Dès le 18 janvier 2027")),
                (("Program starts", "Début du Master"), ("June 18, 2027", "18 juin 2027"))]),
    dict(code="phd", slug="phd-health-sciences", photo="d-phd",
         level=("Doctorate", "Doctorat"),
         line=("Become an independent researcher and leader in health.", "Devenir un chercheur indépendant et un leader en santé."),
         facts=[(("For", "Pour"), ("Health science master’s, MD or PharmD", "Master en santé, MD ou PharmD")),
                (("English preparation", "Préparation en anglais"), ("From January 18, 2027", "Dès le 18 janvier 2027")),
                (("Program starts", "Début du PhD"), ("June 18, 2027", "18 juin 2027"))]),
]


def offer_card(o):
    name = catalog.BY_SLUG[o["slug"]]["name"]
    alt = catalog.BY_SLUG[o["slug"]]["alt"]
    picture = (f'<picture><source media="(max-width: 760px)" srcset="/assets/img/{o["photo"]}-t-640.webp 640w, /assets/img/{o["photo"]}-t-1080.webp 1080w" sizes="100vw">'
               f'{img(o["photo"] + "-w", (800, 1600), "(max-width: 760px) 100vw, 50vw", alt)}</picture>')
    facts = "".join(f"<div><dt>{t(*k)}</dt><dd>{t(*v)}</dd></div>" for k, v in o["facts"])
    return (f'<article class="offer reveal"><div class="offer-art">{picture}{lanes((1600, 1066), CORNER_ROUTE, 11, fit="xMaxYMin slice")}</div>{avail(True)}'
            f'<div class="offer-body"><p class="data">{t(*o["level"])}</p><h3><a href="{url(o["slug"] + ".html")}">{name}</a></h3>'
            f'<p class="offer-line">{t(*o["line"])}</p><dl class="offer-facts">{facts}</dl>'
            f'<div class="actions"><a class="btn" href="{register_url(o["code"])}">{t("Apply", "Candidater")}</a>'
            f'<a class="more" href="{url(o["slug"] + ".html")}">{t("Discover the program", "Découvrir le programme (en anglais)")}<i></i></a></div></div></article>')


def offers_section():
    return f'''<section class="sec" id="programs"><div class="wrap">
<div class="offers-head reveal"><h2>{t("Two programs. <em>Open for applications.</em>", "Deux programmes. <em>Candidatures ouvertes.</em>")}</h2>
<p class="lead">{t("Choose your program first. Your path begins with English preparation on January 18, 2027.", "Choisissez d’abord votre programme. Votre parcours commence par la préparation en anglais le 18 janvier 2027.")}</p></div>
<div class="offers">{"".join(offer_card(o) for o in OFFERS)}</div></div></section>'''


def prep_facts():
    return f'''<dl class="facts">
<div><dt>{t("What", "Quoi")}</dt><dd>{t("Academic and medical English", "Anglais académique et médical")}</dd></div>
<div><dt>{t("For", "Pour qui")}</dt><dd>{t("Applicants to the Master’s and the PhD", "Les candidats au Master et au PhD")}</dd></div>
<div><dt>{t("Starts", "Début")}</dt><dd>{t("January 18, 2027", "18 janvier 2027")}</dd></div>
<div><dt>{t("Period", "Période")}</dt><dd>{t("January to June 2027", "De janvier à juin 2027")}</dd></div>
<div><dt>{t("Format", "Format")}</dt><dd>{t("Online", "En ligne")}</dd></div>
</dl>'''


def home():
    learner = layered("learner", t("A smiling learner holding a phone and notebooks", "Une apprenante souriante avec son téléphone et ses cahiers"),
                      ((-60, 700), 0, [("L", 900), ("A", -90), ("L", 760)]))
    film_cta = (f'<a class="btn" href="{register_url()}">{t("Apply now", "Candidater")}</a>'
                f'<p class="data">{t("Online · Application fee USD 20, non-refundable", "En ligne · Frais de candidature 20 $ US, non remboursables")}</p>')
    body = hero() + film(film_cta, "film-home") + offers_section() + about_section() + path_section() + f'''
<section class="sec mist" id="english"><div class="wrap split">
<div class="reveal"><h2>{t("English, <em>the first step.</em>", "L’anglais, <em>la première étape.</em>")}</h2>
<p class="lead">{t("Your program is taught in English. The preparation gives you the language of your studies before your program begins.", "Votre programme est enseigné en anglais. La préparation vous donne la langue de vos études avant le début de votre programme.")}</p>
{prep_facts()}
<div class="actions"><a class="btn dark" href="{url("english-program.html")}">{t("See the preparation", "Voir la préparation")}</a><a class="btn" href="{register_url()}">{t("Apply", "Candidater")}</a></div></div>
{learner}
</div></section>

{steps_section()}

<section class="band">{img("bridge", (800, 1600, 2400), "100vw", t("A long bridge crossing deep blue water, seen from above", "Un long pont franchissant une eau bleu profond, vu du ciel"))}
<div class="wrap"><h2>{t("One bridge between <em>where you are</em> and where you want to go.", "Un pont entre <em>là où vous êtes</em> et là où vous voulez aller.")}</h2></div></section>

<section class="sec navy academics" id="academics"><div class="wrap">
<div class="academics-head reveal"><h2>{t("All our academic <em>paths.</em>", "Toutes nos voies <em>académiques.</em>")}</h2>
<p class="lead">{t("AmeriBridge is a private American online university with an international vocation, focused on health sciences, research and professional development.", "AmeriBridge est une université américaine privée, en ligne, à vocation internationale, tournée vers les sciences de la santé, la recherche et le développement professionnel.")}</p></div>
{category_grid()}
<p class="data calendar-link"><a href="/admissions.html#calendar">{t("Academic calendar", "Calendrier académique (en anglais)")}</a> · <a href="/admissions.html#tuition">{t("Tuition and fees", "Frais de scolarité (en anglais)")}</a></p>
</div></section>

{faq_section()}
{final_cta()}'''
    return page("index.html",
                t("AmeriBridge University | Master of Global Public Health and PhD in Health Sciences online", "AmeriBridge University | Master en santé publique et PhD en sciences de la santé en ligne"),
                t("Apply to the Master of Global Public Health or the PhD in Health Sciences, online. Your path begins with English preparation on January 18, 2027.",
                  "Candidatez au Master of Global Public Health ou au PhD in Health Sciences, en ligne. Votre parcours commence par une préparation en anglais le 18 janvier 2027."),
                body, "home",
                '\n<link rel="preload" as="image" imagesrcset="/assets/img/hero-1-d-1600.webp 1600w, /assets/img/hero-1-d-2400.webp 2400w" imagesizes="100vw" media="(min-width: 900px) and (min-aspect-ratio: 1/1)" fetchpriority="high">'
                '\n<link rel="preload" as="image" imagesrcset="/assets/img/hero-1-m-720.webp 720w, /assets/img/hero-1-m-1080.webp 1080w" imagesizes="100vw" media="(max-width: 899px), (max-aspect-ratio: 1/1)" fetchpriority="high">')


# ---------------------------------------------------------------- candidature
def program_choice():
    cards = []
    for o in OFFERS:
        name = catalog.BY_SLUG[o["slug"]]["name"]
        start = t(*o["facts"][2][1])
        cards.append(
            f'<label class="choice"><input type="radio" name="program" value="{o["code"]}" required>'
            f'<span class="choice-box"><span class="data">{t(*o["level"])}</span><strong>{name}</strong>'
            f'<span>{t("Program starts:", "Début du programme :")} {start}</span></span></label>')
    return (f'<fieldset class="field full choices" id="program-field"><legend class="vh">{t("Your program", "Votre programme")}</legend>'
            f'<div class="choice-row">{"".join(cards)}</div></fieldset>'
            f'<div class="prep-note full" role="note"><span class="n" aria-hidden="true">1</span>'
            f'<p><strong>{t("Your path begins with English preparation on January 18, 2027.", "Votre parcours commence par la préparation en anglais le 18 janvier 2027.")}</strong> '
            f'{t("It is part of your path to the program you choose: academic and medical English, online, from January to June 2027.", "Elle fait partie de votre parcours vers le programme choisi : anglais académique et médical, en ligne, de janvier à juin 2027.")}</p></div>')


def committee_note():
    return t("Please note: the Admissions Committee evaluates your application. If necessary, it may invite you to an evaluation interview and/or ask for additional documents before deciding on your final admission.",
             "NB : la commission d’admission procédera à l’évaluation de votre dossier de candidature. Elle pourra, si nécessaire, solliciter un entretien d’évaluation avec vous et/ou demander des documents complémentaires avant de se prononcer sur votre admission définitive.")


def register_form():
    levels = [("Beginner", t("Beginner", "Débutant")), ("Elementary", t("Elementary", "Élémentaire")),
              ("Intermediate", t("Intermediate", "Intermédiaire")), ("Upper Intermediate", t("Upper intermediate", "Intermédiaire avancé")),
              ("Advanced", t("Advanced", "Avancé")), ("Not sure", t("I am not sure", "Je ne sais pas"))]
    degrees = [("Bachelor's degree", t("Bachelor’s degree", "Licence (bachelor)")), ("Master's degree", t("Master’s degree", "Master")),
               ("Doctor of Medicine (MD)", t("Doctor of Medicine (MD)", "Doctorat en médecine (MD)")),
               ("Doctor of Pharmacy (PharmD)", t("Doctor of Pharmacy (PharmD)", "Doctorat en pharmacie (PharmD)")),
               ("Other doctorate", t("Other doctorate", "Autre doctorat")), ("Other", t("Other", "Autre"))]
    send_label = t("<span>Send my application and pay <span class='nowrap'>(USD 20)</span></span>", "<span>Envoyer ma candidature et payer <span class='nowrap'>(20 $ US)</span></span>")
    docs_hint = t("A clear photo or scan. JPG, PNG or PDF, up to 3 MB.", "Une photo ou un scan lisible. JPG, PNG ou PDF, 3 Mo maximum.")
    multi_hint = t("Several pages? Put them together in one PDF. JPG, PNG or PDF, up to 3 MB.", "Plusieurs pages ? Réunissez-les dans un seul PDF. JPG, PNG ou PDF, 3 Mo maximum.")
    return f'''<div class="formbox">
<form class="form apply" action="/api/apply" method="POST" enctype="multipart/form-data" data-form="apply" data-fallback="{FORM_URL}">
{hidden([("language", kit.LANG), ("source", "")])}
{HONEYPOT}
<div class="status top" role="alert" aria-live="assertive"></div>
<div class="part full" role="group" aria-labelledby="part-1">
<h3 class="part-title" id="part-1"><span class="n" aria-hidden="true">1</span>{t("Your program", "Votre programme")}</h3>
{program_choice()}
</div>
<div class="part full" role="group" aria-labelledby="part-2">
<h3 class="part-title" id="part-2"><span class="n" aria-hidden="true">2</span>{t("About you", "Vous")}</h3>
{field("full_name", t("Full name", "Nom complet"), extra='autocomplete="name"')}
{field("email", t("E-mail address", "Adresse e-mail"), "email", extra='autocomplete="email" inputmode="email"', hint=t("Your confirmation is sent here.", "Votre confirmation est envoyée à cette adresse."))}
{field("phone", t("WhatsApp number", "Numéro WhatsApp"), "tel", extra='autocomplete="tel" inputmode="tel"', hint=t("With your country code.", "Avec l’indicatif du pays."))}
{field("country", t("Country of residence", "Pays de résidence"), extra='autocomplete="country-name"')}
{field("highest_degree", t("Your highest degree", "Votre diplôme le plus élevé"), "select", options=degrees)}
{field("profession", t("Your profession", "Votre profession"), extra='autocomplete="organization-title"', hint=t("For example: nurse, pharmacist, physician, researcher.", "Par exemple : infirmier, pharmacien, médecin, chercheur."))}
{field("english_level", t("Your English today", "Votre anglais aujourd’hui"), "select", options=levels)}
{field("motivation", t("Motivation letter", "Lettre de motivation"), "textarea", full=True, maxlength=3000, hint=t("Why this program, and what you want to do with it. 50 to 3,000 characters.", "Pourquoi ce programme, et ce que vous voulez en faire. De 50 à 3 000 caractères."))}
<div class="field full" data-for="phd"><label for="research_summary">{t("Your research project, in brief", "Votre projet de recherche, en bref")} <small>({t("PhD only", "PhD uniquement")})</small></label><textarea id="research_summary" name="research_summary" maxlength="3000"></textarea><small>{t("The question you want to study and why it matters. 50 to 3,000 characters.", "La question que vous voulez étudier et pourquoi elle compte. De 50 à 3 000 caractères.")}</small></div>
</div>
<div class="part full" role="group" aria-labelledby="part-3">
<h3 class="part-title" id="part-3"><span class="n" aria-hidden="true">3</span>{t("Your documents", "Vos documents")}</h3>
{field("cv", t("Your up-to-date CV", "Votre curriculum vitae (CV) à jour"), "file", full=True, hint=docs_hint)}
{field("diplomas", t("Copies of your diplomas", "Copies de vos diplômes"), "file", full=True, hint=multi_hint)}
{field("transcripts", t("Copies of your transcripts", "Copies de vos relevés de notes"), "file", full=True, hint=multi_hint)}
{field("other_documents", t("Any other relevant document", "Tout autre document pertinent"), "file", full=True, required=False, hint=t("Certificates, training certificates, professional certificates, or anything else related to the program you apply to. One file, JPG, PNG or PDF, up to 3 MB.", "Certificats, attestations de formation, attestations professionnelles ou tout autre document en rapport avec la formation demandée. Un seul fichier, JPG, PNG ou PDF, 3 Mo maximum."))}
<p class="full data">{t("All files together: 4 MB at most.", "Tous les fichiers ensemble : 4 Mo au maximum.")}</p>
<p class="full prep-note">{committee_note()}</p>
</div>
<div class="part full" role="group" aria-labelledby="part-4">
<h3 class="part-title" id="part-4"><span class="n" aria-hidden="true">4</span>{t("Application fee", "Frais de candidature")}</h3>
<dl class="facts full" style="margin-top:0">
<div><dt>{t("Amount", "Montant")}</dt><dd>{t("USD 20, non-refundable", "20 $ US, non remboursables")}</dd></div>
<div><dt>{t("How", "Comment")}</dt><dd>{t("When you send this form, your documents reach our team and you go to a secure Stripe page to pay. Card details are entered there, not on this website.", "Quand vous envoyez ce formulaire, vos documents parviennent à notre équipe et vous passez sur une page sécurisée Stripe pour payer. Les données de carte y sont saisies, pas sur ce site.")}</dd></div>
<div><dt>{t("Then", "Ensuite")}</dt><dd>{t("Once the payment goes through, you receive an automatic e-mail confirming your application, with your reference.", "Dès que le paiement est effectué, vous recevez un e-mail automatique qui confirme votre candidature, avec votre référence.")}</dd></div>
</dl>
{consent(t("The information and documents I send are mine. AmeriBridge University may use them to review my application. I understand the USD 20 application fee is non-refundable and is not an admission.", "Les informations et documents que j’envoie sont les miens. AmeriBridge University peut les utiliser pour examiner ma candidature. Je comprends que les frais de candidature de 20 $ US sont non remboursables et ne valent pas admission."), "application_consent")}
</div>
<div class="status" role="alert" aria-live="assertive"></div>
<div class="full"><button class="btn" type="submit">{send_label}</button></div>
<p class="full data">{t("Your documents are used only for your application.", "Vos documents servent uniquement à votre candidature.")} <a href="{url("privacy-policy.html")}">{t("Privacy policy", "Politique de confidentialité")}</a></p>
</form>
<div class="done" id="apply-fallback" tabindex="-1" hidden role="status">
<h3>{t("We have your details.", "Nous avons bien reçu vos informations.")}</h3>
<p>{t("Sending documents and paying online is not available right now. Our team will contact you by e-mail, phone or WhatsApp to complete your application with you. No payment has been taken.", "L’envoi des documents et le paiement en ligne ne sont pas disponibles pour le moment. Notre équipe vous contactera par e-mail, téléphone ou WhatsApp pour compléter votre candidature avec vous. Aucun paiement n’a été effectué.")}</p>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{t("Write to us now", "Nous écrire maintenant")}</a></div></div>
</div>'''


def apply_page():
    need = [t("Your up-to-date curriculum vitae (CV)", "Votre curriculum vitae (CV) à jour"),
            t("Copies of your diplomas", "Les copies de vos diplômes"),
            t("Copies of your transcripts", "Les copies de vos relevés de notes"),
            t("Any other relevant document related to the program (certificates, training certificates, professional certificates, etc.)", "Tout autre document pertinent en rapport avec la formation demandée (certificats, attestations de formation, attestations professionnelles, etc.)"),
            t("A motivation letter, written in the form", "Une lettre de motivation, rédigée dans le formulaire"),
            t("For the PhD: a short summary of your research project", "Pour le PhD : un court résumé de votre projet de recherche"),
            t("The USD 20 application fee, on a secure Stripe page", "Les frais de candidature de 20 $ US, sur une page sécurisée Stripe")]
    items = "".join(f"<li>{x}</li>" for x in need)
    body = f'''<header class="pagehead"><div class="wrap"><h1>{t("Apply to <em>your program.</em>", "Candidatez à <em>votre programme.</em>")}</h1>
<p class="lead">{t("Master of Global Public Health or PhD in Health Sciences. One application: your program, your documents, the application fee.", "Master of Global Public Health ou PhD in Health Sciences. Une seule candidature : votre programme, vos documents, les frais de candidature.")}</p><span class="tail" aria-hidden="true"></span></div></header>
<section class="sec mist" id="register"><div class="wrap split top-align apply-split">
<div><h2>{t("What you <em>need.</em>", "Ce qu’il vous <em>faut.</em>")}</h2>
<ul class="marks">{items}</ul>
<p class="prep-note">{committee_note()}</p>
<p><a class="more" href="/admissions.html#process">{t("The seven steps of admission", "Les sept étapes de l’admission (en anglais)")}<i></i></a></p>
<p>{t("Prefer to talk first?", "Vous préférez d’abord échanger ?")} <a href="{wa_url()}" rel="noopener">WhatsApp {PHONE}</a></p></div>
{register_form()}
</div></section>'''
    return page("apply.html",
                t("Apply: Master of Global Public Health or PhD in Health Sciences | AmeriBridge", "Candidater au Master of Global Public Health ou au PhD in Health Sciences | AmeriBridge"),
                t("Apply online to the Master of Global Public Health or the PhD in Health Sciences: your documents and the USD 20 application fee in one process.",
                  "Candidatez en ligne au Master of Global Public Health ou au PhD in Health Sciences : vos documents et les frais de candidature de 20 $ US en un seul parcours."),
                body, "apply")


def english_program():
    """La préparation en anglais : étape 1 du parcours vers le Master ou le PhD, jamais une offre à part."""
    head_photo = layered("smile", t("A smiling woman with glasses using her phone", "Une femme à lunettes souriante, son téléphone en main"),
                         ((-60, 790), 0, [("L", 760), ("A", -90), ("L", 800)]))
    head_photo = head_photo.replace(' loading="lazy"', '')
    goals = [
        (t("Speak", "Parler"), t("Take part in academic discussions and present your work with more confidence.", "Participer aux échanges académiques et présenter vos travaux avec plus d’assurance.")),
        (t("Understand", "Comprendre"), t("Follow spoken English in classes, meetings and scientific talks.", "Suivre l’anglais parlé en cours, en réunion et dans les présentations scientifiques.")),
        (t("Read and write", "Lire et écrire"), t("Work with academic texts and write reports and proposals clearly.", "Travailler des textes académiques et rédiger clairement rapports et propositions.")),
    ]
    pillars = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in goals)
    body = f'''<header class="pagehead with-photo"><div class="wrap split">
<div class="text"><h1>{t("English preparation. <em>Step 1 of your path.</em>", "Préparation en anglais. <em>Étape 1 de votre parcours.</em>")}</h1>
<p class="lead">{t("Your Master’s or PhD is taught in English. From January 18, 2027, you prepare the academic and medical English you will study in.", "Votre Master ou votre PhD est enseigné en anglais. Dès le 18 janvier 2027, vous préparez l’anglais académique et médical dans lequel vous étudierez.")}</p>
<div class="actions"><a class="btn" href="{register_url()}">{t("Apply to a program", "Candidater à un programme")}</a><a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}WhatsApp</a></div></div>
{head_photo}</div></header>

<section class="sec"><div class="wrap split top-align">
<div class="reveal"><h2>{t("The essentials", "L’essentiel")}</h2>
<p class="lead">{t("The preparation is part of your path to a program. You apply to the Master of Global Public Health or the PhD in Health Sciences, not to the preparation alone.", "La préparation fait partie de votre parcours vers un programme. Vous candidatez au Master of Global Public Health ou au PhD in Health Sciences, pas à la préparation seule.")}</p>
<p>{t("For the PhD, Advanced English 2 and 3 are core courses for non-native English speakers without a graduate degree in English.", "Pour le PhD, Advanced English 2 et 3 font partie des cours obligatoires pour les non-anglophones sans diplôme de troisième cycle en anglais.")}</p></div>
<div class="reveal">{prep_facts()}</div></div></section>

<section class="sec mist"><div class="wrap">
<div class="split"><div class="reveal"><h2>{t("What you will <em>work on.</em>", "Ce que vous allez <em>travailler.</em>")}</h2>
<p class="lead">{t("General and medical vocabulary, speaking and writing for study and research, with instructor feedback.", "Vocabulaire général et médical, expression orale et écrite pour les études et la recherche, avec les retours de l’enseignant.")}</p></div>
{photo("speaker", (800, 1600), t("A woman presenting with confidence in front of a whiteboard", "Une femme qui présente avec assurance devant un tableau"))}</div>
<ul class="pillars reveal">{pillars}</ul></div></section>

<section class="sec"><div class="wrap"><h2 class="reveal">{t("The <em>courses.</em>", "Les <em>cours.</em>")}</h2>
<div class="reveal">{prep_courses()}</div></div></section>

{path_section()}

{steps_section()}

{faq_section()}
{final_cta()}'''
    return page("english-program.html",
                t("English preparation for the Master’s and PhD, from January 18, 2027 | AmeriBridge", "Préparation en anglais pour le Master et le PhD, dès le 18 janvier 2027 | AmeriBridge"),
                t("The first step of your path to the Master of Global Public Health or the PhD in Health Sciences: academic and medical English, online, from January 18, 2027.",
                  "La première étape de votre parcours vers le Master of Global Public Health ou le PhD in Health Sciences : anglais académique et médical, en ligne, dès le 18 janvier 2027."),
                body, "english-program")


def application_received():
    """Page où Stripe ramène le candidat une fois le paiement effectué."""
    body = f'''<header class="pagehead"><div class="wrap"><h1>{t("Application <em>received.</em>", "Candidature <em>reçue.</em>")}</h1>
<p class="lead">{t("Thank you for applying to AmeriBridge University.", "Merci d’avoir candidaté à AmeriBridge University.")}</p><span class="tail" aria-hidden="true"></span></div></header>
<section class="sec"><div class="wrap split top-align">
<div class="reveal"><h2>{t("Your <em>confirmation.</em>", "Votre <em>confirmation.</em>")}</h2>
<p class="lead" id="ref-line" hidden>{t("Your reference:", "Votre référence :")} <strong id="ref"></strong></p>
<p>{t("You receive an automatic e-mail confirming your application. If you do not see it, check your spam folder, then write to us with your reference.", "Vous recevez un e-mail automatique qui confirme votre candidature. Si vous ne le voyez pas, regardez dans vos courriers indésirables, puis écrivez-nous en indiquant votre référence.")}</p></div>
<div class="reveal"><h2>{t("What happens <em>next.</em>", "La <em>suite.</em>")}</h2>
<p>{t("The Admissions Committee evaluates your application. It may invite you to an interview or ask for other documents. Admission is confirmed by an official letter. The application fee is non-refundable and is not an admission.", "Le comité d’admission évalue votre dossier. Il peut vous inviter à un entretien ou vous demander d’autres documents. L’admission est confirmée par une lettre officielle. Les frais de candidature sont non remboursables et ne valent pas admission.")}</p>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{PHONE}</a><a class="btn dark" href="{url("index.html")}">{t("Back to the home page", "Retour à l’accueil")}</a></div></div>
</div></section>'''
    return page("application-received.html", t("Application received | AmeriBridge University", "Candidature reçue | AmeriBridge University"),
                t("Your application to AmeriBridge University has been received.", "Votre candidature à AmeriBridge University a été reçue."),
                body, "application", preload='<meta name="robots" content="noindex">')
