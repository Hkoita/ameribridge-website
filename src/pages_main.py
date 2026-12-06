"""Accueil et programme d'anglais (anglais et français)."""
from kit import *  # noqa: F401,F403
import kit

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
        dict(title=t("Learn English <em>online.</em>", "Apprenez l’anglais <em>en ligne.</em>"),
             text=t("The AmeriBridge English Program welcomes all levels, from beginner to advanced.",
                    "Le programme d’anglais AmeriBridge accueille tous les niveaux, du débutant à l’avancé."),
             data=t("Next session: January 18, 2027", "Rentrée : 18 janvier 2027"),
             a=(register_url(), t("Apply", "Candidater")),
             b=(url("english-program.html"), t("See the program", "Voir le programme"))),
        dict(title=t("Speak with <em>confidence.</em>", "Parlez avec <em>assurance.</em>"),
             text=t("English for your studies, your work and the conversations that matter.",
                    "L’anglais pour vos études, votre métier et les échanges qui comptent."),
             data=t("Session starts January 18, 2027", "Début de session le 18 janvier 2027"),
             a=(register_url(), t("Apply", "Candidater")),
             b=(wa_url(), t("Ask on WhatsApp", "Écrire sur WhatsApp"))),
        dict(title=t("Study from <em>where you are.</em>", "Étudiez <em>d’où vous êtes.</em>"),
             text=t("An online English program for learners in Africa and around the world.",
                    "Un programme d’anglais en ligne pour les apprenants d’Afrique et d’ailleurs."),
             data=t("Online · January 2027", "En ligne · janvier 2027"),
             a=(register_url(), t("Apply", "Candidater")),
             b=(url("english-program.html", "steps"), t("How applying works", "Comment candidater"))),
        dict(title=t("An American <em>online</em> university.", "Une université américaine <em>en ligne.</em>"),
             text=t("English opens first. Degree programs in health sciences are coming.",
                    "L’anglais ouvre en premier. Les diplômes en sciences de la santé arrivent."),
             data="Wilmington, Delaware",
             a=(url("about.html"), t("Discover AmeriBridge", "Découvrir AmeriBridge")),
             b=(url("programs.html", "coming"), t("Upcoming programs", "Programmes à venir"))),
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
    return [
        (t("Apply online", "Candidatez en ligne"), t("One form on this website: your details, your ID, your latest diploma if you have one, then the USD 20 application fee on a secure page.", "Un seul formulaire sur ce site : vos informations, votre pièce d’identité, votre dernier diplôme si vous en avez un, puis les frais de candidature (20 $ US) sur une page sécurisée.")),
        (t("Get your confirmation", "Recevez votre confirmation"), t("Once your documents and payment are in, you receive an automatic e-mail with your reference.", "Dès que vos documents et votre paiement sont reçus, vous recevez un e-mail automatique avec votre référence.")),
        (t("We contact you", "Nous vous contactons"), t("Our team reviews your application and writes or calls you by e-mail, phone or WhatsApp.", "Notre équipe examine votre candidature et vous écrit ou vous appelle : e-mail, téléphone ou WhatsApp.")),
        (t("Find your level", "Trouvez votre niveau"), t("A short placement check may be used to place you in the right group.", "Un court test de niveau peut servir à vous placer dans le bon groupe.")),
        (t("Get your admission and start", "Admission, puis rentrée"), t("Tuition and its payment terms are given to you before you pay any tuition. The session starts January 18, 2027.", "Le tarif et ses modalités vous sont communiqués avant tout paiement de la formation. La session commence le 18 janvier 2027.")),
    ]


def route():
    items = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in steps())
    return f'<ol class="route"><span class="fill" aria-hidden="true"></span>{items}</ol>'


def steps_section(anchor="steps"):
    return f'''<section class="sec navy" id="{anchor}"><div class="wrap split top-align">
<div class="sticky"><h2>{t("Five steps to <em>your first class.</em>", "Cinq étapes jusqu’à <em>votre premier cours.</em>")}</h2>
<p class="lead">{t("Apply here in one go: form, documents and application fee. Our team guides you through the rest.", "Candidatez ici en une fois : formulaire, documents et frais de candidature. Notre équipe vous guide pour la suite.")}</p>
<div class="actions"><a class="btn" href="{register_url()}">{t("Apply", "Candidater")}</a><a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}{t("Ask a question", "Poser une question")}</a></div></div>
{route()}
</div></section>'''


