"""F2, Chapter 3, fig:eha-three-views-glove. A dry glove in three views. Data for the amount: Phalen, Le and Wong, 2014."""

import random

from _f2_03 import GLOVE, LIQUID, SKIN, drop, open_hand, spline

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

GRAMS, MOLAR, AVOGADRO = 100e-6, 46.07, 6.022e23
N = GRAMS / MOLAR * AVOGADRO
assert round(N / 1e18, 1) == 1.3


@figure("f2-03-three-views-glove", size=(FULL, 2.45), panels=3, cols=3, kind="three-views",
        alt="Three pictures of one event. What you see: a gloved hand with a drop on it, whole and dry inside. What the particles do: molecules of ethanol are in the liquid above "
            "a film, between the chains of the film, and a few of them below it, near the skin. What the symbols say: ethanol outside becomes ethanol inside, first after 11 minutes, and "
            "100 micrograms through one square centimetre are 1.3 times 10 to the 18 molecules.")
def three(see, do, symbols):
    ch.three_views(see, do, symbols, 10.4)
    open_hand(see, (5.0, 4.4), 3.2, arm=0.62)
    drop(see, (5.0, 6.7), 0.36)
    see.text((5, 0.75), "whole, and no hole in it", gap=0)
    rng = random.Random(8)
    y0, y1 = 3.3, 7.3
    do.polygon([(0.1, y1), (9.9, y1), (9.9, 9.4), (0.1, 9.4)], fill=tint(LIQUID, 0.86), color=None)
    do.polygon([(0.1, y0), (9.9, y0), (9.9, y1), (0.1, y1)], fill=tint(GLOVE, 0.85), color=GLOVE, width=0.8)
    for k in range(8):
        y = y0 + 0.35 + 0.47 * k
        do.path(spline([(0.15 + 9.7 * j / 9, min(y1 - 0.1, max(y0 + 0.1, y + rng.uniform(-0.45, 0.45)))) for j in range(10)], 5), color=tint(GLOVE, 0.45), width=0.6)
    places = []
    for lo, hi, n in ((7.5, 9.2, 26), (5.4, 7.1, 9), (3.6, 5.2, 5), (2.1, 3.0, 3)):
        k = 0
        while k < n:
            p = (rng.uniform(0.5, 9.5), rng.uniform(lo, hi))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.6 for q in places):
                places.append(p)
                k += 1
    for p in places:
        do.circle(p, 0.2, fill=LIQUID, color="white", width=0.4)
    do.polygon([(0.1, 1.35), (9.9, 1.35), (9.9, 1.85), (0.1, 1.85)], fill=tint(SKIN, 0.55), color=None)
    do.text((5, 0.7), "skin", gap=0, color=SKIN)
    do.text((5, 9.9), "ethanol", gap=0, color=LIQUID)
    symbols.label((5, 8.6), r"\mathrm{C_2H_5OH\,(outside)}", pos="center")
    symbols.path([(5, 8.0), (5, 6.9)], color=LIQUID, width=1.4, arrow="->")
    symbols.text((5.4, 7.45), "after 11 min", pos="right", gap=0, color=LIQUID)
    symbols.label((5, 6.3), r"\mathrm{C_2H_5OH\,(inside)}", pos="center")
    symbols.segment((1.0, 5.2), (9.0, 5.2), color="light", width=0.8)
    symbols.text((5, 4.4), r"in 30 min, each cm$^2$", gap=0)
    symbols.label((5, 3.2), r"100\ \mu\mathrm{g}", pos="center")
    symbols.label((5, 1.9), r"= 1.3 \times 10^{18}\ \mathrm{molecules}", pos="center")
