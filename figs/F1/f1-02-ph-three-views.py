"""F1, Chapter 2, fig:lgs-ph-three-views. pH 3 and pH 5: two clear liquids, 100 ions against one, two numbers."""

import math
import random

from _f1_02 import RED, ruler

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

WET = "#7DB7DE"


@figure("f1-02-ph-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three panels. What you see: two glasses of clear liquid with a meter, one at 3.00 and one at 5.00. What the particles do: "
            "two squares of the same size, one with 100 dots for hydrogen ions and one with a single dot. What the symbols say: "
            "a concentration of ten to the minus 3 and ten to the minus 5 mol per litre, and a ruler with two steps between them.")
def ph_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    for x, words in ((2.6, "3.00"), (7.4, "5.00")):
        see.polygon([(x - 1.5, 1.0), (x + 1.5, 1.0), (x + 1.65, 4.2), (x - 1.65, 4.2)], fill=tint(WET, 0.75), color="none", width=0)
        see.path([(x - 1.8, 6.0), (x - 1.5, 1.0), (x + 1.5, 1.0), (x + 1.8, 6.0)], width=1.2)
        see.path([(x, 7.9), (x, 2.6)], width=2.4, color="muted")
        see.circle((x, 2.5), 0.22, fill="white", color="muted", width=1.0)
        see.rounded_rect(x - 1.45, 7.7, x + 1.45, 9.4, 0.2, fill="white", color="ink", width=1.0)
        see.text((x, 8.55), words, pos="center")
    rng = random.Random(3)
    for x0, n in ((0.5, 100), (5.3, 1)):
        do.polygon([(x0, 3.0), (x0 + 4.2, 3.0), (x0 + 4.2, 7.2), (x0, 7.2)], fill=tint(WET, 0.85), color="ink", width=0.9)
        dots = []
        while len(dots) < n:
            p = (x0 + rng.uniform(0.2, 4.0), 3.0 + rng.uniform(0.2, 4.0))
            if all(math.dist(p, q) > 0.29 for q in dots):
                dots.append(p)
        for p in dots:
            do.circle(p, 0.12, fill=RED, color="none", width=0)
        assert len(dots) == n
        do.label((x0 + 2.1, 8.1), (r"100\ \mathrm{H}^+" if n > 1 else r"1\ \mathrm{H}^+"), pos="center", color=RED)
    do.segment((0.5, 2.3), (4.7, 2.3), width=0.8)
    for x in (0.5, 4.7):
        do.tick((x, 2.3), (0, 1), length=6)
    do.text((2.6, 1.6), "55 nm", pos="center")
    symbols.label((5, 8.6), r"10^{-3}\ \mathrm{mol/L}", pos="center")
    symbols.label((5, 7.3), r"10^{-5}\ \mathrm{mol/L}", pos="center")
    at = ruler(symbols, 1.4, 3.6, 3.6, -5, -3)
    symbols.points([(at(1e-5), 3.6), (at(1e-3), 3.6)], color=RED, r=3)
    symbols.text((at(1e-5), 3.6), "pH 5", pos="above", gap=7)
    symbols.text((at(1e-3), 3.6), "pH 3", pos="above", gap=7)
    symbols.label((5.0, 1.0), r"5 - 3 = 2,\quad 10^2 = 100", pos="center")
