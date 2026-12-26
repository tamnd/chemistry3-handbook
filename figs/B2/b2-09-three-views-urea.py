"""B2, Chapter 9: three views urea."""

import random

from _b2_09 import GREY, INK, METAL, NITROGEN, WATER, molecule, page, words
from chb.figlib import FULL, figure


@figure("b2-09-three-views-urea", size=(FULL, 2.15), aspect="auto", kind="three-views",
        alt="Three panels. A small heap of white grains beside a glass of clear water. The formula of urea, with a carbon atom, a "
            "double-bonded O and two NH2 groups. The count of a day in an example, 70 grams of protein, 11.2 grams of nitrogen and "
            "24 grams of urea.")
def three_views_urea(c):
    page(c, FULL, 2.15)
    for k, t in enumerate(("what you see", "the molecule", "the count of a day")):
        x = 0.25 + 4.4 * k
        c.rounded_rect(x, 0.2, x + 4.15, 4.75, 0.15, color=METAL, width=0.8, fill="white")
        words(c, x + 2.07, 5.05, t, GREY)
    r = random.Random(4)
    for k in range(70):
        h = 1.15 * r.random() ** 1.6
        x = 1.45 + (1 - h / 1.3) * (r.random() - 0.5) * 1.9
        c.polygon([(x, 1.2 + h), (x + 0.13, 1.23 + h), (x + 0.12, 1.36 + h), (x - 0.02, 1.33 + h)], fill="white", color=GREY, width=0.6)
    c.segment((0.4, 1.17), (2.5, 1.17), color=INK, width=1.0)
    c.polygon([(2.85, 1.17), (4.0, 1.17), (4.0, 2.6), (2.85, 2.6)], fill=WATER, color=None)
    c.path([(2.85, 3.0), (2.85, 1.17), (4.0, 1.17), (4.0, 3.0)], color=INK, width=1.2)
    words(c, 1.45, 0.72, "white grains")
    words(c, 3.42, 0.72, "in water")
    molecule(c, (5.75, 2.2), "NC(=O)N", [(0, 0), (1, 0.5), (1, 1.5), (2, 0)], 1.05, [(1, NITROGEN), (4, NITROGEN)])
    words(c, 6.7, 0.72, "two N, one C, one O")
    for k, (a, b) in enumerate((("protein", "70 g"), ("nitrogen", "11.2 g"), ("urea", "24 g"))):
        words(c, 9.4, 3.9 - 1.05 * k, a, NITROGEN if k == 1 else "ink", "right")
        words(c, 12.9, 3.9 - 1.05 * k, b, NITROGEN if k == 1 else "ink", "left")
        if k < 2:
            c.arrow((11.4, 3.6 - 1.05 * k), (11.4, 3.15 - 1.05 * k), color=METAL, width=1.0)
    words(c, 11.1, 0.72, "computed, an example")
