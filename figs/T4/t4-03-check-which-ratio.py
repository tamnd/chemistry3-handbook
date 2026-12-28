"""T4, Chapter 3, check of Section 1. Three gases as molecules in boxes."""

import random

from _t4_03 import FULL, figure, page, panel, pt

H = 2.0
BOXES = {"A": (4, 4), "B": (3, 6), "C": (2, 6)}               # CO and H2, invented


@figure("t4-03-check-which-ratio", size=(FULL, H), kind="particles",
        alt="Three boxes with molecules, invented. Box A has four carbon monoxide and four hydrogen. Box B has three carbon monoxide and six hydrogen. Box C has two carbon monoxide and six hydrogen.")
def way(c):
    page(c, FULL, H)
    for k, (name, (co, h2)) in enumerate(BOXES.items()):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.1, x + 4.25, 4.95, "Gas " + name)
        luck = random.Random(5 + k)
        what = ["CO"] * co + ["H2"] * h2
        luck.shuffle(what)
        for i, m in enumerate(what):
            pt.molecule(c, (x + 0.8 + 1.32 * (i % 3) + luck.uniform(-0.12, 0.12), 3.65 - 1.25 * (i // 3) + luck.uniform(-0.1, 0.1)), m, r=0.24, turn=luck.uniform(0, 180))
