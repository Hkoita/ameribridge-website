"""Génère les pages HTML du site.

    python3 src/build.py
"""
from pathlib import Path

import campaign
import catalog
import kit
import pages_academic
import pages_inner
import pages_landing
import pages_legal
import pages_main

ROOT = Path(__file__).resolve().parent.parent
kit.load_wa(ROOT / "assets/img/whatsapp.svg")


def write(path, text):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def main():
    write("server/campaign.js", campaign.server_module())
    pages = []
    for lang, folder in (("en", ""), ("fr", "fr/")):
        kit.set_lang(lang)
        write(folder + "index.html", pages_main.home())
        write(folder + "english-program.html", pages_main.english_program())
        write(folder + "apply.html", pages_main.apply_page())
        write(folder + "application-received.html", pages_main.application_received())
        pages += [folder, folder + "english-program.html", folder + "apply.html"]
        for name, make in {"privacy-policy.html": pages_inner.privacy, **pages_legal.PAGES}.items():
            write(folder + name, make())
        pages.append(folder + "privacy-policy.html")
        # Campagne Admissions 2027 : pages accessibles par leur lien seulement
        # (aucun lien depuis le site, absentes du sitemap, non indexées).
        base = folder + pages_landing.BASE
        for program, sub in pages_landing.VARIANTS.items():
            write(f"{base}/{sub}/index.html" if sub else f"{base}/index.html", pages_landing.landing(program))
        write(f"{base}/apply/index.html", pages_landing.funnel())
        write(f"{base}/confirmation/index.html", pages_landing.confirmation())
    kit.set_lang("en")
    inner = {"programs.html": pages_academic.programs, **pages_academic.CATEGORY_PAGES, "about.html": pages_inner.about,
             "admissions.html": pages_inner.admissions, "contact.html": pages_inner.contact,
             "photo-credits.html": pages_inner.credits}
    for name, make in inner.items():
        write(name, make())
        pages.append(name)
    for slug in catalog.BY_SLUG:
        write(f"{slug}.html", pages_academic.program_page(slug))
        pages.append(f"{slug}.html")
    write("404.html", pages_inner.not_found())
    # Ancienne adresse du programme : liens déjà partagés.
    write("english-program-september-2026.html",
          '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>English Program | AmeriBridge</title>'
          '<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/english-program.html">'
          f'<link rel="canonical" href="{kit.SITE_URL}/english-program.html"></head>'
          '<body><p><a href="/english-program.html">This page has moved: see the English preparation.</a></p></body></html>\n')
    urls = "".join(f"<url><loc>{kit.SITE_URL}/{p}</loc></url>\n" for p in pages)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {kit.SITE_URL}/sitemap.xml\n")
    print(f"{len(pages) + 2} pages écrites, campagne en mode « {campaign.MODE} »")


if __name__ == "__main__":
    main()
