"""Accueil : section « About AmeriBridge University ».

Une scène en trois temps pilotée par le défilement (voir ab.js, « Scène About ») :
1. Wilmington, la première ligne du titre ;
2. la Double Voie traverse l'Atlantique, la caméra recule, les portraits apparaissent ;
3. le texte, les repères et le bouton.

Sans JavaScript, sur mobile ou avec « réduire les animations », tout est visible d'emblée.
Les contours sont simplifiés à la main (projection équirectangulaire) : une évocation, pas une carte précise.
"""
import math

from kit import t, url, img, DE_FILE_NUMBER

W, H = 1660, 900


def xy(lon, lat):
    return (lon + 128) * 9.06, (52 - lat) * 10


def outline(points):
    pts = [xy(*p) for p in points]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


USA = [(-124.7, 48.4), (-123.0, 49.0), (-95.2, 49.0), (-95.2, 49.4), (-89.6, 48.0), (-84.8, 46.5), (-82.4, 43.0),
       (-79.0, 42.9), (-76.8, 43.6), (-74.7, 45.0), (-71.5, 45.0), (-70.0, 46.7), (-69.2, 47.4), (-67.8, 47.1),
       (-67.0, 45.0), (-70.2, 43.6), (-70.7, 42.6), (-70.0, 41.7), (-71.9, 41.3), (-73.9, 40.6), (-74.0, 39.0),
       (-75.1, 38.8), (-75.9, 37.2), (-75.5, 35.3), (-77.9, 33.9), (-79.2, 33.2), (-80.9, 32.0), (-81.4, 30.7),
       (-80.6, 28.4), (-80.0, 26.7), (-80.4, 25.2), (-81.2, 25.2), (-81.8, 26.7), (-82.7, 28.0), (-83.0, 29.1),
       (-84.3, 30.0), (-85.4, 29.7), (-86.5, 30.4), (-88.5, 30.4), (-89.6, 30.2), (-89.4, 29.0), (-90.8, 29.1),
       (-93.8, 29.7), (-94.8, 29.3), (-97.2, 27.6), (-97.4, 25.9), (-99.1, 26.4), (-101.4, 29.8), (-103.0, 29.0),
       (-104.5, 29.6), (-106.5, 31.8), (-108.2, 31.3), (-111.1, 31.3), (-114.8, 32.5), (-117.1, 32.5),
       (-118.4, 33.9), (-120.6, 34.6), (-121.9, 36.6), (-122.5, 37.8), (-123.8, 39.6), (-124.4, 40.4),
       (-124.2, 42.0), (-124.0, 44.6), (-124.0, 46.3)]

AFRICA = [(-5.9, 35.8), (-1.9, 35.1), (3.0, 36.8), (9.8, 37.3), (11.1, 36.9), (10.2, 34.4), (11.1, 33.2), (15.2, 32.4),
          (19.0, 30.3), (20.1, 32.0), (23.0, 32.6), (25.2, 31.6), (29.9, 31.2), (32.3, 31.3), (32.6, 29.9),
          (33.5, 27.5), (35.5, 23.9), (37.2, 21.0), (37.2, 19.6), (38.6, 17.9), (39.5, 15.5), (41.7, 13.4),
          (43.3, 11.9), (44.5, 10.4), (51.3, 11.8), (51.2, 10.4), (50.1, 8.0), (49.0, 6.0), (46.6, 3.3), (43.5, 0.3),
          (42.0, -0.9), (40.1, -3.3), (39.3, -6.8), (40.5, -10.5), (40.6, -15.0), (37.0, -17.5), (34.8, -19.8),
          (35.5, -22.0), (35.5, -24.0), (32.6, -25.9), (32.9, -28.5), (31.0, -29.9), (27.9, -33.0), (25.6, -34.0),
          (22.0, -34.2), (20.0, -34.8), (18.4, -34.3), (18.0, -32.8), (16.5, -28.6), (14.5, -22.9), (11.8, -17.3),
          (12.3, -13.5), (13.2, -8.8), (12.2, -5.9), (9.6, -2.5), (9.3, 0.4), (9.7, 3.9), (8.5, 4.6), (6.0, 4.3),
          (3.4, 6.4), (1.2, 6.1), (-1.9, 4.8), (-4.0, 5.2), (-7.5, 4.4), (-10.8, 6.5), (-13.2, 8.5), (-15.0, 10.8),
          (-16.7, 12.4), (-17.5, 14.7), (-16.5, 16.0), (-16.0, 18.0), (-17.0, 21.0), (-16.0, 23.7), (-14.5, 26.1),
          (-13.0, 27.7), (-9.8, 29.9), (-9.6, 30.4), (-8.6, 33.3), (-6.8, 34.0)]