def faq_items():
    return [
        (t("When does the English Program start?", "Quand commence le programme d’anglais ?"),
         t("The next session starts January 18, 2027.", "La prochaine session commence le 18 janvier 2027.")),
        (t("What level do I need?", "Quel niveau faut-il ?"),
         t("All levels are welcome, from beginner to advanced. A short placement check may be used to choose your group.", "Tous les niveaux sont accueillis, du débutant à l’avancé. Un court test peut servir à choisir votre groupe.")),
        (t("Is it online?", "La formation est-elle en ligne ?"),
         t("Yes, this is an online program. The two advanced courses are listed as 80% online: ask us how the remaining part is organized before you apply.", "Oui, c’est un programme en ligne. Les deux cours avancés sont annoncés à 80 % en ligne : demandez-nous comment le reste est organisé avant de candidater.")),
        (t("How much does it cost?", "Combien ça coûte ?"),
         t("The application fee is USD 20 and is non-refundable. Tuition is not published yet: you receive it before you pay it.", "Les frais de candidature sont de 20 $ US, non remboursables. Le tarif de la formation n’est pas encore publié : il vous est communiqué avant que vous le payiez.")),
        (t("How do I apply?", "Comment candidater ?"),
         t("Fill in the application form on this page, add a photo or scan of your ID and, if you have one, your latest diploma, then pay the USD 20 application fee on a secure Stripe page. It is one continuous process. You then receive an automatic e-mail confirming your application.", "Remplissez le formulaire de candidature sur cette page, ajoutez une photo ou un scan de votre pièce d’identité et, si vous en avez un, de votre dernier diplôme, puis payez les frais de candidature (20 $ US) sur une page sécurisée Stripe. C’est un seul parcours. Vous recevez ensuite un e-mail automatique qui confirme votre candidature.")),
        (t("Can I pay on this website?", "Puis-je payer sur ce site ?"),
         t("You can pay the application fee only: USD 20, non-refundable, on a secure Stripe page. Tuition is not paid on this website.", "Vous pouvez y payer uniquement les frais de candidature : 20 $ US, non remboursables, sur une page sécurisée Stripe. La formation ne se paie pas sur ce site.")),
        (t("Is applying the same as admission?", "Candidater, est-ce être admis ?"),
         t("No. Your application is reviewed first. Admission comes after that review.", "Non. Votre candidature est d’abord examinée. L’admission vient après cet examen.")),
        (t("Are the degree programs open?", "Les diplômes sont-ils ouverts ?"),
         t("Not yet. Master’s programs, the PhD and the other courses are announced but closed to enrollment.", "Pas encore. Les masters, le doctorat et les autres cours sont annoncés mais fermés aux inscriptions.")),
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
<div class="text"><h2>{t("Start English on <em>January 18.</em>", "Commencez l’anglais le <em>18 janvier.</em>")}</h2>
<p class="lead">{t("Apply now. Our team reviews your application and contacts you.", "Candidatez maintenant. Notre équipe examine votre candidature et vous contacte.")}</p>
<div class="actions"><a class="btn" href="{register_url()}">{t("Apply", "Candidater")}</a><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{PHONE}</a></div></div>
{person}</div></section>'''


def courses():
    detail = t("Course details", "Détail du cours (en anglais)")
    facts = t("12 weeks · 80% online · 3 credits · general and medical vocabulary",
              "12 semaines · 80 % en ligne · 3 crédits · vocabulaire général et médical")
    return f'''<ul class="rows">
<li><h3>{t("Beginner and intermediate", "Débutant et intermédiaire")}</h3><p>{t("Groups are formed by level. Our team shares the format and schedule after you apply.", "Les groupes sont formés par niveau. Notre équipe vous communique le format et les horaires après votre candidature.")}</p><a class="more" href="{register_url()}">{t("Apply", "Candidater")}<i></i></a></li>
<li><h3>Advanced English 2</h3><p>{t("Fluency, accuracy and confidence for study and work.", "Aisance, précision et assurance pour les études et le travail.")}<br><span class="data">{facts}</span></p><a class="more" href="/advanced-english-2.html">{detail}<i></i></a></li>
<li><h3>Advanced English 3</h3><p>{t("Argument, academic writing and professional communication.", "Argumentation, écriture académique et communication professionnelle.")}<br><span class="data">{facts}</span></p><a class="more" href="/advanced-english-3.html">{detail}<i></i></a></li>
</ul>'''


def home():
    learner = layered("learner", t("A smiling learner holding a phone and notebooks", "Une apprenante souriante avec son téléphone et ses cahiers"),
                      ((-60, 700), 0, [("L", 900), ("A", -90), ("L", 760)]))
    body = hero() + f'''
<section class="sec academics navy" id="programs"><div class="wrap">
<div class="academics-head reveal"><h2>{t("Four academic <em>paths.</em>", "Quatre voies <em>académiques.</em>")}</h2>
<p class="lead">{t("AmeriBridge is a private American online university with an international vocation, focused on health sciences, research and professional development. English opens first; the academic programs follow.", "AmeriBridge est une université américaine privée, en ligne, à vocation internationale, tournée vers les sciences de la santé, la recherche et le développement professionnel. L’anglais ouvre en premier ; les programmes académiques suivent.")}</p></div>
{category_grid()}
</div></section>

<section class="sec" id="english"><div class="wrap split">
<div class="reveal"><h2>{t("The English Program is <em>open for applications.</em>", "Le programme d’anglais est <em>ouvert aux candidatures.</em>")}</h2>
<p class="lead">{t("Build the English you need to study, work and speak with the world, whatever your starting point.", "Construisez l’anglais dont vous avez besoin pour étudier, travailler et parler au monde, quel que soit votre point de départ.")}</p>
<dl class="facts">
<div><dt>{t("Next session", "Rentrée")}</dt><dd>{t("January 18, 2027", "18 janvier 2027")}</dd></div>
<div><dt>{t("Levels", "Niveaux")}</dt><dd>{t("All levels, beginner to advanced", "Tous niveaux, du débutant à l’avancé")}</dd></div>
<div><dt>{t("Format", "Format")}</dt><dd>{t("Online program", "Programme en ligne")}</dd></div>
<div><dt>{t("Application fee", "Candidature")}</dt><dd>{t("USD 20, non-refundable", "20 $ US, non remboursables")}</dd></div>
<div><dt>{t("Tuition", "Tarif")}</dt><dd>{t("Given to you before you pay it", "Communiqué avant que vous le payiez")}</dd></div>
</dl>
<div class="actions"><a class="btn dark" href="{url("english-program.html")}">{t("See the program", "Voir le programme")}</a><a class="btn" href="{register_url()}">{t("Apply", "Candidater")}</a></div></div>
{learner}
</div></section>

<section class="sec mist"><div class="wrap">
<h2 class="reveal">{t("Find <em>your level.</em>", "Trouvez <em>votre niveau.</em>")}</h2>
<div class="reveal">{courses()}</div></div></section>

{steps_section()}

<section class="sec white"><div class="wrap split">
{photo("night", (640, 1080), t("A man studying on a laptop at night with headphones", "Un homme qui étudie la nuit, casque sur les oreilles, devant son ordinateur"), "r45 turn")}
<div class="reveal"><h2>{t("A university built <em>online</em> from the start.", "Une université pensée <em>en ligne</em> dès le départ.")}</h2>
<p class="lead">{t("AmeriBridge is a private American online university in its launch phase. It was created with a simple idea: higher education should not be limited by geography.", "AmeriBridge est une université américaine privée, en ligne, en phase de lancement. Elle est née d’une idée simple : l’enseignement supérieur ne doit pas être limité par la géographie.")}</p>
<p>{t("The name says it: a bridge between American education and international learners, with a focus on health sciences, research and professional development.", "Son nom le dit : un pont entre l’enseignement américain et les apprenants internationaux, tourné vers les sciences de la santé, la recherche et l’évolution professionnelle.")}</p>
<a class="more" href="{url("about.html")}">{t("About AmeriBridge", "À propos d’AmeriBridge")}<i></i></a></div>
</div>
<div class="wrap"><ul class="pillars reveal">
<li><h3>{t("Keep your life", "Gardez votre vie")}</h3><p>{t("Study online without relocating or pausing your career.", "Étudiez en ligne sans déménager ni interrompre votre carrière.")}</p></li>
<li><h3>{t("English first", "L’anglais d’abord")}</h3><p>{t("The language that opens study and research is where we begin.", "La langue qui ouvre les études et la recherche : c’est par elle que nous commençons.")}</p></li>
<li><h3>{t("People answer you", "Des personnes vous répondent")}</h3><p>{t("A question? Our team replies by WhatsApp, phone or e-mail.", "Une question ? Notre équipe répond sur WhatsApp, par téléphone ou par e-mail.")}</p></li>
</ul></div></section>

<section class="band">{img("bridge", (800, 1600, 2400), "100vw", t("A long bridge crossing deep blue water, seen from above", "Un long pont franchissant une eau bleu profond, vu du ciel"))}
<div class="wrap"><h2>{t("One bridge between <em>where you are</em> and where you want to go.", "Un pont entre <em>là où vous êtes</em> et là où vous voulez aller.")}</h2></div></section>

<section class="sec mist"><div class="wrap split top-align">
<div class="reveal"><h2>{t("Why we are <em>building it.</em>", "Pourquoi nous <em>la construisons.</em>")}</h2></div>
<div class="reveal"><p class="statement">{t("To provide accessible, flexible and high-quality online higher education that prepares students and professionals to solve real-world health, research and development challenges.", "Offrir un enseignement supérieur en ligne accessible, flexible et de qualité, qui prépare étudiants et professionnels à relever des défis réels de santé, de recherche et de développement.")}</p>
<p class="data">{t("Our mission", "Notre mission")}</p>
<p>{t("Our vision: to become a trusted online university connecting American-style education with international learners.", "Notre vision : devenir une université en ligne de confiance, qui relie un enseignement à l’américaine aux apprenants du monde entier.")}</p></div>
</div></section>

{faq_section()}
{final_cta()}'''
    return page("index.html",
                t("AmeriBridge University | Learn English online — January 18, 2027", "AmeriBridge University | Apprendre l’anglais en ligne — 18 janvier 2027"),
                t("AmeriBridge English Program: online, all levels, next session January 18, 2027. Apply online or write to us on WhatsApp.",
                  "Programme d’anglais AmeriBridge : en ligne, tous niveaux, rentrée le 18 janvier 2027. Candidatez en ligne ou écrivez-nous sur WhatsApp."),
                body, "home",
                '\n<link rel="preload" as="image" imagesrcset="/assets/img/hero-1-d-1600.webp 1600w, /assets/img/hero-1-d-2400.webp 2400w" imagesizes="100vw" media="(min-width: 900px) and (min-aspect-ratio: 1/1)" fetchpriority="high">'
                '\n<link rel="preload" as="image" imagesrcset="/assets/img/hero-1-m-720.webp 720w, /assets/img/hero-1-m-1080.webp 1080w" imagesizes="100vw" media="(max-width: 899px), (max-aspect-ratio: 1/1)" fetchpriority="high">')


def register_form():
    levels = [("Beginner", t("Beginner", "Débutant")), ("Elementary", t("Elementary", "Élémentaire")),
              ("Intermediate", t("Intermediate", "Intermédiaire")), ("Upper Intermediate", t("Upper intermediate", "Intermédiaire avancé")),
              ("Advanced", t("Advanced", "Avancé")), ("Not sure", t("I am not sure", "Je ne sais pas"))]
    goals = [("General English", t("General English", "Anglais général")), ("Academic English", t("Academic English", "Anglais académique")),
             ("Professional English", t("Professional English", "Anglais professionnel")),
             ("Improve speaking confidence", t("Speak with more confidence", "Parler avec plus d’assurance")),
             ("Prepare for university studies", t("Prepare for university", "Préparer des études universitaires")), ("Other", t("Other", "Autre"))]
    send_label = t("<span>Send my application and pay <span class='nowrap'>(USD 20)</span></span>", "<span>Envoyer mon dossier et payer <span class='nowrap'>(20 $ US)</span></span>")
    docs_hint = t("A clear photo or scan. JPG, PNG or PDF, up to 3 MB.", "Une photo ou un scan lisible. JPG, PNG ou PDF, 3 Mo maximum.")
    return f'''<div class="formbox">
<form class="form apply" action="/api/apply" method="POST" enctype="multipart/form-data" data-form="apply" data-fallback="{FORM_URL}">
{hidden([("language", kit.LANG), ("source", "")])}
{HONEYPOT}
<div class="status top" role="alert" aria-live="assertive"></div>
<div class="part full" role="group" aria-labelledby="part-1">
<h3 class="part-title" id="part-1"><span class="n" aria-hidden="true">1</span>{t("About you", "Vous")}</h3>
{field("full_name", t("Full name", "Nom complet"), extra='autocomplete="name"')}
{field("email", t("E-mail address", "Adresse e-mail"), "email", extra='autocomplete="email" inputmode="email"', hint=t("Your confirmation is sent here.", "Votre confirmation est envoyée à cette adresse."))}
{field("phone", t("WhatsApp number", "Numéro WhatsApp"), "tel", extra='autocomplete="tel" inputmode="tel"', hint=t("With your country code.", "Avec l’indicatif du pays."))}
{field("country", t("Country of residence", "Pays de résidence"), extra='autocomplete="country-name"')}
{field("english_level", t("Your English today", "Votre anglais aujourd’hui"), "select", options=levels)}
{field("learning_goal", t("Main goal", "Objectif principal"), "select", required=False, options=goals)}
{field("motivation", t("Anything you want to tell us", "Un mot pour nous"), "textarea", required=False, full=True)}
</div>
<div class="part full" role="group" aria-labelledby="part-2">
<h3 class="part-title" id="part-2"><span class="n" aria-hidden="true">2</span>{t("Your documents", "Vos documents")}</h3>
{field("id_document", t("Your ID document", "Votre pièce d’identité"), "file", full=True, hint=docs_hint)}
{field("diploma", t("Your latest diploma", "Votre dernier diplôme"), "file", required=False, full=True, hint=docs_hint + " " + t("Leave empty if you do not have one yet.", "Laissez vide si vous n’en avez pas encore."))}
</div>
<div class="part full" role="group" aria-labelledby="part-3">
<h3 class="part-title" id="part-3"><span class="n" aria-hidden="true">3</span>{t("Application fee", "Frais de candidature")}</h3>
<dl class="facts full" style="margin-top:0">
<div><dt>{t("Amount", "Montant")}</dt><dd>{t("USD 20, non-refundable", "20 $ US, non remboursables")}</dd></div>
<div><dt>{t("How", "Comment")}</dt><dd>{t("When you send this form, your documents reach our team and you go to a secure Stripe page to pay. Card details are entered there, not on this website.", "Quand vous envoyez ce formulaire, vos documents parviennent à notre équipe et vous passez sur une page sécurisée Stripe pour payer. Les données de carte y sont saisies, pas sur ce site.")}</dd></div>
<div><dt>{t("Then", "Ensuite")}</dt><dd>{t("Once the payment goes through, you receive an automatic e-mail confirming your application, with your reference.", "Dès que le paiement est effectué, vous recevez un e-mail automatique qui confirme votre candidature, avec votre référence.")}</dd></div>
</dl>
{consent(t("The information and documents I send are mine. AmeriBridge University may use them to review my application. I understand the USD 20 application fee is non-refundable and is not an admission.", "Les informations et documents que j’envoie sont les miens. AmeriBridge University peut les utiliser pour examiner ma candidature. Je comprends que les frais de candidature de 20 $ US sont non remboursables et ne valent pas admission."), "application_consent")}
</div>
<div class="status" role="alert" aria-live="assertive"></div>
<div class="full"><button class="btn" type="submit">{send_label}</button></div>
<p class="full data">{t("Your documents are used only for your application.", "Vos documents servent uniquement à votre candidature.")} <a href="/privacy-policy.html">{t("Privacy policy", "Politique de confidentialité (en anglais)")}</a></p>
</form>
<div class="done" id="apply-fallback" tabindex="-1" hidden role="status">
<h3>{t("We have your details.", "Nous avons bien reçu vos informations.")}</h3>
<p>{t("Sending documents and paying online is not available right now. Our team will contact you by e-mail, phone or WhatsApp to complete your application with you. No payment has been taken.", "L’envoi des documents et le paiement en ligne ne sont pas disponibles pour le moment. Notre équipe vous contactera par e-mail, téléphone ou WhatsApp pour compléter votre candidature avec vous. Aucun paiement n’a été effectué.")}</p>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{t("Write to us now", "Nous écrire maintenant")}</a></div></div>
</div>'''


def english_program():
    head_photo = layered("smile", t("A smiling woman with glasses using her phone", "Une femme à lunettes souriante, son téléphone en main"),
                         ((-60, 790), 0, [("L", 760), ("A", -90), ("L", 800)]))
    head_photo = head_photo.replace(' loading="lazy"', '')
    goals = [
        (t("Speak", "Parler"), t("Take part in conversations and present your ideas with more confidence.", "Participer aux échanges et présenter vos idées avec plus d’assurance.")),
        (t("Understand", "Comprendre"), t("Follow spoken English in classes, meetings and media.", "Suivre l’anglais parlé en cours, en réunion et dans les médias.")),
        (t("Read and write", "Lire et écrire"), t("Work with texts and write clearly for study and work.", "Travailler des textes et écrire clairement pour les études et le travail.")),
    ]
    pillars = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in goals)
    body = f'''<header class="pagehead with-photo"><div class="wrap split">
<div class="text"><h1>{t("Learn English online. <em>Start January 18.</em>", "Apprenez l’anglais en ligne. <em>Rentrée le 18 janvier.</em>")}</h1>
<p class="lead">{t("The AmeriBridge English Language Program welcomes all levels. Apply now: you send your documents and pay the application fee in one go.", "Le programme de langue anglaise AmeriBridge accueille tous les niveaux. Candidatez maintenant : vous envoyez vos documents et réglez les frais de candidature en une fois.")}</p>
<div class="actions"><a class="btn" href="#register">{t("Apply", "Candidater")}</a><a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}WhatsApp</a></div></div>
{head_photo}</div></header>

