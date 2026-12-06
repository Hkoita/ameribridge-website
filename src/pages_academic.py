"""Pages académiques (anglais) : vue d'ensemble, trois catégories, une page par formation.

Tout le contenu vient de src/catalog.py. Une rubrique sans donnée n'apparaît pas.
"""
from kit import *  # noqa: F401,F403
from pages_inner import english_callout, pagehead

e = lambda text: html.escape(text, quote=False)

# Voies des héros : bande horizontale sous le texte, virage vers le haut à droite.
HERO_ROUTE = ((-80, 800), 0, [("L", 1500), ("A", -90), ("L", 900)])

ADMISSION_LIST = ["At least 18 years old at registration.",
                  "Transcripts and certificates in English, or translated.",
                  "Evidence of English proficiency.",
                  "Two recommendation letters, a motivation letter, a CV and an identity document.",
                  "An online interview for selected applicants."]


def hero(name, title, lead, photo, alt, actions, status="", style="full"):
    """full : la photo remplit tout ; split : la photo occupe la droite et se fond dans le marine."""
    picture = (f'<picture><source media="(max-width: 760px)" srcset="/assets/img/{photo}-t-640.webp 640w, /assets/img/{photo}-t-1080.webp 1080w" sizes="100vw">'
               f'{img(photo + "-w", (800, 1600), "100vw" if style == "full" else "(max-width: 760px) 100vw, 60vw", alt, lazy=False)}</picture>')
    return f'''<header class="ahero {style}"><div class="ahero-art">{picture}</div>
{lanes((1600, 900), HERO_ROUTE, 9, cls="ahero-lanes", fit="xMaxYMax slice")}{status}
<div class="wrap"><div class="ahero-text"><h1>{title}</h1><p class="lead">{lead}</p><div class="actions">{actions}</div></div></div></header>'''


def keys(items):
    cells = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in items)
    return f'<div class="keys"><dl class="wrap">{cells}</dl></div>'


def marks(items):
    return f'<ul class="marks reveal">{"".join(f"<li>{e(x)}</li>" for x in items)}</ul>'


def accordion(topics):
    out = []
    for i, (title, detail) in enumerate(topics):
        out.append(f'<details{" open" if i == 0 else ""}><summary>{e(title)}</summary><p>{e(detail)}</p></details>')
    return f'<div class="faq reveal">{"".join(out)}</div>'


def course_list(items):
    out = []
    for label, slug in items:
        out.append(f'<li><a href="/{slug}.html">{e(label)}</a></li>' if slug else f"<li>{e(label)}</li>")
    return f'<ul class="marks courses">{"".join(out)}</ul>'


def blocks_accordion(blocks):
    out = []
    for i, (title, note, items) in enumerate(blocks):
        extra = f' <span class="data">{note}</span>' if note else ""
        out.append(f'<details{" open" if i == 0 else ""}><summary><span>{title}{extra}</span></summary>{course_list(items)}</details>')
    return f'<div class="faq reveal">{"".join(out)}</div>'


def composition(parts):
    """Répartition des crédits : une barre, un segment par bloc, proportionnel."""
    total = sum(n for _, n in parts)
    bars = "".join(f'<li style="flex-grow:{n}"><span class="bar"></span><strong>{n}</strong><span>{label}</span></li>' for label, n in parts)
    return (f'<figure class="composition reveal"><figcaption>How the {total} credits are shared</figcaption>'
            f'<ol>{bars}</ol></figure>')


def semesters(count, per):
    cells = "".join(f'<li><strong>Semester {i}</strong><span>{per} credits</span></li>' for i in range(1, count + 1))
    return (f'<figure class="composition reveal"><figcaption>{count} semesters, {count * per} credits</figcaption>'
            f'<ol class="terms">{cells}</ol></figure>')


def journey(steps_):
    items = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in steps_)
    return f'<ol class="route"><span class="fill" aria-hidden="true"></span>{items}</ol>'


