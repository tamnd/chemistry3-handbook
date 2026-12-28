"""T4, Chapter 4, Section 1. Air is full of nitrogen, and a root can use none of it."""

import random

from _t4_04 import FULL, figure, page, panel, pt, tint, words

H = 2.35


@figure("t4-04-nitrogen-that-nobody-can-eat", size=(FULL, H), kind="particles",
        alt="Left, a box of air with 39 nitrogen molecules, 10 oxygen molecules and one argon atom. Right, the three bonds between the two atoms of nitrogen beside the three single bonds of ammonia. A root can take up the nitrogen of ammonia and of its salts, and not that of the air.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 7.9, 5.85, "Fifty particles of dry air")
    rnd = random.Random(4)
    kinds = ["N2"] * 39 + ["O2"] * 10 + ["Ar"]
    rnd.shuffle(kinds)
    for k, what in enumerate(kinds):
        x, y = 0.75 + 0.72 * (k % 10), 4.85 - 0.84 * (k // 10)
        p = x + rnd.uniform(-0.06, 0.06), y + rnd.uniform(-0.1, 0.1)
        if what == "Ar":
            c.circle(p, 0.2, color="#6D28D9", width=1.0, fill=tint("#6D28D9", 0.6))
        else:
            pt.molecule(c, p, what, r=0.17, turn=rnd.uniform(0, 180))
    words(c, 4.0, 0.55, "39 nitrogen, 10 oxygen, 1 argon")
    panel(c, 8.1, 3.05, 13.35, 5.85, "nitrogen of the air")
    pt.molecule(c, (9.2, 4.2), "N2", r=0.36)
    words(c, 10.15, 4.2, ["three bonds", "between two atoms"], pos="right")
    panel(c, 8.1, 0.1, 13.35, 2.9, "nitrogen of a fertilizer")
    pt.molecule(c, (9.2, 1.25), "NH3", r=0.36)
    words(c, 10.15, 1.25, ["one bond", "to each H atom"], pos="right")