<section class="sec"><div class="wrap split top-align">
<div class="reveal"><h2>{t("The essentials", "L’essentiel")}</h2>
<p class="lead">{t("For students, graduates and working people who want English that serves their plans.", "Pour les étudiants, diplômés et actifs qui veulent un anglais au service de leurs projets.")}</p>
<p>{t("The two advanced courses also build medical vocabulary, for health staff, researchers and administrators.", "Les deux cours avancés développent aussi le vocabulaire médical, pour les soignants, chercheurs et administrateurs.")}</p></div>
<dl class="facts reveal" style="margin-top:0">
<div><dt>{t("What", "Formation")}</dt><dd>{t("English Language Program", "Programme de langue anglaise")}</dd></div>
<div><dt>{t("Starts", "Rentrée")}</dt><dd>{t("January 18, 2027", "18 janvier 2027")}</dd></div>
<div><dt>{t("Levels", "Niveaux")}</dt><dd>{t("All levels, beginner to advanced", "Tous niveaux, du débutant à l’avancé")}</dd></div>
<div><dt>{t("Format", "Format")}</dt><dd>{t("Online program", "Programme en ligne")}</dd></div>
<div><dt>{t("Application fee", "Candidature")}</dt><dd>{t("USD 20, non-refundable", "20 $ US, non remboursables")}</dd></div>
<div><dt>{t("Tuition", "Tarif")}</dt><dd>{t("Not published yet; given to you before you pay it", "Pas encore publié ; communiqué avant que vous le payiez")}</dd></div>
</dl></div></section>

