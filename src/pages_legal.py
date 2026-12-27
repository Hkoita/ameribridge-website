"""Pages légales, en anglais et en français.

Elles ne disent que deux choses : ce que prévoient les documents officiels
(admission, frais, remboursements) et ce que le site fait réellement
(candidature, e-mails, stockage dans le navigateur, mesure).
"""
import html

import kit
from kit import EMAIL, t, url, wa_url, wa_icon
from pages_inner import TUITION, pagehead, prose
from pages_landing import PIXEL_ID, GA4_ID

NAMES = {
    "admission-policy.html": ("Admission policy", "Politique d’admission"),
    "application-terms.html": ("Application terms", "Conditions de candidature"),
    "payment-refunds.html": ("Payment and refunds", "Paiement et remboursements"),
    "privacy-policy.html": ("Privacy policy", "Politique de confidentialité"),
    "cookie-policy.html": ("Cookie policy", "Politique des cookies"),
    "terms.html": ("Terms of use", "Conditions d’utilisation"),
}


def section(title, *blocks):
    """Une rubrique : les chaînes sont des paragraphes, les listes des puces."""
    out = []
    for block in blocks:
        if isinstance(block, list):
            out += [("li", item) for item in block]
        else:
            out.append(("p", block))
    return {"title": title, "blocks": out}


def related(current):
    items = "".join(f'<li><a href="{url(name)}">{t(*label)}</a></li>'
                    for name, label in NAMES.items() if name != current)
    return (f'<nav class="legal-more" aria-label="{t("Related policies", "Autres politiques")}">'
            f'<h2>{t("Also read", "À lire aussi")}</h2><ul>{items}</ul>'
            f'<p><a class="btn wa" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}'
            f'{t("Ask a question", "Poser une question")}</a></p></nav>')


def document(name, title, lead, sections, description, extra="", tail=()):
    updated = t("Last updated: December 2026", "Dernière mise à jour : décembre 2026")
    body = pagehead(title, lead)
    body += (f'<section class="sec"><div class="wrap"><div class="prose"><p class="data">{updated}</p>'
             f'{prose(sections)}{extra}{prose(list(tail))}{related(name)}</div></div></section>')
    head = t(*NAMES[name])
    # Atteintes depuis la campagne : hors des moteurs de recherche tant qu'elle n'est pas publique.
    return kit.page(name, f"{head} | AmeriBridge University", description, body, "legal", robots="noindex, follow")


def contact_line():
    return t(f"AmeriBridge University, 1201 North Market Street, Suite 111-P25, Wilmington, DE 19801, United States. E-mail: {EMAIL}. WhatsApp: {kit.PHONE}.",
             f"AmeriBridge University, 1201 North Market Street, Suite 111-P25, Wilmington, DE 19801, États-Unis. E-mail : {EMAIL}. WhatsApp : {kit.PHONE}.")