def interest_form(choices, heading, intro):
    """Marquer son intérêt : un vrai envoi (Formspree). Ni candidature, ni alerte automatique."""
    if len(choices) == 1:
        pick = f'<input type="hidden" name="program" value="{html.escape(choices[0])}">'
        subject = f"Interest — {choices[0]}"
    else:
        pick = field("program", "Program", "select", full=True, options=[(c, c) for c in choices])
        subject = "Interest — academic program"
    return f'''<section class="sec mist" id="interest"><div class="wrap split top-align">
<div class="reveal"><h2>{heading}</h2><p class="lead">{intro}</p>
<p>This is not an application, and nothing is due. It tells our team which program you are waiting for.</p>
<p>Prefer to talk? <a href="{wa_url("Hello, I am interested in an AmeriBridge program that is coming soon.")}" rel="noopener">WhatsApp {PHONE}</a></p></div>
<div class="formbox">
<form class="form" action="{FORM_URL}" method="POST" data-form="interest" data-done="interest-done">
{hidden([("application_type", "Register interest"), ("_subject", subject), ("source", "")])}
{HONEYPOT}
{pick}
{field("full_name", "Full name", extra='autocomplete="name"')}
{field("email", "E-mail address", "email", extra='autocomplete="email" inputmode="email"')}
{field("phone", "WhatsApp number", "tel", required=False, extra='autocomplete="tel" inputmode="tel"', hint="With your country code.")}
{field("country", "Country of residence", extra='autocomplete="country-name"')}
{consent("I agree that AmeriBridge University may contact me about this program.")}
<div class="status" role="alert" aria-live="assertive"></div>
<div class="full"><button class="btn" type="submit">Register my interest</button></div>
<p class="full data">Your information is only used to answer you about the program. <a href="/privacy-policy.html">Privacy policy</a></p>
</form>
<div class="done" id="interest-done" tabindex="-1" hidden role="status">
<h3>We have noted your interest.</h3>
<p>This is not an application, and no payment is due. Our team can write to you about the program.</p>
<div class="actions"><a class="btn" href="{url("programs.html", "open")}">See the open programs</a></div></div>
</div></div></section>'''


# ------------------------------------------------------------------ page d'une formation
def related(slug):
    category = catalog.category_of(slug)
    if category == "certificate":
        me = catalog.BY_SLUG[slug]
        pool = [p["slug"] for p in catalog.CERTIFICATES if p["group"] == me["group"] and p["slug"] != slug]
        pool += [p["slug"] for p in catalog.CERTIFICATES if p["group"] not in (me["group"], "english")]
    else:
        pool = [p["slug"] for p in catalog.MASTERS + [catalog.PHD] if p["slug"] != slug]
    cards = "".join(program_card(s) for s in pool[:3])
    heading = "Related <em>courses.</em>" if category == "certificate" else "Other graduate <em>paths.</em>"
    return f'<section class="sec"><div class="wrap"><h2 class="reveal">{heading}</h2><div class="pgrid">{cards}</div></div></section>'


def program_actions(open_, code=""):
    if open_ is True:
        return (f'<a class="btn" href="{register_url(code)}">Apply now</a>'
                '<a class="btn ghost" href="#path">See your path</a>')
    if open_ == "prep":
        return (f'<a class="btn" href="{register_url()}">Apply to a program</a>'
                f'<a class="btn ghost" href="{url("english-program.html")}">About the preparation</a>')
    return ('<a class="btn" href="#interest">Register your interest</a>'
            '<a class="btn ghost" href="#curriculum">Explore curriculum</a>')