<section class="sec mist"><div class="wrap">
<div class="split"><div class="reveal"><h2>{t("What you will <em>work on.</em>", "Ce que vous allez <em>travailler.</em>")}</h2>
<p class="lead">{t("Practice built around real situations: guided activities, speaking exercises, reading and writing, with instructor feedback.", "Une pratique tournée vers des situations réelles : activités guidées, expression orale, lecture et écriture, avec les retours de l’enseignant.")}</p></div>
{photo("speaker", (800, 1600), t("A woman presenting with confidence in front of a whiteboard", "Une femme qui présente avec assurance devant un tableau"))}</div>
<ul class="pillars reveal">{pillars}</ul></div></section>

<section class="sec"><div class="wrap"><h2 class="reveal">{t("Choose your <em>level.</em>", "Choisissez votre <em>niveau.</em>")}</h2>
<div class="reveal">{courses()}</div></div></section>

{steps_section()}

<section class="sec mist" id="register"><div class="wrap split top-align">
<div><h2>{t("Apply <em>for January.</em>", "Candidatez <em>pour janvier.</em>")}</h2>
<p class="lead">{t("One form, your ID, one payment. No separate steps.", "Un formulaire, votre pièce d’identité, un paiement. Sans étapes séparées.")}</p>
<ul class="marks"><li>{t("Your details", "Vos informations")}</li><li>{t("Your ID document, and your latest diploma if you have one", "Votre pièce d’identité, et votre dernier diplôme si vous en avez un")}</li><li>{t("The USD 20 application fee, on a secure Stripe page", "Les frais de candidature de 20 $ US, sur une page sécurisée Stripe")}</li><li>{t("An automatic e-mail confirming your application", "Un e-mail automatique qui confirme votre candidature")}</li></ul>
<p>{t("Prefer to talk first?", "Vous préférez d’abord échanger ?")} <a href="{wa_url()}" rel="noopener">WhatsApp {PHONE}</a></p></div>
{register_form()}
</div></section>

