"""P2, Chapter 13, fig:sea-misconception-count. Three gas molecules meet five carbonates: the wrong box and the right one."""

import random

from _p2_13 import BICARB, CARB, GAS, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LOOK = {"CO2": (GAS, "CO2"), "CO3^2-": (CARB, "CO3^2-"), "HCO3-": (BICARB, "HCO3-")}
CHARGE = {"CO2": 0, "CO3^2-": -2, "HCO3-": -1}
BEFORE = {"CO3^2-": 5, "CO2": 3}
RIGHT = {"CO3^2-": 2, "HCO3-": 6}
WRONG = {"CO3^2-": 8}


def total(box):
    return sum(n * CHARGE[s] for s, n in box.items())


ch.conserved({"CO2": 1, "CO3^2-": 1, "H2O": 1}, {"HCO3-": 2})
assert [total(b) for b in (BEFORE, WRONG, RIGHT)] == [-10, -16, -10]
assert {sum(b.values()) for b in (BEFORE, WRONG, RIGHT)} == {8}


def box(c, x0, y0, contents, seed):
    c.rounded_rect(x0, y0, x0 + 4.1, y0 + 3.6, 0.08, width=0.8)
    places = [(x0 + 0.75 + 1.3 * i, y0 + 0.65 + 1.15 * j) for i in range(3) for j in range(3)]
    kinds = [s for s, n in contents.items() for _ in range(n)]
    random.Random(seed).shuffle(places)
    for (x, y), s in zip(places, kinds):
        colour, words = LOOK[s]
        c.circle((x, y), 0.53, n=40, color=colour, width=0.9, fill=tint(colour, 0.78))
        c.label((x, y), ch.tex(words), pos="center", size="tiny")


@figure("p2-13-misconception-count", size=(FULL, 1.95), kind="particles",
        alt="Three boxes. Before: five carbonate ions and three carbon dioxide molecules, ten minus charges. Box A: eight carbonate ions, "
            "sixteen minus charges. Box B: two carbonate ions and six hydrogencarbonate ions, ten minus charges.")
def misconception_count(c):
    for x, words, contents, seed in ((0, "before", BEFORE, 2), (5.9, "after: A", WRONG, 1), (10.6, "after: B", RIGHT, 5)):
        box(c, x, 0, contents, seed)
        c.text((x + 2.05, 3.95), words, pos="center")
    c.arrow((4.3, 1.8), (5.7, 1.8), width=1.2)