# ---------------------------------------------------------------- admission
def admission():
    sections = [
        section(t("Programs concerned", "Programmes concernés"),
                [t("Master of Global Public Health, online, 36 credit hours.", "Master of Global Public Health, en ligne, 36 crédits."),
                 t("PhD in Health Sciences, online.", "PhD in Health Sciences, en ligne.")],
                t("The path begins with English preparation on January 18, 2027. Both programs begin on June 18, 2027.",
                  "Le parcours commence par la préparation en anglais le 18 janvier 2027. Les deux programmes commencent le 18 juin 2027.")),
        section(t("Conditions for all applicants", "Conditions communes"),
                [t("You are at least 18 years old at the time of registration.", "Vous avez au moins 18 ans au moment de l’inscription."),
                 t("Your academic documents come from officially recognized institutions.", "Vos documents académiques viennent d’établissements officiellement reconnus."),
                 t("Degree certificates and transcripts are in English, or translated for the Admissions Committee.", "Les diplômes et relevés sont en anglais, ou traduits pour le comité d’admission."),
                 t("You provide evidence of your English proficiency.", "Vous apportez une preuve de votre niveau d’anglais."),
                 t("You complete the online application and the interview.", "Vous remplissez la candidature en ligne et passez l’entretien.")]),
        section("Master of Global Public Health",
                [t("A previous degree certificate and official transcripts.", "Un diplôme antérieur et les relevés de notes officiels.")]),
        section("PhD in Health Sciences",
                t("Applicants are generally expected to hold a master’s degree in a health-related discipline.", "Les candidats détiennent en principe un master dans une discipline de santé."),
                t("You also provide official transcripts from an accredited college or university and a research project proposal approved by the doctoral supervisor.",
                  "Vous fournissez aussi les relevés officiels d’une université ou d’un établissement accrédité et un projet de recherche approuvé par le directeur de thèse."),
                t("Exceptional applicants who do not meet every prerequisite may be provisionally accepted and invited to complete the required courses before beginning doctoral study.",
                  "Des profils exceptionnels qui ne remplissent pas tous les prérequis peuvent être admis à titre provisoire et invités à suivre les cours requis avant de commencer le doctorat.")),
        section(t("Your documents", "Vos pièces"),
                t("Sent online with your application:", "Envoyées en ligne avec la candidature :"),
                [t("CV, diplomas and transcripts;", "CV, diplômes et relevés de notes ;"),
                 t("motivation letter;", "lettre de motivation ;"),
                 t("for the PhD, a summary of your research project.", "pour le PhD, un résumé du projet de recherche.")],
                t("Also needed for a complete file, and requested as your file is reviewed:", "Nécessaires aussi au dossier complet, et demandées pendant son examen :"),
                [t("a copy of your ID or passport;", "une copie de la pièce d’identité ou du passeport ;"),
                 t("two professional or academic recommendation letters;", "deux lettres de recommandation, professionnelles ou académiques ;"),
                 t("the financial declaration form;", "le formulaire de déclaration financière ;"),
                 t("proof of English proficiency and, if needed, translations;", "la preuve du niveau d’anglais et, au besoin, les traductions ;"),
                 t("for the PhD, the research project proposal approved by the doctoral supervisor.", "pour le PhD, le projet de recherche approuvé par le directeur de thèse.")]),
        section(t("Interview and decision", "Entretien et décision"),
                [t("Once your application and required documents are received, the Director of Admissions e-mails you within 5 business days to schedule a Zoom interview.",
                   "Une fois la candidature et les pièces requises reçues, le directeur des admissions vous écrit sous 5 jours ouvrés pour fixer un entretien sur Zoom."),
                 t("The interview usually lasts 30 to 45 minutes, with the Director of Admissions and two other faculty or staff members.",
                   "L’entretien dure en général de 30 à 45 minutes, avec le directeur des admissions et deux autres membres de l’équipe ou du corps enseignant."),
                 t("The decision may take up to 3 weeks, depending on the number of candidates. You are told by e-mail.",
                   "La décision peut prendre jusqu’à 3 semaines selon le nombre de candidats. Elle vous est communiquée par e-mail."),
                 t("The outcome is either full admission or denied admission.", "Le résultat est une admission complète ou un refus.")]),
        section(t("Honest information", "Sincérité des informations"),
                t("Do not leave out relevant information, make false statements or provide false information at any stage, including after an offer. AmeriBridge University may then reject or withdraw the application.",
                  "N’omettez aucune information utile et ne fournissez aucune fausse déclaration ou information, à aucune étape, même après une offre. AmeriBridge University peut alors rejeter ou retirer la candidature.")),
        section(t("What an application does not guarantee", "Ce qu’une candidature ne garantit pas"),
                t("Applying, paying the application fee or following the English preparation does not guarantee admission. Only the Admissions Committee decides.",
                  "Candidater, payer les frais de candidature ou suivre la préparation en anglais ne garantit pas l’admission. Seul le comité d’admission décide."),
                t("Admission is not a promise of a job, a visa or the recognition of a degree. If you need your degree to be recognized by an employer, a professional body or a public authority, check with them before you apply.",
                  "Une admission ne promet ni emploi, ni visa, ni reconnaissance du diplôme. Si votre diplôme doit être reconnu par un employeur, un ordre professionnel ou une autorité publique, vérifiez auprès d’eux avant de candidater.")),
    ]
    return document("admission-policy.html", t("Admission <em>policy.</em>", "Politique <em>d’admission.</em>"),
                    t("Who can apply to the Master of Global Public Health and the PhD in Health Sciences, what to send and how the decision is made.",
                      "Qui peut candidater au Master of Global Public Health et au PhD in Health Sciences, quelles pièces envoyer et comment la décision est prise."),
                    sections,
                    t("Admission conditions, documents, interview and decision for the AmeriBridge Master of Global Public Health and PhD in Health Sciences.",
                      "Conditions d’admission, pièces, entretien et décision pour le Master et le PhD d’AmeriBridge University."))


