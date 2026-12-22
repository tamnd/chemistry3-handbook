"""Shared by two figures of F4 Chapter 13: the word for lead in 34 countries, the borders on land between them, and our
sorting by ear. The places on the page follow the map roughly. The words are those of data/F4/element-names."""

import csv
import math

from _f4_world import COUNT, MARK, MINUS, PLUS, STRUT, VIOLET, page, tint

W, H = 1.46, 0.58
# country: (column, row from the top, word, code of the language, family; a number of its own for a word without a family)
PLACES = {
    "IS": (0, 0, "blý", "is", "blei"), "NO": (2.6, -0.02, "bly", "nb", "blei"), "SE": (3.33, 1.05, "bly", "sv", "blei"),
    "FI": (4.49, 1.01, "lyijy", "fi", 1), "EE": (5.5, 1.56, "plii", "et", 2), "LV": (4.62, 2.52, "svins", "lv", "svin"),
    "LT": (4.22, 3.42, "švinas", "lt", "svin"), "RU": (7.01, 1.27, "свинец", "ru", "svin"), "BY": (5.7, 3.7, "свінец", "be", "svin"),
    "PL": (4.09, 4.31, "ołów", "pl", "olovo"), "UA": (6.5, 4.75, "свинець", "uk", "svin"), "IE": (0, 2.6, "luaidhe", "ga", "lead"),
    "GB": (1.02, 2.55, "lead", "en", "lead"), "DK": (2.6, 1.95, "bly", "da", "blei"), "NL": (1.74, 3.45, "lood", "nl", "lead"),
    "DE": (2.8, 3.55, "Blei", "de", "blei"), "FR": (1.2, 4.9, "plomb", "fr", "plumb"), "ES": (0.78, 6.4, "plomo", "es", "plumb"),
    "PT": (0, 7.6, "chumbo", "pt", "plumb"), "CZ": (3.46, 5.21, "olovo", "cs", "olovo"), "AT": (2.44, 5.95, "Blei", "de", "blei"),
    "SK": (4.63, 5.3, "olovo", "sk", "olovo"), "HU": (4.35, 6.25, "ólom", "hu", "olovo"), "SI": (2.7, 6.85, "svinec", "sl", "svin"),
    "HR": (3.72, 7.44, "olovo", "hr", "olovo"), "IT": (1.6, 7.3, "piombo", "it", "plumb"), "BA": (3.94, 8.36, "olovo", "bs", "olovo"),
    "RS": (4.8, 7.25, "олово", "sr", "olovo"), "RO": (5.75, 6.05, "plumb", "ro", "plumb"), "BG": (6.1, 7.4, "олово", "bg", "olovo"),
    "MK": (5.25, 8.3, "олово", "mk", "olovo"), "AL": (4.74, 9.26, "plumbi", "sq", "plumb"), "GR": (5.85, 9.2, "μόλυβδος", "el", 3),
    "TR": (6.95, 8.6, "kurşun", "tr", 4)}
BORDERS = ("PT-ES ES-FR FR-DE FR-IT IT-AT IT-SI DE-DK DE-NL DE-PL DE-CZ DE-AT AT-CZ AT-SK AT-HU AT-SI CZ-PL CZ-SK SK-PL SK-HU SK-UA "
           "HU-SI HU-HR HU-RS HU-RO HU-UA SI-HR HR-BA HR-RS BA-RS RS-RO RS-BG RS-MK RO-BG RO-UA BG-MK BG-GR BG-TR MK-AL MK-GR AL-GR "
           "GR-TR PL-UA PL-BY PL-LT PL-RU LT-LV LT-BY LT-RU LV-EE LV-RU LV-BY EE-RU BY-UA BY-RU UA-RU RU-FI RU-NO NO-SE NO-FI SE-FI GB-IE")
BORDERS = [tuple(b.split("-")) for b in BORDERS.split()]
HUES = {"plumb": PLUS, "blei": MARK, "olovo": COUNT, "svin": VIOLET, "lead": MINUS}
SHARED = [(a, b) for a, b in BORDERS if PLACES[a][4] == PLACES[b][4]]
assert (len(PLACES), len(BORDERS), len(SHARED)) == (34, 61, 27)
with open("data/F4/element-names/extract/names.csv", newline="", encoding="utf-8") as f:
    LEAD = {r["code"]: r["name"].lower() for r in csv.DictReader(f) if r["element"] == "lead"}
assert not [k for k, v in PLACES.items() if LEAD[v[3]] != v[2].lower()], [(k, LEAD[v[3]]) for k, v in PLACES.items() if LEAD[v[3]] != v[2].lower()]


def at(k):
    u, v = PLACES[k][:2]
    return 0.9 + 1.67 * u, 8.72 - 0.89 * v


def _near(p, a, b):
    """The distance of a point from the line between two others, with the box taken as wide as it is high."""
    s = H / W
    p, a, b = (p[0] * s, p[1]), (a[0] * s, a[1]), (b[0] * s, b[1])
    d = (b[0] - a[0], b[1] - a[1])
    t = max(0, min(1, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)))
    return math.dist(p, (a[0] + t * d[0], a[1] + t * d[1]))


BAD = [(a, b, k) for a, b in BORDERS for k in PLACES if k not in (a, b) and _near(at(k), at(a), at(b)) < 0.32]
assert not BAD, BAD


def lead_map(c, sorted_by_ear):
    page(c, 5.3, 3.6)
    for a, b in BORDERS:
        same = sorted_by_ear and (a, b) in SHARED
        c.segment(at(a), at(b), color=HUES[PLACES[a][4]] if same else "muted", width=4.0 if same else 0.8)
    for k, (_, _, word, _, family) in PLACES.items():
        (x, y), hue = at(k), HUES.get(family) if sorted_by_ear else None
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.08, fill=tint(hue, 0.72) if hue else "white", color=hue or "ink", width=0.9)
        c.text((x, y), STRUT + word, box=(1.3, 0.4))


__all__ = ["BORDERS", "PLACES", "SHARED", "lead_map"]