def program_page(slug):
    p = catalog.BY_SLUG[slug]
    category = catalog.category_of(slug)
    open_ = p.get("open") or False
    name = e(p["name"])
    body = hero(p["name"], name, p["hook"], p["photo"], p["alt"], program_actions(open_, p.get("code", "")), avail(open_),
                "full" if category == "masters" else "split")

    if category == "certificate":
        facts = [("Duration", f'{p["weeks"]} weeks'), ("Format", f'{p["online"]}% online'), ("Credits", str(p["credits"]))]
        if p.get("term"):
            facts.append(("Term", p["term"]))
        facts.append(("Course code", p["code"]))
    else:
        facts = p["facts"]
    body += keys(facts)
    if open_ is True:
        body += path_section(p["code"])

    audience = ""
    if p.get("audience"):
        audience = f'<div class="reveal"><h3>Who it is for</h3><p class="lead">{e(p["audience"])}</p></div>'
    elif category == "doctoral":
        audience = ('<div class="reveal"><h3>Research fields</h3><ul class="fields">'
                    + "".join(f"<li>{f}</li>" for f in p["fields"]) + "</ul></div>")
    body += f'''<section class="sec"><div class="wrap {"split top-align" if audience else ""}">
<div class="reveal"><h2>The <em>program.</em></h2><p class="lead">{e(p["overview"])}</p></div>{audience}</div></section>

<section class="sec navy" id="objectives"><div class="wrap"><h2 class="reveal">What you will <em>be able to do.</em></h2>
{marks(p["outcomes"])}</div></section>'''

    if category == "certificate":
        if any(d for _, d in p["topics"]):
            topics = accordion(p["topics"])
        else:
            topics = course_list([(t_, None) for t_, _ in p["topics"]])
        body += f'''<section class="sec" id="curriculum"><div class="wrap split top-align">
<div class="reveal"><h2>Course <em>content.</em></h2><p class="lead">{len(p["topics"])} {"areas of work" if p["group"] == "english" else "key topics"} over {p["weeks"]} weeks.</p></div>
{topics}</div></section>'''
    elif category == "masters":
        figure = composition(p["composition"]) if p.get("composition") else semesters(p["semesters"], p["per_semester"])
        extra = f'<p>{p["modality"]}</p>' if p.get("modality") else ""
        body += f'''<section class="sec" id="curriculum"><div class="wrap"><h2 class="reveal">Structure and <em>courses.</em></h2>
{figure}
<div class="split top-align"><div class="reveal"><h3>Research and dissertation</h3><p>{p["research"]}</p>{extra}</div>
{blocks_accordion(p["blocks"])}</div></div></section>'''
    else:
        body += f'''<section class="sec" id="curriculum"><div class="wrap split top-align">
<div class="sticky reveal"><h2>The doctoral <em>journey.</em></h2><p class="lead">Coursework first, then original research, reviewed at every stage.</p></div>
<div class="on-paper">{journey(p["journey"])}</div></div></section>
<section class="sec mist"><div class="wrap split top-align">
<div class="reveal"><h2>Courses.</h2><p class="lead">Core courses depend on what you have already completed.</p></div>
{blocks_accordion(p["blocks"])}</div></section>'''

    # Admission, et débouchés quand les documents en parlent
    if category == "doctoral":
        entry = ('<p class="lead">A master’s degree in a relevant health science field, a Doctor of Medicine (MD) or a Doctor of Pharmacy (PharmD) is required.</p>'
                 f'<p>The application also includes a research proposal. <a href="/admissions.html#requirements">Full PhD prerequisites</a></p>')
    else:
        entry = marks(ADMISSION_LIST) + '<p><a href="/admissions.html#requirements">All admission requirements</a></p>'
    outlook = f'<div class="reveal"><h2>Where it <em>can lead.</em></h2><p class="lead">{p["outlook"]}</p></div>' if p.get("outlook") else ""
    body += f'''<section class="sec white" id="admission"><div class="wrap {"split top-align" if outlook else ""}">
<div class="reveal"><h2>Admission.</h2>{entry}</div>{outlook}</div></section>'''

    if open_ is True:
        start = f'The program starts on {p["start"]}.' if p.get("start") else "The program start date will be announced."
        body += f'''<section class="sec deep"><div class="wrap split">
<div class="reveal"><h2>Open for <em class="nowrap">applications.</em></h2></div>
<div class="reveal"><p class="lead">Your path begins with English preparation on January 18, 2027. {start}</p>
<div class="actions"><a class="btn" href="{register_url(p["code"])}">Apply now</a><a class="more" href="/admissions.html#process">The seven steps of admission<i></i></a></div></div></div></section>'''
    elif open_ == "prep":
        body += f'''<section class="sec deep"><div class="wrap split">
<div class="reveal"><h2>Part of your <em class="nowrap">path.</em></h2></div>
<div class="reveal"><p class="lead">This course is part of the English preparation that starts January 18, 2027, the first step toward the Master of Global Public Health or the PhD in Health Sciences.</p>
<div class="actions"><a class="btn" href="{register_url()}">Apply to a program</a></div></div></div></section>'''
    else:
        body += interest_form([p["name"]], "Coming <em>Soon.</em>",
                              "This program is not open for applications yet. Details may be refined before it opens.")
    body += related(slug)
    if not open_:
        body += english_callout()
    state = {True: "Open for applications.", "prep": "Part of the English preparation, from January 18, 2027."}.get(open_, "Coming soon.")
    return page(f"{slug}.html", f'{p["name"]} | AmeriBridge University',
                f'{p["name"]} at AmeriBridge University. {p["hook"]} {state}'[:158], body, "program")


# ------------------------------------------------------------------ pages de catégorie
def category(key):
    return next(c for c in catalog.CATEGORIES if c["key"] == key)


def category_hero(key, title, lead, actions):
    c = category(key)
    return hero(key, title, lead, c["photo"], c["alt"][0], actions, avail(c["open"]),
                "split" if key == "masters" else "full")