# ---------------------------------------------------------------- candidature
def application():
    sections = [
        section(t("Your application", "Votre candidature"),
                [t("You apply to one program at a time: the Master of Global Public Health or the PhD in Health Sciences.",
                   "Vous candidatez à un programme à la fois : le Master of Global Public Health ou le PhD in Health Sciences."),
                 t("The information must be accurate and the documents must be yours.", "Les informations doivent être exactes et les documents doivent être les vôtres."),
                 t("Files: PDF, or photos (turned into a PDF on your device), 10 MB per document.", "Fichiers : PDF, ou photos (réunies en PDF sur votre appareil), 10 Mo par document.")]),
        section(t("Send, talk, then pay", "Envoyer, échanger, puis payer"),
                t("When you send your application, the admissions team receives your details and documents. You choose the time of your call with an advisor in the form; if you did not, the e-mail you receive contains the booking link. Nothing is paid at this stage. After the call, the advisor sends you a payment link for the USD 20 application fee: your application is submitted to the Admissions Committee once this fee is paid.",
                  "Quand vous envoyez votre candidature, l’équipe des admissions reçoit vos informations et vos pièces. Vous choisissez l’heure de votre rendez-vous avec un conseiller dans le formulaire ; sinon, l’e-mail que vous recevez contient le lien pour le prendre. Rien ne se paie à ce stade. Après l’échange, le conseiller vous envoie un lien de paiement pour les 20 $ US de frais de candidature : la candidature est soumise à la commission d’admission une fois ces frais payés."),
                [t("The fee is non-refundable. It is not an admission and not part of tuition.", "Ces frais ne sont pas remboursables. Ce n’est ni une admission ni une partie de la scolarité."),
                 t("The payment counts once Stripe has confirmed it to us. You then receive a confirmation e-mail with your reference: keep it.",
                   "Le paiement compte une fois confirmé par Stripe. Vous recevez alors un e-mail de confirmation avec votre référence : conservez-le."),
                 t("The payment page is designed not to charge you twice for the same program and e-mail address. If you think you paid twice, write to us with your reference.",
                   "La page de paiement est conçue pour ne pas vous débiter deux fois pour le même programme et la même adresse. Si vous pensez avoir payé deux fois, écrivez-nous avec votre référence.")]),
        section(t("E-mails you receive", "Les e-mails que vous recevez"),
                t("When you apply online, we may send you:", "Quand vous candidatez en ligne, nous pouvons vous envoyer :"),
                [t("an e-mail with your reference, and the booking link if your advisor call is not booked yet, when your application is received;", "un e-mail avec votre référence, et le lien pour prendre rendez-vous si ce n’est pas déjà fait, à la réception de votre candidature ;"),
                 t("one reminder if a payment page you opened expires without payment;", "un seul rappel si une page de paiement que vous avez ouverte expire sans paiement ;"),
                 t("a message if a payment does not go through;", "un message si un paiement échoue ;"),
                 t("the confirmation once the payment is received.", "la confirmation une fois le paiement reçu.")],
                t("News about our programs is sent only if you ticked the matching box; you can withdraw at any time by writing to us.",
                  "Les nouvelles des programmes ne sont envoyées que si vous avez coché la case correspondante ; vous pouvez retirer votre accord à tout moment en nous écrivant.")),
        section(t("After the payment", "Après le paiement"),
                t("Your file is reviewed as described in the admission policy: interview, then decision. Further documents may be requested.",
                  "Votre dossier est examiné comme le décrit la politique d’admission : entretien, puis décision. D’autres pièces peuvent être demandées.")),
        section(t("Withdrawing", "Retirer sa candidature"),
                t(f"Write to {EMAIL} with your reference. The application fee is not refunded. For tuition and university fees after enrollment, see the payment and refund policy.",
                  f"Écrivez à {EMAIL} avec votre référence. Les frais de candidature ne sont pas remboursés. Pour la scolarité et les frais universitaires après l’inscription, voyez la politique de paiement et de remboursement.")),
        section(t("Contact", "Contact"), contact_line()),
    ]
    return document("application-terms.html", t("Application <em>terms.</em>", "Conditions <em>de candidature.</em>"),
                    t("What happens when you apply online: sending, advisor call, payment and follow-up.",
                      "Ce qui se passe quand vous candidatez en ligne : envoi, rendez-vous, paiement et suivi."),
                    sections,
                    t("Terms of the AmeriBridge online application: files, USD 20 application fee, confirmation, e-mails and withdrawal.",
                      "Conditions de la candidature en ligne AmeriBridge : fichiers, frais de 20 $ US, confirmation, e-mails et retrait."))


