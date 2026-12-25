"""B1, Chapter 7, fig:enz-slow. Half-lives in water without an enzyme, on an axis with steps of ten. radzicka1995, wolfenden2008, milo2015e."""

import math

from _b1 import RIGHT, STRUT, page, tint
from _b1_07 import GREY, HOUR, YEAR
from chb.figlib import FULL, figure

LIST = [("a phosphate on the way to DNA", 78e6, "78 million years"), ("another phosphate", 130e3, "130,000 years"), ("cane sugar", 440, "440 years"),
        ("a link of a protein", 400, "400 years")]
ROUND = 0.1                                                # s, one round of a common enzyme
TICKS = {1.0: "1 s", HOUR: "1 h", YEAR: "1 year", 1e3 * YEAR: "1000 years", 1e6 * YEAR: "a million years"}


@figure("b1-07-slow-reactions-list", size=(FULL, 2.6), kind="graph",
        alt="Four bars on an axis of time where each step is ten times longer. A link of a protein has a half-life of 400 years, cane sugar 440 years, a "
            "phosphate 130,000 years, and a phosphate on the way to the letters of DNA 78 million years. A green line at a tenth of a second marks one "
            "round of a common enzyme, ten steps and more to the left of all bars.")
def draw(c):
    page(c, FULL, 2.6)
    x0, unit, y = 1.35, 0.68, 1.35
    def at(t):
        return x0 + unit * math.log10(t)
    for k in range(-1, 17):
        c.segment((x0 + k * unit, y), (x0 + k * unit, y + 4.5), color="light", width=0.6)
    for t, name in TICKS.items():
        c.segment((at(t), y - 0.12), (at(t), y), color="ink", width=1.1)
        c.text((at(t), y - 0.12), STRUT + name, pos="below", gap=1)
    c.segment((x0 - 1.3 * unit, y), (x0 + 17 * unit, y), color="ink", width=1.0)
    c.text((x0 + 7.5 * unit, 0.3), STRUT + "half-life in water, each step ten times longer", color="mutedtext")
    for k, (name, years, words) in enumerate(LIST):
        low, end = y + 3.65 - 1.05 * k, at(years * YEAR)
        c.polygon([(x0 - unit, low - 0.18), (end, low - 0.18), (end, low + 0.18), (x0 - unit, low + 0.18)], fill=tint(GREY, 0.55), color=GREY, width=0.8)
        c.text((x0 - unit + 0.2, low + 0.42), STRUT + name, pos="right", gap=0)
        c.text((end - 0.1, low + 0.42), STRUT + words, pos="left", gap=0)
    c.segment((at(ROUND), y), (at(ROUND), y + 4.6), color=RIGHT, width=2.4)
    c.text((at(ROUND) - 0.3, y + 4.6), STRUT + "one round of a common enzyme", pos="above right", color=RIGHT, gap=2)