def certificate_page():
    n = len(catalog.CERTIFICATES)
    body = category_hero("certificate", "Certificate <em>Programs.</em>",
                         "Focused courses for students, health professionals, researchers and administrators who want one more skill.",
                         '<a class="btn" href="#courses">Discover the courses</a><a class="btn ghost" href="#interest">Register your interest</a>')
    body += keys([("Courses", str(n)), ("Duration", "8 or 12 weeks"), ("Credits", "3 or 4 per course"), ("Format", "80 to 100% online")])
    jump = "".join(f'<li><a class="more" href="#{k}">{label}<i></i></a></li>' for k, label, _ in catalog.TOPIC_GROUPS)
    body += f'''<section class="sec" id="courses"><div class="wrap split top-align">
<div class="reveal"><h2>Learn one thing <em>properly.</em></h2></div>
<div class="reveal"><p class="lead">The English courses form the preparation for the Master’s and the PhD, from January 18, 2027. The other courses are announced and open later.</p>
<ul class="jump">{jump}</ul></div></div></section>'''
    shades = {"english": "mist", "research": "white", "systems": "navy", "biomedical": ""}
    for key, label, _ in catalog.TOPIC_GROUPS:
        courses_ = [p["slug"] for p in catalog.CERTIFICATES if p["group"] == key]
        # Mosaïque asymétrique : 8 + 4, puis 4 + 8 (quatre cours) ou trois tiers (cinq cours).
        layout = {2: ["half", "half"], 4: ["wide", "", "", "wide"], 5: ["wide", "", "", "", ""]}[len(courses_)]
        cards = "".join(program_card(s, layout[i]) for i, s in enumerate(courses_))
        body += f'''<section class="sec {shades[key]}" id="{key}"><div class="wrap"><h2 class="reveal">{label}.</h2>
<div class="pgrid">{cards}</div></div></section>'''
    body += interest_form([p["name"] for p in catalog.CERTIFICATES if not p.get("open")],
                          "Tell us which <em>course.</em>", "Choose the course you are waiting for.")
    body += english_callout()
    return page("certificate-programs.html", "Certificate Programs | AmeriBridge University",
                f"{n} certificate courses in research, health policy, biomedical science, technology and English at AmeriBridge University.",
                body, "certificate-programs.html")


def masters_page():
    body = category_hero("masters", "Master’s <em>Programs.</em>",
                         "Three graduate programs in health sciences. The Master of Global Public Health is open for applications.",
                         f'<a class="btn" href="{register_url("mgph")}">Apply to Global Public Health</a><a class="btn ghost" href="#programs">Discover the programs</a>')
    body += keys([("Programs", "3"), ("Credits", "36 each"), ("Format", "60% online or more"), ("Research", "Dissertation in each")])
    cards = "".join(program_card(p["slug"], "portrait", "h3") for p in catalog.MASTERS)
    body += f'''<section class="sec navy" id="programs"><div class="wrap">
<h2 class="reveal">Choose your <em>field.</em></h2><div class="pgrid">{cards}</div></div></section>'''
    rows = "".join(
        f'<tr><th scope="row"><a href="/{p["slug"]}.html">{p["short"]}</a></th><td>36</td><td>{duration}</td><td>{online}</td><td>{research}</td></tr>'
        for p, duration, online, research in (
            (catalog.MASTERS[0], "Starts June 18, 2027", "Online", "9-credit dissertation, plus a 3-credit practicum"),
            (catalog.MASTERS[1], "Two years, 4 semesters", "60%", "Dissertation"),
            (catalog.MASTERS[2], "4 semesters", "80%", "Six-month dissertation")))
    body += f'''<section class="sec"><div class="wrap"><h2 class="reveal">Side <em>by side.</em></h2>
<div class="compare reveal" tabindex="0" role="region" aria-label="Comparison of the three programs"><table>
<thead><tr><th scope="col">Program</th><th scope="col">Credits</th><th scope="col">Duration</th><th scope="col">Online</th><th scope="col">Research</th></tr></thead>
<tbody>{rows}</tbody></table></div></div></section>
<section class="sec mist"><div class="wrap"><h2 class="reveal">Inside the <em>Global Public Health</em> credits.</h2>
{composition(catalog.MASTERS[0]["composition"])}
<a class="more" href="/master-global-public-health.html#curriculum">Explore the curriculum<i></i></a></div></section>'''
    body += path_section("mgph")
    body += interest_form([p["name"] for p in catalog.MASTERS if not p.get("open")], "The two MSc: <em>coming soon.</em>",
                          "The MSc programs are not open for applications yet. Register your interest.")
    return page("masters-programs.html", "Master’s Programs | AmeriBridge University",
                "Master of Global Public Health: applications open, starts June 18, 2027. MSc in Genetics and Molecular Pathology and MSc in Microbiology: coming soon.",
                body, "masters-programs.html")