# ---------------------------------------------------------------- paiement
def payment():
    per_credit = TUITION[0][1].replace("USD ", "")
    sections = [
        section(t("Application fee: USD 20", "Frais de candidature : 20 $ US"),
                [t("Paid after your call with an advisor, with the payment link the advisor sends you. Non-refundable.", "Payés après votre rendez-vous avec un conseiller, avec le lien de paiement qu’il vous envoie. Non remboursables."),
                 t("Paid online by card, in US dollars, on a secure page hosted by Stripe. Your card details are not entered or stored on our website.",
                   "Payés en ligne par carte, en dollars américains, sur une page sécurisée hébergée par Stripe. Vos données de carte ne sont ni saisies ni conservées sur notre site."),
                 t("Your bank may convert the amount into your currency and add its own charges. Check that your card allows online international payments.",
                   "Votre banque peut convertir le montant dans votre monnaie et ajouter ses propres frais. Vérifiez que votre carte autorise les paiements internationaux en ligne.")],
                t(f"If you cannot pay by card, write to {EMAIL} before sending money by any other method.",
                  f"Si vous ne pouvez pas payer par carte, écrivez à {EMAIL} avant d’envoyer de l’argent par un autre moyen.")),
        section(t("Tuition", "Scolarité"),
                [t(f"Master of Global Public Health and PhD in Health Sciences: USD {per_credit} per credit hour.",
                   f"Master of Global Public Health et PhD in Health Sciences : {per_credit} $ US par crédit."),
                 t("Paid online by credit card, in US dollars. Invoices are sent 14 days before the start of a course and must be paid 7 days before it starts.",
                   "Payée en ligne par carte, en dollars américains. Les factures sont envoyées 14 jours avant le début d’un cours et réglées 7 jours avant."),
                 t(f"For other payment methods, write to {EMAIL}.", f"Pour d’autres moyens de paiement, écrivez à {EMAIL}.")]),
        section(t("University fees", "Frais universitaires"),
                [t("Technology fee: USD 150 per year, refundable according to the schedule below.", "Frais de technologie : 150 $ US par an, remboursables selon le barème ci-dessous."),
                 t("Library fee: USD 50 per year, non-refundable.", "Frais de bibliothèque : 50 $ US par an, non remboursables."),
                 t("Graduation fee: USD 200, charged once all graduation requirements are met, non-refundable.", "Frais de diplôme : 200 $ US, dus quand toutes les conditions de diplomation sont remplies, non remboursables.")],
                t("The price of the English preparation is not included in these amounts. Ask for current information before you enroll in it.",
                  "Le prix de la préparation en anglais n’est pas compris dans ces montants. Demandez les informations à jour avant de vous y inscrire.")),
        section(t("Cancellation and refunds of tuition and fees", "Annulation et remboursement de la scolarité et des frais"),
                t(f"Send your cancellation or withdrawal request in writing to the Registrar at {EMAIL}. No refund is made without it.",
                  f"Envoyez votre demande d’annulation ou de retrait par écrit au service de la scolarité (Registrar), à {EMAIL}. Aucun remboursement n’est fait sans elle."),
                [t("Within 7 days of the course start date: full refund of tuition and related fees paid, excluding the non-refundable enrolment fee.",
                   "Dans les 7 jours suivant le début du cours : remboursement intégral de la scolarité et des frais liés, hors frais d’inscription non remboursables."),
                 t("Between 8 and 14 days after the course start date: refund of tuition and fees paid, less the enrolment fee and any library fees.",
                   "Entre le 8e et le 14e jour : remboursement de la scolarité et des frais, diminué des frais d’inscription et de bibliothèque."),
                 t("More than 14 days after the course start date: no refund.", "Plus de 14 jours après le début du cours : aucun remboursement."),
                 t("Refunds go back to the original payment method, within 30 days of receipt of your request.",
                   "Le remboursement se fait sur le moyen de paiement d’origine, dans les 30 jours suivant la réception de la demande."),
                 t("Tuition and fees cannot be transferred to a later semester.", "La scolarité et les frais ne sont pas reportables sur un semestre suivant."),
                 t("If the University cancels a course, tuition and applicable fees are refunded in full.", "Si l’université annule un cours, la scolarité et les frais concernés sont intégralement remboursés.")]),
        section(t("Contact", "Contact"), contact_line()),
    ]
    return document("payment-refunds.html", t("Payment and <em>refunds.</em>", "Paiement et <em>remboursements.</em>"),
                    t("What you pay, when, how, and what can be refunded.", "Ce que vous payez, quand, comment, et ce qui peut être remboursé."),
                    sections,
                    t("AmeriBridge application fee, tuition per credit hour, university fees, payment methods and refund schedule.",
                      "Frais de candidature, scolarité par crédit, frais universitaires, moyens de paiement et barème de remboursement."))


