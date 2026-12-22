"""F4, Chapter 13, fig:wor-element-map. The word for hydrogen on two maps. The words are in data/F4/element-names, the land is
data/F4/land-outline."""

import csv
from pathlib import Path

from _f4_world import CJK, COUNT, MARK, STRUT, VIOLET, land, page

from chb.figlib import FULL, figure

FILE = Path(__file__).resolve().parents[2] / "data/F4/element-names/extract/groups.csv"
with open(FILE, newline="", encoding="utf-8") as f:
    GROUP = {r["code"]: (r["name"], r["group"]) for r in csv.DictReader(f) if r["element"] == "hydrogen"}
GROUP["fr"] = ("hydrogène", "borrowed")
# code, longitude and latitude of the mark, and the side of the word
EUROPE = (("is", -18.5, 65, "right"), ("en", -2, 51.8, "left"), ("fr", 1.5, 46.5, "left"), ("es", -4, 39.6, "right"), ("it", 13, 42.8, "right"),
          ("de", 9.8, 50.3, "right"), ("nl", 5.2, 52.3, "above"), ("da", 9.4, 56.2, "left"), ("sv", 15, 61, "right"), ("fi", 27, 63.5, "right"),
          ("et", 25.8, 59, "right"), ("lv", 25.8, 57, "right"), ("lt", 24, 55.1, "right"), ("pl", 19.2, 52.5, "right"), ("cs", 15, 48.7, "right"),
          ("hu", 19.4, 46.6, "right"), ("uk", 31, 49.2, "right"), ("ru", 42.5, 60, "above"), ("el", 22, 39.6, "above"), ("tr", 32.5, 38.8, "right"))
ASIA = (("mn", 104, 47, "above"), ("zh", 108, 33, "above"), ("ko", 128, 36.3, "above"), ("ja", 138.5, 36.3, "below"))
FILL = {"water": MARK, "borrowed": "white", "fire": VIOLET, "light in weight": VIOLET}
EDGE = {"water": MARK, "borrowed": COUNT, "fire": VIOLET, "light in weight": VIOLET}


def marks(c, at, rows, r=0.09):
    for code, lon, lat, side in rows:
        words, group = GROUP[code]
        p = at(lon, lat)
        c.circle(p, r, n=24, fill=FILL[group], color=EDGE[group], width=1.4)
        words = CJK % words if code in ("zh", "ja") else r"{\fontspec{UnBatang.ttf} %s}" % words if code == "ko" else words
        if side in ("above", "below"):
            c.text((p[0], p[1] + (0.3 if side == "above" else -0.3)), STRUT + words, color=EDGE[group])
        else:
            c.text((p[0] + (0.16 if side == "right" else -0.16), p[1]), STRUT + words, pos=side, gap=0, color=EDGE[group])


@figure("f4-13-element-map", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A map of Europe and one of East Asia with the word for hydrogen in 24 languages. Filled marks, a word with water: Iceland, the "
            "Netherlands, Germany, Sweden, Finland, Estonia, Latvia, Lithuania, Poland, Czechia, Ukraine, Russia, Mongolia, Korea and "
            "Japan. Open marks, a borrowed word: English, French, Spanish, Italian, Hungarian, Greek and Turkish. Violet marks: "
            "Danish and Chinese.")
def element_map(c):
    page(c, FULL, 2.95)
    at, high = land(c, 0.1, 0.1, 8.7, (-25, 50, 35, 69), 1.72)
    marks(c, at, EUROPE)
    at, h = land(c, 9.0, 0.1, 4.36, (90, 147, 20, 54), 1.3)
    marks(c, at, ASIA)
    for k, (words, group) in enumerate((("water (in Swedish: wet)", "water"), ("borrowed from French", "borrowed"), ("another idea", "fire"))):
        y = 6.6 - 0.62 * k
        c.circle((9.25, y), 0.1, n=24, fill=FILL[group], color=EDGE[group], width=1.4)
        c.text((9.5, y), STRUT + words, pos="right", gap=0, color=EDGE[group])
