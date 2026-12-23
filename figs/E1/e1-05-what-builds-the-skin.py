"""E1, Chapter 5, fig:tea-builds. The four that build the skin on tea at the surface: brown molecules, calcium, hydrogencarbonate, oxygen."""

import random

from _e1_05 import CALCIUM, HYDRO, OXYGEN, PALE, ball, lines, page, quad, rings, tint

from chb.figlib import FULL, figure


@figure("e1-05-what-builds-the-skin", size=(FULL, 2.75), kind="particles",
        alt="The surface of tea in section. Above it is air with pairs of oxygen atoms. In the surface brown molecules lie in a row, and purple calcium balls sit between them and hold "
            "them together. Below are single brown molecules, single calcium balls and blue hydrogencarbonate balls.")
def builds(c):
    page(c, FULL, 2.75)
    quad(c, 0, 0.1, 9.6, 4.5, fill=tint(PALE, 0.72))
    c.segment((0, 4.5), (9.6, 4.5), color="muted", width=0.9)
    for k in range(6):
        rings(c, (1.0 + 1.52 * k, 4.42 + (0.05 if k % 2 else -0.03)), 0.19, 0)
        if k < 5:
            ball(c, (1.76 + 1.52 * k, 4.1), r"\mathrm{Ca^{2+}}", 0.33, CALCIUM)
    dice = random.Random(4)
    for x, y in ((0.9, 5.6), (2.9, 6.2), (4.6, 5.5), (6.7, 6.25), (8.7, 5.65)):
        for s in (-1, 1):
            c.circle((x + 0.15 * s, y + 0.05 * s), 0.18, color=OXYGEN, width=0.7, fill=tint(OXYGEN, 0.45))
    for x, y, a in ((1.4, 2.6, 25), (4.3, 1.6, -20), (7.4, 2.8, 35), (8.3, 0.9, 5)):
        rings(c, (x, y), 0.19, a + 5 * dice.random())
    for x, y in ((2.9, 2.7), (6.0, 1.0), (0.7, 1.2)):
        ball(c, (x, y), r"\mathrm{Ca^{2+}}", 0.33, CALCIUM)
    for x, y in ((3.2, 0.8), (5.6, 2.7), (8.9, 2.0), (2.1, 1.5), (6.6, 1.9)):
        ball(c, (x, y), r"\mathrm{HCO_3^-}", 0.45, HYDRO)
    c.arrow((4.6, 5.25), (4.6, 4.75), color=OXYGEN, width=1.1)
    c.arrow((1.5, 3.0), (1.7, 3.75), color="muted", width=1.1)
    c.arrow((7.4, 3.2), (7.3, 4.0), color="muted", width=1.1)
    for y, colour, words in ((5.9, OXYGEN, ("oxygen", "from the air")), (4.45, "#92400E", ("brown molecules", "from the leaf")), (2.9, CALCIUM, ("calcium", "from the hard water")),
                             (1.35, HYDRO, ("hydrogencarbonate", "from the hard water"))):
        c.circle((10.05, y), 0.13, color=colour, width=0.6, fill=colour)
        lines(c, 10.35, y, words, pos="right")