# ---------------------------------------------------------------- cookies
def choice_box():
    """Permet de revenir sur l'accord, tant qu'un outil de mesure est réglé."""
    if not (PIXEL_ID or GA4_ID):
        return ""
    labels = {"yes": t("Your choice: measurement accepted.", "Votre choix : mesure acceptée."),
              "no": t("Your choice: measurement refused.", "Votre choix : mesure refusée."),
              "none": t("You have not chosen yet.", "Vous n’avez pas encore choisi.")}
    data = " ".join(f'data-{k}="{html.escape(v)}"' for k, v in labels.items())
    return f'''<div class="legal-choice" data-choice {data}><p role="status" aria-live="polite"></p>
<div class="actions"><button type="button" class="btn ghost" value="no">{t("Refuse", "Refuser")}</button><button type="button" class="btn ghost" value="yes">{t("Accept", "Accepter")}</button></div></div>
<script>(function(){{var box=document.querySelector("[data-choice]"),out=box.querySelector("p");
function read(){{try{{return JSON.parse(localStorage.getItem("ab-consent"))}}catch(e){{return null}}}}
function show(){{out.textContent=box.dataset[read()||"none"]}}
box.addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;try{{localStorage.setItem("ab-consent",JSON.stringify(b.value))}}catch(x){{}}show()}});show()}})()</script>'''


def cookies():
    sections = [
        section(t("Without your consent", "Sans votre accord"),
                t("This website places no advertising or audience-measurement cookies unless you accept them.",
                  "Ce site ne dépose aucun cookie publicitaire ou de mesure d’audience sans votre accord.")),
        section(t("What our application pages keep on your device", "Ce que les pages de candidature gardent sur votre appareil"),
                t("The Admissions 2027 pages use your browser’s storage to make applying easier:",
                  "Les pages Admissions 2027 utilisent le stockage du navigateur pour faciliter la candidature :"),
                [t("what you type in the application form, never your documents, so that you can resume for 14 days after your last change. A button on the form erases it at once;",
                   "ce que vous saisissez dans le formulaire, jamais vos documents, pour reprendre pendant 14 jours après votre dernière modification. Un bouton du formulaire efface tout immédiatement ;"),
                 t("the campaign details of the link you followed, until you close the tab. They are also sent with your application or your request to be notified;",
                   "les informations de campagne du lien suivi, jusqu’à la fermeture de l’onglet. Elles sont aussi envoyées avec votre candidature ou votre demande d’information ;"),
                 t("your measurement choice;", "votre choix concernant la mesure ;"),
                 t("small markers that stop the same step from being counted twice.", "de petits repères qui évitent de compter deux fois la même étape.")]),
        section(t("If you accept measurement", "Si vous acceptez la mesure"),
                t("Meta Pixel (Meta) and Google Analytics (Google), when active, load on the Admissions 2027 pages and set their own cookies, such as _fbp, _fbc and _ga.",
                  "Meta Pixel (Meta) et Google Analytics (Google), lorsqu’ils sont actifs, se chargent sur les pages Admissions 2027 et déposent leurs propres cookies, par exemple _fbp, _fbc et _ga."),
                [t("They receive page views and steps such as “program selected” or “application fee paid”, with the program and the amount.",
                   "Ils reçoivent les pages vues et des étapes comme « programme choisi » ou « frais de candidature payés », avec le programme et le montant."),
                 t("They never receive your documents, your academic records or your card details.", "Ils ne reçoivent jamais vos documents, votre parcours académique ni vos données de carte."),
                 t("When your payment is confirmed, our server may also tell Meta, with a hashed (encoded) copy of your e-mail address, your browser type and Meta’s identifiers.",
                   "Quand votre paiement est confirmé, notre serveur peut aussi en informer Meta, avec une version hachée (codée) de votre adresse e-mail, le type de navigateur et les identifiants Meta.")]),
        section(t("Other services", "Autres services"),
                [t("Google Fonts delivers some typefaces. Google receives technical data such as your IP address.",
                   "Google Fonts fournit certaines polices. Google reçoit des données techniques comme votre adresse IP."),
                 t("Stripe’s payment page uses its own cookies, under Stripe’s policy.", "La page de paiement de Stripe utilise ses propres cookies, selon la politique de Stripe.")]),
        section(t("Changing your mind", "Changer d’avis"),
                t("Refusing never stops you from applying. You can change your choice at any time with the “Measurement choices” link at the foot of the Admissions 2027 pages when measurement is active, and delete existing cookies in your browser settings.",
                  "Refuser n’empêche jamais de candidater. Vous pouvez revenir sur votre choix à tout moment avec le lien « Choix de mesure » en bas des pages Admissions 2027 lorsque la mesure est active, et supprimer les cookies existants dans les réglages du navigateur.")),
    ]
    return document("cookie-policy.html", t("Cookie <em>policy.</em>", "Politique <em>des cookies.</em>"),
                    t("What this website keeps on your device, and what changes if you accept measurement.",
                      "Ce que ce site garde sur votre appareil, et ce qui change si vous acceptez la mesure."),
                    sections,
                    t("Cookies, browser storage and optional measurement on the AmeriBridge website.",
                      "Cookies, stockage du navigateur et mesure facultative sur le site AmeriBridge."),
                    choice_box(), [section(t("Contact", "Contact"), contact_line())])


