"""Accueil et programme d'anglais (anglais et français)."""
from kit import *  # noqa: F401,F403
import kit
from about_home import about_section
from pages_landing import booking, call_box, call_note, hero_art, journey, wa_hero

def home_hero():
    """Le même premier écran que la page Admissions 2027 : visage dégagé, titre dessous, peu de texte."""
    programs = (("mgph", "Master of Global Public Health", t("", "Santé publique mondiale")),
                ("phd", "PhD in Health Sciences", t("", "Doctorat en sciences de la santé")))
    picks = ""
    for code, name, meaning in programs:
        small = f"<small>{meaning}</small>" if meaning else ""
        picks += f'<li><a href="{register_url(code)}"><span>{name}{small}</span><i aria-hidden="true"></i></a></li>'
    title = t("Study at an American university. <em>From your own country.</em>",
              "Étudiez dans une université américaine. <em>Depuis votre pays.</em>")
    return f'''<section class="lp-hero is-all home-hero">
{hero_art(None)}
<div class="lp-hero-copy">
<h1>{title}</h1>
<ul class="lp-picks" aria-label="{t("Programs open for applications", "Programmes ouverts à la candidature")}">{picks}</ul>
<div class="lp-actions"><a class="btn lp-main" href="{register_url()}">{t("Start your application", "Commencer ma candidature")}</a>
{booking("home", "btn ghost lp-ask")}
{wa_hero()}</div>
</div>
</section>'''


