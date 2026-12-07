"""Pages intérieures (anglais). Les textes longs viennent des anciennes pages, conservés dans src/content/."""
import json
import re
from pathlib import Path

import kit
from kit import *  # noqa: F401,F403

CONTENT = Path(__file__).resolve().parent / "content"


def load(name):
    return json.loads((CONTENT / f"{name}.json").read_text())


def linkify(text):
    out = html.escape(text, quote=False)
    out = re.sub(r"([\w.+-]+@[\w-]+(?:\.[\w-]+)+)", r'<a href="mailto:\1">\1</a>', out)
    return out.replace(PHONE, f'<a href="tel:{TEL}">{PHONE}</a>')


def prose(sections):
    out = []
    for section in sections:
        if section["title"]:
            out.append(f'<h2>{html.escape(section["title"], quote=False)}</h2>')
        in_list = False
        for tag, text in section["blocks"]:
            if tag == "li" and not in_list:
                out.append("<ul>")
                in_list = True
            if tag != "li" and in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<{tag}>{linkify(text)}</{tag}>")
        if in_list:
            out.append("</ul>")
    return "\n".join(out)


def pagehead(title, lead, extra=""):
    return (f'<header class="pagehead"><div class="wrap"><h1>{title}</h1><p class="lead">{lead}</p>{extra}'
            f'<span class="tail" aria-hidden="true"></span></div></header>')


PHOTO_AUTHORS = ["Alessandro_Grandini", "cookie_studio", "DC Studio", "Drazen Zigic", "drobotdean", "josepcurto",
                 "Magnific", "matteoguedia", "pvproductions", "rawpixel.com", "senivpetro", "stefamerpik",
                 "wayhomestudio", "wirestock"]


def credits():
    authors = "".join(f"<li>{a}</li>" for a in PHOTO_AUTHORS)
    body = pagehead("Photo <em>credits.</em>",
                    "The photographs on this website are for illustration. The people shown are not AmeriBridge students or staff.")
    body += f'''<section class="sec"><div class="wrap">
<h2>Photographers on <em>Magnific.</em></h2>
<p class="lead">Images are licensed through <a href="https://www.magnific.com" rel="noopener">Magnific (Freepik)</a>.</p>
<ul class="marks">{authors}</ul></div></section>'''
    return page("photo-credits.html", "Photo Credits | AmeriBridge University",
                "Photographers whose work illustrates the AmeriBridge University website.", body, "legal")


def english_callout():
    """Appel commun : les deux programmes ouverts et le début du parcours."""
    return f'''<section class="sec deep"><div class="wrap split">
<div><h2>Applications <em>open.</em></h2></div>
<div><p class="lead">Master of Global Public Health and PhD in Health Sciences. Your path begins with English preparation on January 18, 2027.</p>
<div class="actions"><a class="btn" href="{register_url()}">Apply now</a><a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}Ask on WhatsApp</a></div></div>
</div></section>'''


def about():
    values = [("Accessibility", "Making higher education easier to access from anywhere."),
              ("Academic quality", "Building structured courses, clear objectives and serious evaluation."),
              ("International openness", "Serving students from different countries, cultures and professional backgrounds."),
              ("Practical skills", "Connecting learning to real health, research and professional needs."),
              ("Ethics", "Promoting responsible education, research integrity and student respect."),
              ("Innovation", "Using digital tools to improve learning, support and academic progression.")]
    items = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in values)
    fields = ["Public health", "Health policy", "Epidemiology", "Biostatistics", "Microbiology", "Genetics",
              "Molecular pathology", "Bioethics", "Artificial intelligence", "Clinical pharmacology",
              "Implementation science", "Scientific and grant writing"]
    body = pagehead("Building a bridge to <em>global education.</em>",
                    "AmeriBridge University is a private American online university in its launch phase.")
    body += f'''<section class="sec"><div class="wrap split">
<div class="reveal"><h2>Why we exist</h2>
<p class="lead">Higher education should not be limited by geography.</p>
<p>Many ambitious students, professionals and researchers want access to structured, high-quality academic programs, but cannot always relocate, pause their careers or join a traditional campus.</p>
<p>AmeriBridge answers with a flexible online academic model. The name reflects the vision: a bridge between American education and international learners, especially in health sciences, public health, biomedical sciences, research and professional development.</p></div>
{photo("care", (800, 1600), "A nurse talking with an older woman during a home visit")}</div></section>
<section class="sec navy"><div class="wrap split top-align">
<div class="reveal"><h2>Mission</h2><p class="statement">To provide accessible, flexible and high-quality online higher education that prepares students and professionals to solve real-world health, research and development challenges.</p></div>
<div class="reveal"><h2>Vision</h2><p class="statement">To become a trusted online university connecting American-style education with international learners, especially in health sciences, research and professional courses.</p></div>
</div></section>
<section class="sec"><div class="wrap"><h2 class="reveal">What we <em>hold to.</em></h2><ul class="pillars reveal">{items}</ul></div></section>
<section class="sec mist"><div class="wrap split top-align">
<div class="reveal"><h2>Academic focus</h2><p class="lead">Health sciences, research and professional development.</p>
<p>{" · ".join(fields)}</p><a class="more" href="{url("programs.html")}">See the programs<i></i></a></div>
{photo("research", (800, 1600), "A researcher smiling beside a microscope")}</div></section>
{english_callout()}'''
    return page("about.html", "About | AmeriBridge University",
                "AmeriBridge University: a private American online university in its launch phase. Mission, vision and values.", body, "about")