# ---------------------------------------------------------------- conditions d'utilisation
def terms():
    sections = [
        section(t("Who we are", "Qui nous sommes"),
                t("This website is published by AmeriBridge University, an American online university in its launch phase.",
                  "Ce site est publié par AmeriBridge University, une université américaine en ligne, en phase de lancement."),
                contact_line()),
        section(t("Information on this website", "Les informations de ce site"),
                [t("It describes our programs, admission conditions, dates and fees. We may update it.",
                   "Il décrit nos programmes, les conditions d’admission, les dates et les frais. Nous pouvons le mettre à jour."),
                 t("It is not an offer of admission. Nothing on it guarantees admission, a job, a visa or the recognition of a degree.",
                   "Il ne constitue pas une offre d’admission. Rien n’y garantit une admission, un emploi, un visa ou la reconnaissance d’un diplôme."),
                 t(f"If something looks wrong or out of date, write to {EMAIL}.", f"Si une information semble fausse ou dépassée, écrivez à {EMAIL}.")]),
        section(t("Using the website", "Utiliser le site"),
                [t("Use it lawfully and give accurate information in our forms.", "Utilisez-le dans le respect de la loi et donnez des informations exactes dans nos formulaires."),
                 t("Do not try to disrupt it, access what is not meant for you or send harmful files.",
                   "N’essayez pas de le perturber, d’accéder à ce qui ne vous est pas destiné ou d’envoyer des fichiers nuisibles.")]),
        section(t("Content", "Contenus"),
                t("The texts, logo, design and images of this website belong to AmeriBridge University or to their respective owners. Do not reuse them without permission.",
                  "Les textes, le logo, la charte et les images de ce site appartiennent à AmeriBridge University ou à leurs titulaires respectifs. Ne les réutilisez pas sans autorisation.")),
        section(t("Other services", "Services tiers"),
                t("Some links and steps rely on other services, such as Stripe for payment and WhatsApp for messages. Their own terms apply to what happens there.",
                  "Certains liens et certaines étapes reposent sur d’autres services, comme Stripe pour le paiement et WhatsApp pour les messages. Leurs propres conditions s’y appliquent.")),
    ]
    return document("terms.html", t("Terms <em>of use.</em>", "Conditions <em>d’utilisation.</em>"),
                    t("The rules for using this website.", "Les règles d’utilisation de ce site."),
                    sections,
                    t("Terms of use of the AmeriBridge University website.", "Conditions d’utilisation du site d’AmeriBridge University."))


PAGES = {"admission-policy.html": admission, "application-terms.html": application,
         "payment-refunds.html": payment, "cookie-policy.html": cookies, "terms.html": terms}