def doctoral_page():
    phd = catalog.PHD
    body = category_hero("doctoral", "Doctoral <em>Programs.</em>",
                         "A research doctorate for people ready to add something new to what is known.",
                         f'<a class="btn" href="{register_url("phd")}">Apply to the PhD</a><a class="btn ghost" href="#program">Discover the PhD</a>')
    body += keys([("Degree", "PhD"), ("Duration", "Three years minimum"), ("Publications", "Two required"), ("Review", "Three independent reviewers")])
    fields = "".join(f"<li>{f}</li>" for f in phd["fields"])
    body += f'''<section class="sec" id="program"><div class="wrap split">
<div class="reveal"><h2>PhD in <em>Health Sciences.</em></h2><p class="lead">{phd["overview"]}</p>
<h3>Research fields</h3><ul class="fields">{fields}</ul>
<div class="actions"><a class="btn dark" href="/{phd["slug"]}.html">Discover the program</a><a class="more" href="/{phd["slug"]}.html#curriculum">Explore curriculum<i></i></a></div></div>
{photo("d-phd-t", (640, 1080), phd["alt"], "r45 turn")}</div></section>
<section class="sec navy"><div class="wrap split top-align">
<div class="sticky reveal"><h2>From admission to <em>public defense.</em></h2><p class="lead">{phd["outlook"]}</p></div>
{journey(phd["journey"])}</div></section>'''
    body += path_section("phd", "path", "mist")
    body += english_callout()
    return page("doctoral-programs.html", "Doctoral Programs | AmeriBridge University",
                "PhD in Health Sciences at AmeriBridge University: research fields, journey and requirements. Applications open.",
                body, "doctoral-programs.html")


# ------------------------------------------------------------------ vue d'ensemble
def programs():
    def row(p, detail):
        state = p.get("open") or False
        label = "Explore the program" if state else "Discover the program"
        return (f'<li><h3>{e(p["name"])}</h3><p>{avail(state)} <span class="data">{detail}</span></p>'
                f'<a class="more" href="/{p["slug"]}.html">{label}<i></i></a></li>')

    opened = (row(catalog.MASTERS[0], "36 credits · online · starts June 18, 2027")
              + row(catalog.PHD, "Three years minimum · starts June 18, 2027"))
    english = "".join(row(p, f'{p["weeks"]} weeks · {p["online"]}% online · {p["credits"]} credits')
                      for p in catalog.CERTIFICATES if p["group"] == "english")
    degrees = "".join(row(p, "36 credits") for p in catalog.MASTERS if not p.get("open"))
    courses_ = "".join(row(p, f'{p["weeks"]} weeks · {p["online"]}% online · {p["credits"]} credits')
                       for p in catalog.CERTIFICATES if p["group"] != "english")
    body = pagehead("Academic <em>programs.</em>",
                    "The Master of Global Public Health and the PhD in Health Sciences are open for applications. Your path begins with English preparation on January 18, 2027.")
    body += f'''<section class="sec" id="open"><div class="wrap">
<h2 class="reveal">Open for <em>applications.</em></h2>
<div class="actions"><a class="btn" href="{register_url()}">Apply now</a><a class="more" href="/admissions.html#process">The seven steps of admission<i></i></a></div>
<ul class="rows">{opened}</ul></div></section>
<section class="sec mist" id="english"><div class="wrap">
<h2 class="reveal">English <em>preparation.</em></h2>
<p class="lead">The first step of your path, from January 18, 2027.</p>
<ul class="rows">{english}</ul></div></section>
<section class="sec navy"><div class="wrap"><h2 class="vh">Four academic paths</h2>{category_grid()}</div></section>
<section class="sec" id="coming"><div class="wrap">
<h2 id="graduate">Other Master’s programs.</h2><ul class="rows">{degrees}</ul></div></section>
<section class="sec white" id="courses-professional-certificates"><div class="wrap">
<h2>Certificate courses.</h2><ul class="rows">{courses_}</ul></div></section>'''
    return page("programs.html", "Academic Programs | AmeriBridge University",
                "Master of Global Public Health and PhD in Health Sciences: applications open. English preparation, Master’s, Doctoral and Certificate programs.", body, "programs.html")


CATEGORY_PAGES = {"certificate-programs.html": certificate_page, "masters-programs.html": masters_page,
                  "doctoral-programs.html": doctoral_page}
