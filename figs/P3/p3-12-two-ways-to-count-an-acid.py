"""P3, Chapter 12, fig:ext-two-ways-to-count-an-acid. The sum for the pH, with all the dissolved gas and with the few."""

import math

from _p3_12 import GIBBS, LEFT, RIGHT, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
ALL, SHARE = 0.0329, 1 / 589
FEW = ALL * SHARE
H = math.sqrt(ALL * 10 ** -6.37)
assert abs(math.sqrt(FEW * 10 ** -3.60) - H) / H < 0.005 and round(-math.log10(H), 2) == 3.93 and round(H * 1e4, 1) == 1.2
assert round(FEW * 1e5, 1) == 5.6


@figure("p3-12-two-ways-to-count-an-acid", size=(FULL, 2.6), kind="drawing",
        alt="Two columns. On the left all dissolved carbon dioxide counts as the acid: 0.0329 mol/L with a pKa of 6.37. On the right "
            "only carbonic acid counts: 0.000056 mol/L with a pKa of 3.60. Arrows from both lead to one box: 0.00012 mol/L of protons, pH 3.9.")
def two_ways(c):
    page(c, FULL, 2.6)
    for x, colour, head, conc, pk in ((3.2, LEFT, "all the dissolved gas", "$0.0329$ mol/L", "$\\mathrm{p}K_\\mathrm{a} = 6.37$"),
                                      (10.2, RIGHT, "only $\\mathrm{H_2CO_3}$", "$5.6 \\times 10^{-5}$ mol/L", "$\\mathrm{p}K_\\mathrm{a} = 3.60$")):
        c.rounded_rect(x - 2.6, 3.0, x + 2.6, 6.3, 0.12, color=colour, width=0.9, fill=tint(colour, 0.93))
        c.text((x, 5.75), head, color=colour)
        c.text((x, 4.75), conc)
        c.text((x, 3.8), pk)
        c.arrow((x, 2.9), (6.7 + (2.4 if x > 6 else -2.4), 1.15), color=colour, width=1.4)
    c.text((6.7, 5.0), "$\\div\\, 589$", color="mutedtext")
    c.arrow((5.95, 4.6), (7.45, 4.6), color="muted", width=1.0)
    c.text((6.7, 4.1), "$-\\,2.77$", color="mutedtext")
    c.arrow((5.95, 3.7), (7.45, 3.7), color="muted", width=1.0)
    c.rounded_rect(4.45, 0.35, 8.95, 1.75, 0.12, color=GIBBS, width=1.4, fill=tint(GIBBS, 0.8))
    c.text((6.7, 1.36), "$[\\mathrm{H^+}] = 1.2 \\times 10^{-4}$ mol/L")
    words(c, (6.7, 0.77), "pH 3.9 from both")
