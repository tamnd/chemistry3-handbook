"""P1, Chapter 6, fig:orb-problem-wrong-poster. A made-up poster with 2p of hydrogen and mistakes in its words, for a problem."""

import math

from _p1_06 import NEG, page
from _p1_06d import MINUS, PLUS

from chb.figlib import WIDE, figure, tint

LOBE = 1.05


@figure("p1-06-problem-wrong-poster", size=(WIDE, 2.2), kind="orbital", aspect="auto",
        alt="A poster with two smooth lobes, one above the other, that touch at the nucleus. The upper one has a plus sign and the "
            "words positive half, the lower one a minus sign and the words negative half. A line in the form of an eight runs through both lobes and is marked: "
            "the path of the electron. Below: here you find the electron, and never outside.")
def poster(c):
    page(c, 10.8, 5.6)
    c.polygon([(0.3, 0.2), (10.5, 0.2), (10.5, 5.4), (0.3, 5.4)], color="ink", width=0.9)
    c.text((5.4, 5.0), "The orbital 2p of hydrogen", pos="center", gap=0)
    x, y = 3.3, 2.85
    for up, colour in ((1, PLUS), (-1, MINUS)):
        pts = []
        for k in range(181):
            t = math.pi * (k / 180 - 0.5)
            r = 1.75 * math.cos(t) ** 0.8 if abs(t) < math.pi / 2 - 1e-6 else 0.0
            pts.append((x + 0.85 * r * math.sin(t), y + up * r * math.cos(t)))
        c.path(pts, color=colour, width=1.0, closed=True, fill=tint(colour, 0.75))
    eight = [(x + 0.42 * math.sin(2 * t), y + 1.35 * math.cos(t)) for t in (math.pi * k / 90 for k in range(181))]
    c.path(eight, color=NEG, width=1.0, dash="dashed", closed=True, layer=3)
    c.circle(eight[20], 0.1, color=None, fill=NEG, layer=3)
    c.circle((x, y), 0.07, color=None, fill="#C2410C", layer=3)
    c.text((5.3, 4.1), "+   the positive half", pos="right", gap=0, size="footnotesize")
    c.text((5.3, 3.05), "the dashed line is the path", pos="right", gap=0, size="footnotesize")
    c.text((5.3, 2.65), "of the electron", pos="right", gap=0, size="footnotesize")
    c.text((5.3, 1.6), "−   the negative half", pos="right", gap=0, size="footnotesize")
    c.text((5.4, 0.55), "The electron is always inside the coloured shape.", pos="center", gap=0, size="footnotesize")
