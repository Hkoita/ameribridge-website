"""Reprend les textes des anciennes pages (branche main) dans src/content/*.json. À lancer une seule fois.

    python3 src/extract.py

Les fichiers JSON deviennent ensuite la source : on les corrige à la main.
"""
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from pages_inner import PROGRAM_PAGES

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/content"
KEEP = {"h1", "h2", "h3", "h4", "p", "li"}
SKIP = {"script", "style", "svg", "a", "button", "form", "select"}
# Titres de sections retirées : appels à candidater, anciennes dates, FAQ obsolètes.
DROP_SECTION = re.compile(r"ready|apply|faq|frequently|interested|september 2026|how to apply|admission & access|admission & tuition", re.I)
# Phrases retirées : dates dépassées, inscriptions ou paiements qui n'existent pas.
DROP_LINE = re.compile(
    r"september 2026|enrollment|expression of interest|(winter|fall|spring|summer) 20\d\d|apply now|apply online|"
    r"paypal|register your interest|download program|application fee|pay the|lms access instructions", re.I)


class Reader(HTMLParser):
    def __init__(self, keep_links):
        super().__init__()
        self.blocks, self.tag, self.buf, self.skip = [], None, "", 0
        self.skipped = SKIP - ({"a"} if keep_links else set())

    def handle_starttag(self, tag, attrs):
        if tag in self.skipped:
            self.skip += 1
        elif tag in KEEP and not self.skip:
            self.flush()
            self.tag = tag
        elif tag == "br":
            self.buf += " "

    def handle_endtag(self, tag):
        if tag in self.skipped:
            self.skip = max(0, self.skip - 1)
        elif tag == self.tag:
            self.flush()

    def handle_data(self, data):
        if self.tag and not self.skip:
            self.buf += data

    def flush(self):
        text = " ".join(self.buf.split())
        if self.tag and text:
            self.blocks.append((self.tag, text))
        self.tag, self.buf = None, ""


def old(slug):
    raw = subprocess.check_output(["git", "show", f"correctif-contact:{slug}.html"], cwd=ROOT, text=True)
    raw = raw[raw.index("</nav>") + 6:raw.index("<footer")]
    return re.sub(r"<!--.*?-->", "", raw, flags=re.S)


def extract(slug, legal=False, only=None):
    reader = Reader(keep_links=legal)
    reader.feed(old(slug))
    reader.flush()
    lead, sections, current, seen_h1 = "", [], {"title": "", "blocks": []}, False
    for tag, text in reader.blocks:
        if tag == "h1":
            seen_h1 = True
        elif tag == "h2":
            sections.append(current)
            current = {"title": text, "blocks": []}
        elif seen_h1 and not lead and tag == "p" and len(text) > 60:
            lead = text
        else:
            current["blocks"].append((tag, text))
    sections.append(current)
    if not legal:
        for s in sections:
            s["blocks"] = [(g, x) for g, x in s["blocks"] if not DROP_LINE.search(x) and (len(x) > 2)]
        sections = [s for s in sections if s["title"] and s["blocks"] and not DROP_SECTION.search(s["title"])]
    if only:
        sections = [s for s in sections if only.search(s["title"])]
    return {"lead": lead, "sections": [s for s in sections if s["title"] or s["blocks"]]}


def main():
    OUT.mkdir(exist_ok=True)
    jobs = {slug: {} for slug in PROGRAM_PAGES}
    jobs["admissions"] = {"only": re.compile(r"conditions|documents|phd|interview|evaluated|technology|credit|disabilit", re.I)}
    jobs["privacy-policy"] = {"legal": True}
    for slug, options in jobs.items():
        data = extract(slug, **options)
        (OUT / f"{slug}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
        print(f"{slug}: {len(data['sections'])} sections, {sum(len(s['blocks']) for s in data['sections'])} blocs"
              f"{'' if data['lead'] else '  (sans chapeau)'}")


if __name__ == "__main__":
    main()
