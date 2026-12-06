"""Pages intérieures (anglais). Les textes longs viennent des anciennes pages, conservés dans src/content/."""
import json
import re
from pathlib import Path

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
    return f'''<section class="sec deep"><div class="wrap split">
<div><h2>Looking for something <em>open now?</em></h2></div>
<div><p class="lead">The English Language Program takes applications for January 18, 2027.</p>
<div class="actions"><a class="btn" href="{url("english-program.html")}">See the English Program</a><a class="btn ghost" href="{wa_url()}" rel="noopener">{wa_icon()}Ask on WhatsApp</a></div></div>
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
{english_callout().replace("Looking for something <em>open now?</em>", "Begin with <em>English.</em>")}'''
    return page("about.html", "About | AmeriBridge University",
                "AmeriBridge University: a private American online university in its launch phase. Mission, vision and values.", body, "about")


def admissions():
    data = load("admissions")
    body = pagehead("Admissions", "Where you can register today, and what the degree programs will ask for when they open.")
    body += f'''<section class="sec" id="overview"><div class="wrap split top-align">
<div class="reveal"><h2>English Program: <em>apply now.</em></h2>
<p class="lead">Session starts January 18, 2027. All levels.</p>
<ul class="marks"><li>One online application: your details, your ID document and, if you have one, your latest diploma.</li><li>Application fee: USD 20, non-refundable, paid on a secure Stripe page as the last part of the same application.</li><li>You receive an automatic e-mail confirming your application; our team reviews it and contacts you. A short placement check may be used.</li><li>Tuition and its payment terms are given to you before you pay any tuition.</li></ul>
<div class="actions"><a class="btn" href="{register_url()}">Apply now</a><a class="more" href="{url("english-program.html", "steps")}">All five steps<i></i></a></div></div>
{photo("night", (640, 1080), "A man studying on a laptop at night", "r45 turn")}</div></section>
<section class="sec mist" id="requirements"><div class="wrap"><div class="prose">
<div class="notice"><p>Degree admissions are not open yet. The requirements below describe the planned process for Master’s and PhD applicants.</p></div>
<span id="tuition"></span>{prose(data["sections"])}</div></div></section>
{english_callout()}'''
    return page("admissions.html", "Admissions | AmeriBridge University",
                "Apply to the English Program. Planned admission requirements for upcoming degree programs.", body, "admissions")


def contact():
    topics = [(v, v) for v in ["English Program", "Admissions", "Master’s programs", "PhD program", "Professional courses", "Partnership", "Other"]]
    body = pagehead("Talk to <em>us.</em>", "Questions about the English Program or AmeriBridge: write to us the way that suits you.")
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
    data = load("privacy-policy")
    body = pagehead("Privacy policy", html.escape(data["lead"], quote=False))
    body += f'<section class="sec"><div class="wrap"><div class="prose">{prose(data["sections"])}</div></div></section>'
    return page("privacy-policy.html", "Privacy policy | AmeriBridge University",
                "How AmeriBridge University collects, uses and protects personal information.", body, "privacy")


def not_found():
    body = pagehead("This page is not here.", "The address may have changed. The English Program is one click away.",
                    f'<div class="actions"><a class="btn" href="{url("english-program.html")}">English Program</a><a class="btn ghost" href="/">Home</a></div>')
    return page("404.html", "Page not found | AmeriBridge University", "Page not found.", body, "404")
