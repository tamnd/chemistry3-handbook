"""A1, Chapter 6, fig:act-check-rule. Blood, sea water and a salty sauce on the line of the ionic strength."""

import math

from _a1_06 import STRUT, TWO, W, beaker, page

from chb.figlib import FULL, figure

SAUCE = 17 / 58.44 / 0.1
assert abs(SAUCE - 2.9) < 0.02
THREE = ((0.15, "0.15", "blood", "#BE123C"), (0.72, "0.72", "sea water", "#2F7FB5"), (SAUCE, "2.9", "sauce", "#7C4A1E"))


@figure("a1-06-check-which-rule", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A line of the ionic strength from 0.01 to 10 mol/L with three small vessels: blood at 0.15, sea water at 0.72 and a salty sauce at 2.9.")
def line(c):
    page(c, FULL, 1.75)
    at = lambda i: 1.1 + (W - 2.2) * (math.log10(i) + 2) / 3
    c.arrow((0.7, 1.2), (W - 0.35, 1.2), color="ink", width=1.2)
    for t, words in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10")):
        c.segment((at(t), 1.1), (at(t), 1.3), color="ink", width=1.0)
        c.text((at(t), 0.8), words)
    c.text((W / 2, 0.25), STRUT + "ionic strength in mol/L", color="mutedtext")
    for i, words, name, ink in THREE:
        c.segment((at(i), 1.2), (at(i), 1.75), color=TWO, width=1.0)
        c.circle((at(i), 1.2), 0.09, n=18, fill=TWO, color="white", width=0.5)
        beaker(c, at(i), 1.78, 1.1, 1.2, 0.7, ink)
        c.text((at(i), 3.6), STRUT + name)
        c.text((at(i) + 0.08, 1.52), words, pos="right", color=TWO, gap=2)
