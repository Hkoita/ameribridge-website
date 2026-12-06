"""Prépare les images du site à partir des photos de la bibliothèque (lecture seule).

Chaque grande image existe en deux calques alignés au pixel près : le fond et la personne
détourée. Les deux voies (SVG, calculées par build.py dans le même repère) passent entre les deux.

    python3 src/art.py
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

SITE = Path(__file__).resolve().parent.parent
BIBLIO = SITE.parent / "_STUDIO/12_strategie_recrutement_V2/assets/photos/maitres"
OUT = SITE / "assets/img"
# Dossiers de recherche des photos des formations, dans l'ordre (tous en lecture seule).
SOURCES = [BIBLIO,
           SITE.parent / "_STUDIO/13_photos_site_programmes/originaux",
           SITE.parent / "_STUDIO/10_brochure/assets/photos/maitres",
           SITE.parent / "_STUDIO/10_brochure/assets/photos/originaux",
           SITE.parent / "_STUDIO/07_brand_book_v3/img/originaux"]
NAVY = (0, 31, 63)
Image.MAX_IMAGE_PIXELS = None

# nom, toile, largeur de la photo posée, x, y, fondus (bord, longueur en px)
HERO = {
    "hero-1": dict(src="enligne-nuit",
                   d=dict(w=1320, x=1080, y=0, fades=[("left", 520)]),
                   m=dict(w=1080, x=0, y=0, fades=[("bottom", 520)])),
    "hero-2": dict(src="regard",
                   d=dict(w=2400, x=420, y=-130, fades=[("left", 800)]),
                   m=dict(w=2025, x=-531, y=0, fades=[("bottom", 460)])),
    "hero-3": dict(src="horizon",
                   d=dict(w=2600, x=330, y=-110, fades=[("left", 1100)], dim=.12),
                   m=dict(w=2025, x=-452, y=0, fades=[("bottom", 520)])),
    "hero-4": dict(src="pont",
                   d=dict(w=1340, x=1060, y=-600, fades=[("left", 620)], dim=.10),
                   m=dict(w=1300, x=-220, y=-551, fades=[("bottom", 520)])),
}
DESKTOP, MOBILE = (2400, 1350), (1080, 1350)


def ramp(size, edge, length, start, extent):
    """Masque 0→255 depuis le bord de la photo posée (en coordonnées de toile)."""
    w, h = size
    horizontal = edge in ("left", "right")
    n = w if horizontal else h
    values = []
    for i in range(n):
        d = {"left": i - start, "right": start + extent - i,
             "top": i - start, "bottom": start + extent - i}[edge]
        t = max(0.0, min(1.0, d / length))
        values.append(int(255 * t * t * (3 - 2 * t)))
    line = Image.new("L", (n, 1))
    line.putdata(values)
    return line.resize(size) if horizontal else line.transpose(Image.Transpose.ROTATE_270).resize(size)


def compose(src, size, w, x, y, fades=(), dim=0):
    photo = Image.open(BIBLIO / f"{src}.jpg").convert("RGB")
    h = round(photo.height * w / photo.width)
    photo = photo.resize((w, h), Image.Resampling.LANCZOS)
    cut = Image.open(BIBLIO / f"{src}-cut.png").convert("RGBA")
    alpha = cut.getchannel("A").resize((w, h), Image.Resampling.LANCZOS)

    canvas = Image.new("RGB", size, NAVY)
    placed = Image.new("RGB", size, NAVY)
    placed.paste(photo, (x, y))
    mask = Image.new("L", size, 0)
    mask.paste(255, (x, y, x + w, y + h))
    for edge, length in fades:
        start, extent = (x, w) if edge in ("left", "right") else (y, min(h, size[1] - y))
        mask = ImageChops.multiply(mask, ramp(size, edge, length, start, extent))
    canvas.paste(placed, (0, 0), mask)
    if dim:
        canvas = Image.blend(canvas, Image.new("RGB", size, NAVY), dim)

    full_alpha = Image.new("L", size, 0)
    full_alpha.paste(alpha, (x, y))
    # La personne suit les mêmes fondus que le fond : aucune frange entre les deux calques.
    full_alpha = ImageChops.multiply(full_alpha, mask)
    person = canvas.convert("RGBA")
    person.putalpha(full_alpha)
    return canvas, person


def save(im, name, widths, q=74):
    for width in widths:
        out = im if width >= im.width else im.resize(
            (width, round(im.height * width / im.width)), Image.Resampling.LANCZOS)
        out.save(OUT / f"{name}-{width}.webp", "WEBP", quality=q, method=6)


def find(name):
    for folder in SOURCES:
        if (folder / name).exists():
            return folder / name
    raise FileNotFoundError(name)


def crop(src, ratio, focus=(.5, .5), suffix=".jpg"):
    im = Image.open(find(f"{src}{suffix}"))
    im = im.convert("RGBA" if suffix.endswith("png") else "RGB")
    w, h = im.size
    cw, ch = (round(h * ratio), h) if w / h > ratio else (w, round(w / ratio))
    x = min(max(round(w * focus[0] - cw / 2), 0), w - cw)
    y = min(max(round(h * focus[1] - ch / 2), 0), h - ch)
    return im.crop((x, y, x + cw, y + ch))


# Formations et catégories : nom, source, point d'intérêt en largeur, puis en hauteur.
PROGRAM_ART = (
    ("c-english-2", "ecoute-ombres", (.5, .36), (.5, .4)),
    ("c-english-3", "veste-or", (.5, .46), (.5, .4)),
    ("c-research-methods", "labo-femme", (.6, .4), (.68, .5)),
    ("c-biostatistics", "statistiques", (.5, .5), (.56, .5)),
    ("c-epidemiology", "ville_12205149", (.52, .42), (.58, .45)),
    ("c-grant-writing", "redaction", (.5, .5), (.44, .5)),
    ("c-leadership", "leadership", (.36, .4), (.3, .4)),
    ("c-health-economy", "presentation-tableau", (.5, .5), (.73, .5)),
    ("c-health-policy", "politique-sante", (.5, .6), (.5, .55)),
    ("c-implementation", "soignante", (.5, .4), (.52, .45)),
    ("c-bioethics", "nuit", (.5, .38), (.5, .5)),
    ("c-ai", "ia-code", (.55, .45), (.68, .5)),
    ("c-cancer", "cancer-recherche", (.42, .4), (.3, .45)),
    ("c-pharmacology", "pharmacie", (.46, .45), (.45, .45)),
    ("c-microbiology", "colonies", (.55, .5), (.55, .5)),
    ("m-public-health", "visite", (.5, .5), (.56, .5)),
    ("m-genetics", "genetique", (.55, .4), (.64, .45)),
    ("m-microbiology", "microscope", (.65, .5), (.68, .5)),
    ("d-phd", "fenetre", (.4, .55), (.36, .6)),
    ("k-certificate", "equipe-sante", (.5, .5), (.46, .45)),
    ("k-masters", "profil", (.5, .34), (.52, .4)),
    ("k-doctoral", "tube", (.5, .45), (.52, .45)),
    ("k-english", "ecouteurs-cahier", (.5, .34), (.5, .4)),
)
# Personnes détourées, pour faire passer les voies derrière elles dans les cartes.
CUTOUTS = ("k-masters", "k-english")


def program_art():
    for name, src, wide, tall in PROGRAM_ART:
        save(crop(src, 3 / 2, wide), f"{name}-w", (800, 1600), q=72)
        save(crop(src, 4 / 5, tall), f"{name}-t", (640, 1080), q=72)
        if name in CUTOUTS:
            save(crop(src, 4 / 5, tall, suffix="-cut.png"), f"{name}-t-cut", (640, 1080), q=80)
        print(name)


def og_image():
    bg = Image.open(OUT / "hero-1-d-1600.webp").convert("RGB").resize((1200, 675)).crop((0, 20, 1200, 650))
    d = ImageDraw.Draw(bg)
    fonts = Path.home() / "Library/Fonts"
    big = ImageFont.truetype(str(fonts / "Outfit-ExtraBold.ttf"), 92)
    mid = ImageFont.truetype(str(fonts / "Outfit-Medium.ttf"), 34)
    d.text((64, 150), "Learn English", font=big, fill="white")
    d.text((64, 250), "online.", font=big, fill=(242, 187, 38))
    d.text((64, 396), "AmeriBridge University", font=mid, fill="white")
    d.text((64, 440), "Next session: January 18, 2027", font=mid, fill=(143, 208, 222))
    d.rectangle((0, 540, 1200, 567), fill=(0, 137, 170))
    d.rectangle((0, 574, 1200, 587), fill=(242, 187, 38))
    bg.save(OUT / "share.jpg", "JPEG", quality=86)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, spec in HERO.items():
        for key, size, widths in (("d", DESKTOP, (1600, 2400)), ("m", MOBILE, (720, 1080))):
            bg, person = compose(spec["src"], size, **spec[key])
            save(bg, f"{name}-{key}", widths)
            save(person, f"{name}-{key}-cut", widths, q=80)
        print(name)
    # Photographies éditoriales (calques alignés quand la personne passe devant les voies)
    for name, src, ratio, focus, widths, layered in (
        ("learner", "etudiante-cahiers-net", 4 / 5, (.5, .38), (640, 1080), True),
        ("speaker", "presentation-tableau", 3 / 2, (.5, .5), (800, 1600), False),
        ("night", "nuitcours", 4 / 5, (.45, .6), (640, 1080), False),
        ("bridge", "pontaerien", 16 / 9, (.5, .5), (800, 1600, 2400), False),
        ("smile", "sourire-lunettes", 4 / 5, (.5, .3), (640, 1080), True),
        ("closing", "sourire", 4 / 5, (.5, .3), (640, 1080), True),
        ("research", "labo-femme", 3 / 2, (.6, .4), (800, 1600), False),
        ("microscope", "microscope", 3 / 2, (.65, .5), (800, 1600), False),
        ("care", "visite", 3 / 2, (.5, .5), (800, 1600), False),
        ("listen", "ecoute-ombres", 4 / 5, (.5, .4), (640, 1080), False),
    ):
        save(crop(src, ratio, focus), name, widths)
        if layered:
            save(crop(src, ratio, focus, suffix="-cut.png"), f"{name}-cut", widths, q=80)
        print(name)
    program_art()
    og_image()


if __name__ == "__main__":
    main()