{faq_section()}'''
    return page("english-program.html",
                t("English Language Program — online, all levels, January 18, 2027 | AmeriBridge", "Programme d’anglais en ligne, tous niveaux — 18 janvier 2027 | AmeriBridge"),
                t("Learn English online with AmeriBridge University. All levels. Session starts January 18, 2027. Apply now.",
                  "Apprenez l’anglais en ligne avec AmeriBridge University. Tous niveaux. Rentrée le 18 janvier 2027. Candidatez maintenant."),
                body, "english-program")


def application_received():
    """Page où Stripe ramène le candidat une fois le paiement effectué."""
    body = f'''<header class="pagehead"><div class="wrap"><h1>{t("Application <em>received.</em>", "Dossier <em>reçu.</em>")}</h1>
<p class="lead">{t("Thank you for applying to the AmeriBridge English Program.", "Merci d’avoir candidaté au programme d’anglais AmeriBridge.")}</p><span class="tail" aria-hidden="true"></span></div></header>
<section class="sec"><div class="wrap split top-align">
<div class="reveal"><h2>{t("Your <em>confirmation.</em>", "Votre <em>confirmation.</em>")}</h2>
<p class="lead" id="ref-line" hidden>{t("Your reference:", "Votre référence :")} <strong id="ref"></strong></p>
<p>{t("You receive an automatic e-mail confirming your application. If you do not see it, check your spam folder, then write to us with your reference.", "Vous recevez un e-mail automatique qui confirme votre candidature. Si vous ne le voyez pas, regardez dans vos courriers indésirables, puis écrivez-nous en indiquant votre référence.")}</p></div>
<div class="reveal"><h2>{t("What happens <em>next.</em>", "La <em>suite.</em>")}</h2>
<p>{t("Our team reviews your application and contacts you by e-mail, phone or WhatsApp. Tuition and its payment terms are given to you before you pay any tuition. The application fee is non-refundable and is not an admission.", "Notre équipe examine votre candidature et vous contacte par e-mail, téléphone ou WhatsApp. Le tarif de la formation et ses modalités vous sont communiqués avant tout paiement de la formation. Les frais de candidature sont non remboursables et ne valent pas admission.")}</p>
<div class="actions"><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{PHONE}</a><a class="btn dark" href="{url("index.html")}">{t("Back to the home page", "Retour à l’accueil")}</a></div></div>
</div></section>'''
    return page("application-received.html", t("Application received | AmeriBridge University", "Dossier reçu | AmeriBridge University"),
                t("Your application to the AmeriBridge English Program has been received.", "Votre candidature au programme d’anglais AmeriBridge a été reçue."),
                body, "application", preload='<meta name="robots" content="noindex">')
