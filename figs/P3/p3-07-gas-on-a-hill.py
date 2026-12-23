"""P3, Chapter 7, fig:pot-gas-on-a-hill. The chemical potential of air and the energy of its height."""

import math

from _p3 import page
from _p3_07 import GIBBS, R, STOCK, tint, words

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
MG = 0.02896 * 9.81                                           # J/mol for each metre
RTK = R * 288.15 / 1000
assert round(MG * 1000) == 284 and round(math.exp(-MG / RTK), 3) == 0.888


@figure("p3-07-gas-on-a-hill", size=(FULL, 3.0), kind="graph",
        alt="On the left a hill of 1000 m with a pressure of 1.000 at its foot, 0.942 halfway up and 0.888 at the top. On the "
            "right two straight lines against the height: the chemical potential falls from 0 to minus 284 J/mol, the energy of the height "
            "rises from 0 to 284, and their sum stays at zero.")
def hill(c):
    page(c, FULL, 3.0)
    pts = [(0.3, 0.95), (1.2, 1.25), (2.3, 2.6), (3.1, 4.6), (3.7, 5.75), (4.3, 5.2), (5.0, 3.2), (5.6, 1.4), (6.0, 0.95)]
    c.path([*pts], color="#6B7C4B", width=1.3, smooth=True, fill=tint("#8FA35F", 0.5), layer=BACK)
    c.segment((0.1, 0.95), (6.1, 0.95), color="#6B7C4B", width=1.2)
    for h, y in ((0, 0.95), (500, 3.35), (1000, 5.75)):
        c.segment((0.35, y), (2.6 if h == 500 else 3.5 if h else 0.4, y), color="muted", width=0.6, dash="dotted")
        words(c, (0.2, y + (0.3 if h else -0.35)), f"{h} m", pos="right", gap=0, size="footnotesize")
        x = {0: 3.0, 500: 3.85, 1000: 3.7}[h]
        words(c, (x, y + (0.4 if h != 500 else 0.0)), f"$p/p_0 = {math.exp(-MG * h / 1000 / RTK):.3f}$", size="footnotesize")
    f = ph.Frame(c, (0, 1000), (-320, 320), box=(7.8, 0.95, 12.0, 6.5))
    f.axes("h", "", "m", "", xticks=[0, 500, 1000], yticks=[-300, -200, -100, 0, 100, 200, 300], over=0.15)
    c.text(f(0, 320) + (0.0, 0.4), "energy in J/mol", pos="right", gap=2)
    f.curve(lambda h: -MG * h, 0, 1000, color=GIBBS, width=1.7)
    f.curve(lambda h: MG * h, 0, 1000, color=STOCK, width=1.7)
    f.curve(lambda h: 0 * h, 0, 1000, color="ink", width=1.7)
    c.text(f(620, 235), "$Mgh$", color=STOCK, pos="left", gap=0)
    c.text(f(620, -235), "$\\mu - \\mu_\\mathrm{foot}$", color=GIBBS, pos="left", gap=0)
    words(c, f(700, 32), "sum")