MADAGASCAR = [(49.3, -12.0), (50.5, -15.3), (49.6, -17.5), (47.3, -24.9), (45.2, -25.6), (43.7, -23.4), (44.0, -20.5),
              (44.4, -16.2), (46.5, -15.7), (48.0, -13.5)]

WILMINGTON = (-75.55, 39.74)

# Axe de la Double Voie, dans le repère de la carte : Wilmington → l'Atlantique → l'Afrique de l'Ouest → l'intérieur.
U, R = 4, 60
ROUTE_START, ROUTE_HEADING = xy(*WILMINGTON), 0
ROUTE = [("L", 260), ("A", 90), ("L", 200), ("A", -90), ("L", 425), ("A", 90), ("L", 300)]


def axis(offset):
    """Tracé parallèle à l'axe de la route, décalé vers la gauche (négatif) ou la droite du sens de marche."""
    (x, y), h = ROUTE_START, math.radians(ROUTE_HEADING)
    nx, ny = -math.sin(h), math.cos(h)
    d = [f"M{x + nx * offset:.1f} {y + ny * offset:.1f}"]
    for kind, val in ROUTE:
        if kind == "L":
            x, y = x + math.cos(h) * val, y + math.sin(h) * val
            d.append(f"L{x + nx * offset:.1f} {y + ny * offset:.1f}")
        else:
            s = 1 if val > 0 else -1
            cx, cy = x + nx * R * s, y + ny * R * s
            a = math.atan2(y - cy, x - cx) + s * math.pi / 2
            x, y = cx + R * math.cos(a), cy + R * math.sin(a)
            h += math.radians(val)
            nx, ny = -math.sin(h), math.cos(h)
            rad = R - s * offset
            d.append(f"A{rad:.1f} {rad:.1f} 0 0 {1 if s > 0 else 0} {x + nx * offset:.1f} {y + ny * offset:.1f}")
    return " ".join(d)


def graticule():
    lines = []
    for lon in range(-120, 60, 15):
        x = xy(lon, 0)[0]
        lines.append(f"M{x:.1f} 0 V{H}")
    for lat in range(45, -45, -15):
        y = xy(0, lat)[1]
        lines.append(f"M0 {y:.1f} H{W}")
    eq = xy(0, 0)[1]
    return (f'<path class="grid" d="{" ".join(lines)}"/>'
            f'<path class="equator" d="M0 {eq:.1f} H{W}"/>')


def map_svg():
    from kit import lane_paths
    wx, wy = xy(*WILMINGTON)
    ribbon = t("AMERIBRIDGE UNIVERSITY · AMERICAN UNIVERSITY · WILMINGTON, DELAWARE · ONLINE, WHEREVER YOU STUDY",
               "AMERIBRIDGE UNIVERSITY · UNIVERSITÉ AMÉRICAINE · WILMINGTON, DELAWARE · EN LIGNE, OÙ QUE VOUS ÉTUDIEZ")
    return f'''<svg class="ab-map" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">
<defs><pattern id="ab-dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="1.7"/></pattern>
<path id="ab-ribbon" d="{axis(-24)}"/></defs>
<g class="ab-geo">{graticule()}
<path class="land us" d="{outline(USA)}"/>
<path class="land af" d="{outline(AFRICA)} {outline(MADAGASCAR)}"/></g>
<g class="ab-route">{lane_paths(ROUTE_START, ROUTE_HEADING, ROUTE, U, R)}</g>
<text class="ab-ribbon"><textPath href="#ab-ribbon" startOffset="2%">{ribbon}</textPath></text>
<g class="ab-pin" transform="translate({wx:.1f} {wy:.1f})"><circle class="ring" r="22"/><circle class="dot" r="7"/></g>
<text class="ab-label pin" x="{wx - 16:.1f}" y="{wy + 46:.1f}" text-anchor="end">WILMINGTON, DELAWARE</text>
<text class="ab-label pin sub" x="{wx - 16:.1f}" y="{wy + 66:.1f}" text-anchor="end">39.74° N · 75.55° W</text>
<text class="ab-label sea" x="{xy(-62, 0)[0]:.1f}" y="{xy(0, 17)[1]:.1f}">{t("ATLANTIC OCEAN", "OCÉAN ATLANTIQUE")}</text>
<text class="ab-label af-name" x="{xy(22, 0)[0]:.1f}" y="{xy(0, 24)[1]:.1f}">{t("AFRICA", "AFRIQUE")}</text>
</svg>'''