def steps():
    """Le processus officiel d'admission, en sept étapes (donné par la direction le 6 décembre 2026)."""
    return [
        (t("Selection of the academic program", "Choix du programme"),
         t("Master of Global Public Health or PhD in Health Sciences. Your path begins with English preparation on January 18, 2027.",
           "Master of Global Public Health ou PhD in Health Sciences. Votre parcours commence par la préparation en anglais le 18 janvier 2027.")),
        (t("Application, advisor call and application fee", "Candidature, rendez-vous et frais de candidature"),
         t("You send your details and documents online, with nothing to pay, and choose the time of your advisor call in the same form. An advisor calls you to talk about your project; you pay the USD 20 application fee after it, on a secure Stripe page.",
           "Vous envoyez vos informations et vos documents en ligne, sans rien payer, et vous choisissez l’heure de votre rendez-vous dans le même formulaire. Un conseiller vous appelle pour parler de votre projet ; les frais de candidature (20 $ US) se paient après cet échange, sur une page sécurisée Stripe.")),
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
    items = [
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
         t("Holders of a master’s degree in a health science field, with a research project.",
           "Les titulaires d’un master dans une discipline de santé, avec un projet de recherche.")),
        (t("How much does it cost?", "Combien ça coûte ?"),
         t("The application fee is USD 20, non-refundable, paid after your call with an advisor. Tuition for the Master’s and the PhD is USD 250 per credit. University fees and the payment terms are on the Admissions page.",
           "Les frais de candidature sont de 20 $ US, non remboursables, payés après votre rendez-vous avec un conseiller. La scolarité du Master et du PhD est de 250 $ US par crédit. Les frais universitaires et les modalités de paiement sont sur la page Admissions.")),
        (t("How do I apply?", "Comment candidater ?"),
         t("Choose your program, fill in the online form, add your CV with your ID, your last diploma and any document related to your program (PDF), write a few words on your motivation, choose the time of your advisor call and send: there is nothing to pay yet. An advisor calls you to talk about your project; you pay the USD 20 application fee after it.",
           "Choisissez votre programme, remplissez le formulaire en ligne, ajoutez votre CV avec votre pièce d’identité, votre dernier diplôme et les documents liés à la formation (PDF), écrivez quelques mots sur votre motivation, choisissez l’heure de votre rendez-vous et envoyez : rien à payer à ce stade. Un conseiller vous appelle pour parler de votre projet ; les frais de candidature (20 $ US) se paient après cet échange.")),
        (t("Is applying the same as admission?", "Candidater, est-ce être admis ?"),
         t("No. Your application is evaluated by the Admissions Committee first. Admission is confirmed by an official letter.",
           "Non. Votre dossier est d’abord évalué par le comité d’admission. L’admission est confirmée par une lettre officielle.")),
    ]
    items.insert(1, registration_faq())
    return items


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
         facts=[(("For", "Pour"), ("Health science master’s", "Master en santé")),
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
    film_cta = f'<a class="btn" href="{register_url()}">{t("Apply now", "Candidater")}</a>'
    body = home_hero() + journey(None, "path") + film(film_cta, "film-home") + offers_section() + about_section() + f'''
<section class="band">{img("bridge", (800, 1600, 2400), "100vw", t("A long bridge crossing deep blue water, seen from above", "Un long pont franchissant une eau bleu profond, vu du ciel"))}
<div class="wrap"><h2>{t("One bridge between <em>where you are</em> and where you want to go.", "Un pont entre <em>là où vous êtes</em> et là où vous voulez aller.")}</h2></div></section>

<section class="sec navy academics" id="academics"><div class="wrap">
<div class="academics-head reveal"><h2>{t("All our academic <em>paths.</em>", "Toutes nos voies <em>académiques.</em>")}</h2>
<p class="lead">{t("AmeriBridge is an American online university with an international vocation, focused on health sciences, research and professional development.", "AmeriBridge est une université américaine en ligne, à vocation internationale, tournée vers les sciences de la santé, la recherche et le développement professionnel.")}</p></div>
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
                '\n<link rel="preload" as="image" imagesrcset="/assets/img/lp-femme-640.webp 640w, /assets/img/lp-femme-1080.webp 1080w" imagesizes="100vw" media="(max-width: 899px)" fetchpriority="high">'
                '\n<link rel="preload" as="image" imagesrcset="/assets/img/lp-duo-1280.webp 1280w, /assets/img/lp-duo-2200.webp 2200w" imagesizes="100vw" media="(min-width: 900px)" fetchpriority="high">',
                styles='\n<link rel="stylesheet" href="/assets/css/lp.css">')


# ---------------------------------------------------------------- candidature
def program_choice():
    """Tout le monde commence par l'anglais le 18 janvier 2027 ; on choisit ensuite d'en rester là ou de continuer."""
    master = catalog.BY_SLUG["master-global-public-health"]["name"]
    phd = catalog.BY_SLUG["phd-health-sciences"]["name"]
    paths = [("english", t("English only", "Anglais seul"), t("English Preparation", "Préparation en anglais"),
              t("January 18 to June 2027, online", "Du 18 janvier à juin 2027, en ligne")),
             ("mgph", t("English, then Master’s", "Anglais, puis Master"), master,
              t("Master starts June 18, 2027", "Début du Master : 18 juin 2027")),
             ("phd", t("English, then PhD", "Anglais, puis PhD"), phd,
              t("PhD starts June 18, 2027", "Début du PhD : 18 juin 2027"))]
    cards = "".join(
        f'<label class="choice"><input type="radio" name="program" value="{code}" required>'
        f'<span class="choice-box"><span class="data">{level}</span><strong>{name}</strong><span>{when}</span></span></label>'
        for code, level, name, when in paths)
    return (f'<div class="prep-note full" role="note"><span class="n" aria-hidden="true">1</span>'
            f'<p><strong>{t("Everyone starts with English on January 18, 2027.", "Tout le monde commence par l’anglais le 18 janvier 2027.")}</strong> '
            f'{t("Choose English only, or English followed by a Master’s or a PhD.", "Choisissez l’anglais seul, ou l’anglais suivi d’un Master ou d’un PhD.")}</p></div>'
            f'<fieldset class="field full choices" id="program-field"><legend class="vh">{t("Your program", "Votre programme")}</legend>'
            f'<div class="choice-row three">{cards}</div></fieldset>')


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
    send_label = t("Send my application", "Envoyer ma candidature")
    return f'''<div class="formbox">
<form class="form apply" action="/api/apply" method="POST" enctype="multipart/form-data" data-form="apply" data-fallback="{FORM_URL}">
{hidden([("language", kit.LANG), ("source", ""), ("call", ""), ("call_ref", "")])}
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
{field("motivation", t("Motivation", "Motivation"), "textarea", full=True, maxlength=3000, hint=t("Why this program? One or two sentences are enough.", "Pourquoi ce programme ? Une ou deux phrases suffisent."))}
<div class="field full" data-for="phd"><label for="research_summary">{t("Your research project, in brief", "Votre projet de recherche, en bref")} <small>({t("PhD only", "PhD uniquement")})</small></label><textarea id="research_summary" name="research_summary" maxlength="3000"></textarea><small>{t("The question you want to study, in one or two sentences.", "La question que vous voulez étudier, en une ou deux phrases.")}</small></div>
</div>
<div class="part full" role="group" aria-labelledby="part-3">
<h3 class="part-title" id="part-3"><span class="n" aria-hidden="true">3</span>{t("Your documents", "Vos documents")}</h3>
{field("cv", t("Your CV and your ID", "Votre CV et votre pièce d’identité"), "file", full=True, hint=t("Your up-to-date CV and your passport or national ID card: one PDF, or photos of each page.", "Votre CV à jour et votre passeport ou carte d’identité : un seul PDF, ou des photos de chaque page."))}
{field("diplomas", t("Your last diploma", "Votre dernier diplôme"), "file", full=True, hint=t("Your most recent diploma: one PDF, or a photo of each page.", "Votre diplôme le plus récent : un PDF, ou une photo de chaque page."))}
{field("other_documents", t("Documents related to your program", "Documents liés à la formation"), "file", full=True, required=False, hint=t("Certificates or attestations related to your program: one PDF, or photos.", "Certificats ou attestations liés à la formation : un seul PDF, ou des photos."))}
<p class="full data">{t("PDF or photos, turned into one light PDF. 10 MB per document at most.", "PDF ou photos, réunies en un PDF léger. 10 Mo au maximum par document.")}</p>
<p class="full prep-note">{committee_note()}</p>
</div>
<div class="part full" role="group" aria-labelledby="part-4">
<h3 class="part-title" id="part-4"><span class="n" aria-hidden="true">4</span>{t("Your advisor call", "Votre rendez-vous")}</h3>
<p class="full lp-call-first">{t("Choose a day and a time, then tap “Schedule Event”. An advisor calls you on WhatsApp for 30 minutes.", "Choisissez un jour et une heure, puis touchez « Schedule Event » pour confirmer. Un conseiller vous appelle sur WhatsApp, 30 minutes.")}</p>
{call_box()}
<dl class="facts full" style="margin-top:0">
<div><dt>{t("To pay now", "À payer maintenant")}</dt><dd>{t("Nothing", "Rien")}</dd></div>
<div><dt>{t("After the call", "Après l’échange")}</dt><dd>{t("USD 20, non-refundable, on a secure Stripe page, with the link your advisor sends you. Your application is then submitted to the Admissions Committee.", "20 $ US, non remboursables, sur une page sécurisée Stripe, avec le lien envoyé par votre conseiller. Votre candidature est alors soumise à la commission d’admission.")}</dd></div>
</dl>
{consent(t("The information and documents I send are mine. AmeriBridge University may use them to review my application. I understand the USD 20 application fee is paid after the advisor call, is non-refundable and is not an admission.", "Les informations et documents que j’envoie sont les miens. AmeriBridge University peut les utiliser pour examiner ma candidature. Je comprends que les frais de candidature de 20 $ US se paient après le rendez-vous, sont non remboursables et ne valent pas admission."), "application_consent")}
</div>
<div class="status" role="alert" aria-live="assertive"></div>
{call_note()}
<div class="full"><button class="btn" type="submit">{send_label}</button></div>
<p class="full data">{t("Your documents are used only for your application.", "Vos documents servent uniquement à votre candidature.")} <a href="{url("privacy-policy.html")}">{t("Privacy policy", "Politique de confidentialité")}</a></p>
</form>
<div class="done" id="apply-fallback" tabindex="-1" hidden role="status">
<h3>{t("We have your details.", "Nous avons bien reçu vos informations.")}</h3>
<p>{t("Sending documents online is not available right now. Our team will contact you by e-mail, phone or WhatsApp to complete your application with you. No payment has been taken.", "L’envoi des documents en ligne n’est pas disponible pour le moment. Notre équipe vous contactera par e-mail, téléphone ou WhatsApp pour compléter votre candidature avec vous. Aucun paiement n’a été effectué.")}</p>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{t("Write to us now", "Nous écrire maintenant")}</a></div></div>
</div>'''


def apply_page():
    body = f'''<header class="pagehead"><div class="wrap"><h1>{t("Apply. <em>Start with English.</em>", "Candidatez. <em>Commencez par l’anglais.</em>")}</h1>
<p class="lead">{t("English only, or English then a Master’s or a PhD. One form: your documents and your advisor call.", "Anglais seul, ou anglais puis Master ou PhD. Un seul formulaire : vos documents et votre rendez-vous.")}</p><span class="tail" aria-hidden="true"></span></div></header>
<section class="sec mist" id="register"><div class="wrap apply-solo">
{register_form()}
</div></section>'''
    return page("apply.html",
                t("Apply: Master of Global Public Health or PhD in Health Sciences | AmeriBridge", "Candidater au Master of Global Public Health ou au PhD in Health Sciences | AmeriBridge"),
                t("Apply online to the Master of Global Public Health or the PhD in Health Sciences, then talk with an advisor before paying the USD 20 application fee.",
                  "Candidatez en ligne au Master of Global Public Health ou au PhD in Health Sciences, puis échangez avec un conseiller avant de payer les 20 $ US de frais."),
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
<p class="lead">{t("You can apply to the English preparation alone, or to the preparation followed by the Master of Global Public Health or the PhD in Health Sciences.", "Vous pouvez candidater à la préparation en anglais seule, ou à la préparation suivie du Master of Global Public Health ou du PhD in Health Sciences.")}</p>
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
    """Après l'envoi (sans paiement). Rendez-vous pris dans le formulaire (?call=booked, lu par ab.js) ou calendrier à nouveau proposé."""
    body = f'''<header class="pagehead"><div class="wrap"><h1>{t("Application <em>received.</em>", "Candidature <em>reçue.</em>")}</h1>
<p class="lead" data-booked="yes" hidden>{t("Your advisor call is booked. There is nothing else to do for now.", "Votre rendez-vous est pris. Rien d’autre à faire pour le moment.")}</p>
<p class="lead" data-booked="no">{t("One thing left: choose the time of your advisor call.", "Il reste une chose : choisir l’heure de votre rendez-vous.")}</p>
<div class="actions" data-booked="no"><a class="btn" href="#call" data-call-go>{t("Choose my day and time", "Choisir mon jour et mon heure")}</a></div><span class="tail" aria-hidden="true"></span></div></header>
<section class="sec"><div class="wrap split top-align">
<div class="reveal" id="call"><h2>{t("Your <em>call.</em>", "Votre <em>rendez-vous.</em>")}</h2>
<p class="lead" id="ref-line" hidden>{t("Your reference:", "Votre référence :")} <strong id="ref"></strong></p>
<div data-booked="yes" hidden><p>{t("An advisor calls you on WhatsApp at the time you chose, for 30 minutes, to talk about your project. The call comes from this number:", "Un conseiller vous appelle sur WhatsApp à l’heure choisie, 30 minutes, pour parler de votre projet. L’appel vient de ce numéro :")} <strong style="white-space:nowrap">{PHONE}</strong></p>
<p>{t("The day and time are in your e-mail: check your spam folder too.", "Le jour et l’heure sont dans votre e-mail : regardez aussi vos courriers indésirables.")}</p></div>
<div data-booked="no"><p>{t("A 30-minute WhatsApp voice call, on a Tuesday, Thursday or Saturday, to talk about your project. Choose a day and a time, then tap “Schedule Event”.", "Un appel audio WhatsApp de 30 minutes, un mardi, jeudi ou samedi, pour parler de votre projet. Choisissez un jour et une heure, puis touchez « Schedule Event » pour confirmer.")}</p>
{call_box()}</div></div>
<div class="reveal"><h2>{t("After <em>the call.</em>", "Après <em>l’échange.</em>")}</h2>
<p>{t("You pay the USD 20 application fee, non-refundable, with the link your advisor sends you. Your application then goes to the Admissions Committee. Admission is confirmed by an official letter; paying the fee is not an admission.", "Vous payez les 20 $ US de frais de candidature, non remboursables, avec le lien envoyé par votre conseiller. Votre dossier part alors à la commission d’admission. L’admission est confirmée par une lettre officielle ; payer les frais ne vaut pas admission.")}</p>
<p class="data">{t("Already paid? Your confirmation arrives by e-mail: there is nothing else to do.", "Vous avez déjà payé ? Votre confirmation arrive par e-mail : rien d’autre à faire.")}</p>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{PHONE}</a><a class="btn dark" href="{url("index.html")}">{t("Back to the home page", "Retour à l’accueil")}</a></div></div>
</div></section>'''
    return page("application-received.html", t("Application received | AmeriBridge University", "Candidature reçue | AmeriBridge University"),
                t("Your application to AmeriBridge University is received.", "Votre candidature à AmeriBridge University est reçue."),
                body, "received", preload='<meta name="robots" content="noindex">')
