#!/usr/bin/env python3
"""Draw eight words of the glossary in English and Arabic with the law or service each comes from, from data/glossary.csv.

    python3 tools/build_chart.py           # writes img/words.svg and img/words-dark.svg
    python3 tools/build_chart.py --check   # fails if the pictures are not what the tables give

Standard library only.
"""
import csv
import re
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = "'Helvetica Neue', Helvetica, Arial, 'Noto Sans', 'Noto Sans Arabic', sans-serif"
THEMES = {
    "": {"surface": "#ffffff", "text": "#12263a", "soft": "#526777", "line": "#d5dee4", "main": "#0b7a99", "rest": "#8097a5"},
    "-dark": {"surface": "#0f1b2d", "text": "#eef4f7", "soft": "#a9bbc7", "line": "#2b3d52", "main": "#3fb0c6", "rest": "#64798a"},
}
WIDTH = 720


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def table(name):
    with open(os.path.join(ROOT, *name.split("/")), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


WORDS = ["title-deed", "off-plan", "escrow-account", "service-charge", "landlord", "tenant", "ejari", "usufruct"]


def source(r):
    """Law No. (8) of 2007, Article 2 -> Law 8/2007, Art. 2; a word no law defines gets the Land Department's name"""
    law = re.match(r"(Law|Decree) No\. \((\d+)\) of (\d+), Article (\d+)", r["defined_in"])
    return "%s %s/%s, Art. %s" % law.groups() if law else "Land Department"




def draw(theme):
    c = THEMES[theme]
    words = {r["id"]: r for r in table("data/glossary.csv")}
    top, step = 172, 62
    height = top + step * len(WORDS) + 52
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">'
           % (WIDTH, height, WIDTH, height, "Eight words of Dubai property in English and Arabic, with the law or office behind each"),
           '<rect width="%d" height="%d" rx="12" fill="%s"/>' % (WIDTH, height, c["surface"]),
           '<g font-family="%s">' % FONT]
    for y, line in ((58, "The words Dubai's property laws use,"), (96, "in English and in Arabic")):
        out.append('<text x="28" y="%d" font-size="30" font-weight="700" fill="%s">%s</text>' % (y, c["text"], line))
    out.append('<text x="28" y="126" font-size="21" fill="%s">Eight of the %d in the glossary, with the law or office behind each.</text>' % (c["soft"], len(words)))
    for i, key in enumerate(WORDS):
        r, y = words[key], top + step * i
        out.append('<path d="M28 %dH%d" stroke="%s"/>' % (y - 14, WIDTH - 28, c["line"]))
        out.append('<text x="28" y="%d" font-size="25" font-weight="600" fill="%s">%s</text>' % (y + 25, c["text"], esc(r["term_en"])))
        out.append('<text x="252" y="%d" font-size="19" fill="%s">%s</text>' % (y + 24, c["soft"], esc(source(r))))
        out.append('<text x="%d" y="%d" font-size="28" font-weight="600" text-anchor="start" direction="rtl" xml:lang="ar" fill="%s">%s</text>'
                   % (WIDTH - 28, y + 26, c["text"], esc(r["term_ar"])))
    out.append('<text x="28" y="%d" font-size="17" fill="%s">Taza from Dubai laws and Land Department pages</text>' % (height - 20, c["soft"]))
    out.append('<text x="%d" y="%d" font-size="17" font-weight="700" text-anchor="end" fill="%s">taza.ae</text>' % (WIDTH - 28, height - 20, c["text"]))
    return "\n".join(out + ["</g>", "</svg>"]) + "\n"



def main():
    stale = []
    for theme in THEMES:
        name = "img/words%s.svg" % theme
        path, svg = os.path.join(ROOT, name), draw(theme)
        if "--check" in sys.argv:
            with open(path, encoding="utf-8") as f:
                if f.read() != svg:
                    stale.append(name)
        else:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(svg)
    if stale:
        sys.exit("out of date, run python3 tools/build_chart.py: " + ", ".join(stale))
    print("img/words: " + ("up to date" if "--check" in sys.argv else "written"))


if __name__ == "__main__":
    main()