def words(text, start=0):
    """Chaque mot dans son masque, pour une apparition mot à mot."""
    out = []
    for i, w in enumerate(text.split(" ")):
        out.append(f'<span class="w"><span style="--i:{start + i}">{w}</span></span>')
    return " ".join(out)


def about_section():
    line1 = t("An American university.", "Une université américaine.")
    line2 = t("A global vision.", "Une vision internationale.")
    facts = [
        (t("Based in", "Siège"), t("Wilmington, Delaware, U.S.", "Wilmington, Delaware, États-Unis")),
        (t("Registration", "Registre"), t(f"State of Delaware, file no. {DE_FILE_NUMBER}", f"État du Delaware, n° {DE_FILE_NUMBER}")),
        (t("Programs", "Diplômes"), t("Certificates · Master’s · Doctorate", "Certificats · Master · Doctorat")),
        (t("Fields", "Domaines"), t("Public health · Health sciences · Research", "Santé publique · Sciences de la santé · Recherche")),
        (t("Format", "Format"), t("Online, from where you are", "En ligne, depuis chez vous")),
        (t("First step", "Première étape"), t("English and academic preparation", "Préparation linguistique et académique")),
    ]
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    people = [
        ("c-grant-writing-t", "a", t("A woman working on her laptop and papers at night", "Une femme travaille de nuit sur son ordinateur et ses documents")),
        ("c-research-methods-t", "b", t("A researcher in a lab coat at her bench", "Une chercheuse en blouse à sa paillasse")),
        ("c-leadership-t", "c", t("A health professional speaking at a conference", "Une professionnelle de santé intervient lors d’une conférence")),
    ]
    widths = (640, 1080)
    figs = "".join(
        f'<figure class="ab-face {k}">{img(n, widths if k == "a" else (640,), "(max-width: 999px) 44vw, 18vw", alt)}</figure>'
        for n, k, alt in people)
    return f'''<section class="about-ab navy" id="about" aria-labelledby="about-title">
<div class="ab-stage">
<div class="ab-world"><div class="ab-cam">{map_svg()}</div>
<div class="ab-faces">{figs}</div></div>
<div class="ab-copy">
<h2 id="about-title"><span class="l1">{words(line1)}</span> <em class="l2">{words(line2)}</em></h2>
<div class="ab-text ab-body"><p class="lead">{t("AmeriBridge University is an American online university, based in Wilmington, Delaware. Its vision: to connect American-style education with international learners, especially in health sciences, public health and research.",
                   "AmeriBridge University est une université américaine en ligne, basée à Wilmington, dans le Delaware. Sa vision : relier l’enseignement à l’américaine et les apprenants du monde entier, en particulier en sciences de la santé, santé publique et recherche.")}</p></div>
<div class="ab-info ab-body reveal"><span class="ab-link" aria-hidden="true"><i></i><b></b></span>
<dl class="ab-facts">{dl}</dl></div>
<div class="actions ab-cta ab-body"><a class="btn" href="{url("about.html")}">{t("Discover AmeriBridge", "Découvrir AmeriBridge (en anglais)")}</a></div>
</div>
</div></section>'''