TUITION = [("Master’s programs", "USD 250"), ("PhD program", "USD 250"), ("Certificate programs", "USD 300")]
FEES = [("Application fee", "USD 20", "Charged when you submit your online application. Non-refundable."),
        ("Technology fee", "USD 150 per year", "Learning management system, student information system and student e-mail, for Master’s and PhD students. Due at the beginning of each year; refundable according to the refund schedule."),
        ("Library fee", "USD 50 per year", "All library services, including the electronic library, for Master’s and PhD students. Due at the beginning of each year. Non-refundable."),
        ("Graduation fee", "USD 200", "Processing of diplomas and transcripts, charged only once all graduation requirements are met. Non-refundable.")]
REFUNDS = [("Within 7 days of the course start date", "Full refund of tuition and related fees paid, excluding the non-refundable enrolment fee."),
           ("Between 8 and 14 days after the course start date", "Refund of tuition and fees paid, less the enrolment fee and any applicable library fees."),
           ("More than 14 days after the course start date", "No refund of tuition or fees.")]
TERMS = [("Fall Term", "September 1 to December 18"), ("Spring Term", "January 18 to May 1"), ("Summer Term", "June 18 to July 18")]
KEY_DATES = [("Now", "Applications open: Master of Global Public Health and PhD in Health Sciences"),
             ("January 18, 2027", "English preparation begins (Spring Term)"),
             ("January to June 2027", "English preparation"),
             ("June 18, 2027", "Master of Global Public Health and PhD in Health Sciences begin (Summer Term)")]
HOLIDAYS = ["New Year’s Day", "Martin Luther King, Jr. Day", "Memorial Day", "Juneteenth National Independence Day", "Independence Day",
            "Labor Day", "Thanksgiving Day", "Day After Thanksgiving", "Christmas Eve", "Christmas Day", "New Year’s Eve"]


def admissions():
    from pages_main import route
    data = load("admissions")
    rows = lambda pairs: "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in pairs)
    tuition = "".join(f'<tr><th scope="row">{k}</th><td>{v} per credit hour</td></tr>' for k, v in TUITION)
    fees = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td><td>{d}</td></tr>' for k, v, d in FEES)
    refunds = "".join(f"<li><strong>{k}.</strong> {v}</li>" for k, v in REFUNDS)
    body = pagehead("Admissions", "Applications are open for the Master of Global Public Health and the PhD in Health Sciences. Your path begins with English preparation on January 18, 2027.",
                    f'<div class="actions"><a class="btn" href="{register_url()}">Apply now</a><a class="btn ghost" href="#tuition">Tuition and fees</a><a class="btn ghost" href="#calendar">Academic calendar</a></div>')
    body += f'''<section class="sec navy" id="process"><div class="wrap split top-align">
<div class="sticky"><h2>Seven steps to <em>your program.</em></h2>
<p class="lead">The admission process, from your choice of program to your first login.</p>
<div class="actions"><a class="btn" href="{register_url()}">Apply now</a></div></div>
{route()}
</div></section>
<section class="sec mist" id="requirements"><div class="wrap"><div class="prose">
{prose(data["sections"])}</div></div></section>
<section class="sec" id="tuition"><div class="wrap">
<h2 class="reveal">Tuition and <em>fees.</em></h2>
<p class="lead">Tuition covers course content, educational services and teaching materials. It is charged 15 days before the start of classes.</p>
<div class="split top-align">
<div class="compare reveal" tabindex="0" role="region" aria-label="Tuition per credit hour"><table>
<thead><tr><th scope="col">Program</th><th scope="col">Tuition</th></tr></thead><tbody>{tuition}</tbody></table></div>
<div class="reveal"><h3>Payment</h3><p>Tuition and university fees are paid online by credit card, in US dollars. Invoices are sent 14 days before the start of a course and must be paid 7 days before it starts. For other payment methods, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p>A reduced tuition rate (not university fees) applies to organizations and companies that have signed a partnership agreement with the University.</p></div></div>
<h3 style="margin-top:var(--s5)">University fees</h3>
<div class="compare reveal" tabindex="0" role="region" aria-label="University fees"><table>
<thead><tr><th scope="col">Fee</th><th scope="col">Amount</th><th scope="col">Details</th></tr></thead><tbody>{fees}</tbody></table></div>
<h3 style="margin-top:var(--s5)">Cancellation and refunds</h3>
<p>Cancellation or withdrawal requests are sent in writing to the Registrar at <a href="mailto:{EMAIL}">{EMAIL}</a>. Refunds use the original payment method, within 30 days of the request. Tuition and fees cannot be carried over to a later semester. If the University cancels a course, all tuition and applicable fees are refunded in full.</p>
<ul class="marks">{refunds}</ul>
</div></section>
<section class="sec white" id="calendar"><div class="wrap">
<h2 class="reveal">Academic <em>calendar.</em></h2>
<div class="split top-align">
<div class="reveal"><h3>Key dates 2027</h3><dl class="facts">{rows(KEY_DATES)}</dl></div>
<div class="reveal"><h3>Terms</h3><dl class="facts">{rows(TERMS)}</dl>
<h3 style="margin-top:var(--s4)">The University closes on</h3><p>{" · ".join(HOLIDAYS)}.</p></div>
</div></div></section>
{english_callout()}'''
    return page("admissions.html", "Admissions, Tuition and Academic Calendar | AmeriBridge University",
                "Apply to the Master of Global Public Health or the PhD in Health Sciences: the seven admission steps, requirements, tuition, fees and academic calendar.", body, "admissions")


def contact():
    topics = [(v, v) for v in ["Master of Global Public Health", "PhD in Health Sciences", "English preparation", "Admissions", "Other Master’s programs", "Professional courses", "Partnership", "Other"]]
    body = pagehead("Talk to <em>us.</em>", "Questions about the Master’s, the PhD, your path or AmeriBridge: write to us the way that suits you.")
    body += f'''<section class="sec"><div class="wrap split top-align">
<div><h2>Fastest: <em>WhatsApp.</em></h2>
<div class="actions" style="margin-bottom:var(--s5)"><a class="btn dark" href="{wa_url()}" rel="noopener">{wa_icon("wa-glyph")}{PHONE}</a></div>
<dl class="facts">
<div><dt>E-mail</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
<div><dt>Phone</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
<div><dt>Address</dt><dd>AmeriBridge University<br>{"<br>".join(ADDRESS)}</dd></div>
<div><dt>Office hours</dt><dd>Monday to Friday</dd></div>
<div><dt>Reply time</dt><dd>Within 24–48 hours</dd></div>
</dl></div>
<div class="formbox">
<form class="form" action="{FORM_URL}" method="POST" data-form="contact" data-done="contact-done">
{hidden([("application_type", "Contact message"), ("_subject", "Website contact message — AmeriBridge"), ("source", "")])}
{HONEYPOT}
{field("full_name", "Full name", extra='autocomplete="name"')}
{field("email", "E-mail address", "email", extra='autocomplete="email"')}
{field("phone", "Phone or WhatsApp", "tel", required=False, extra='autocomplete="tel"')}
{field("topic", "I am interested in", "select", options=topics)}
{field("message", "Your message", "textarea", full=True)}
{consent("I agree that AmeriBridge University may contact me about my message.")}
<div class="status" role="alert" aria-live="assertive"></div>
<div class="full"><button class="btn" type="submit">Send message</button></div>
<p class="full data">Your information is only used to answer you. <a href="/privacy-policy.html">Privacy policy</a></p>
</form>
<div class="done" id="contact-done" tabindex="-1" hidden role="status"><h3>Your message is sent.</h3><p>Our team replies within 24–48 hours.</p></div>
</div></div></section>'''
    return page("contact.html", "Contact | AmeriBridge University",
                f"Contact AmeriBridge University on WhatsApp or by phone at {PHONE}, or by e-mail.", body, "contact")


def privacy():
    data = load("privacy-policy" if kit.LANG == "en" else "privacy-policy.fr")
    title = t("Privacy policy", "Politique de confidentialité")
    body = pagehead(title, html.escape(data["lead"], quote=False))
    cookies = f'<p><a href="{url("cookie-policy.html")}">{t("Cookie policy", "Politique relative aux cookies")}</a></p>'
    body += f'<section class="sec"><div class="wrap"><div class="prose">{prose(data["sections"])}{cookies}</div></div></section>'
    return page("privacy-policy.html", f"{title} | AmeriBridge University",
                t("How AmeriBridge University collects, uses and protects personal information.",
                  "Comment AmeriBridge University recueille, utilise et protège les informations personnelles."), body, "privacy")


def not_found():
    body = pagehead("This page is not here.", "The address may have changed. Our open programs are one click away.",
                    f'<div class="actions"><a class="btn" href="{url("programs.html")}">Academic programs</a><a class="btn ghost" href="/">Home</a></div>')
    return page("404.html", "Page not found | AmeriBridge University", "Page not found.", body, "404")
