"""B1, Chapter 5, fig:fld-share-curve. The open share at 25 °C against the balance of folding, on a scale of powers of ten."""

import math

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_03 import graph
from _b1_05 import open_share
from chb.figlib import FULL, figure


@figure("b1-05-share-against-stability", size=(FULL, 3.1), kind="graph",
        alt="A graph of the share of open chains, on a scale of powers of ten from 1 down to 10 to the minus 8, against the balance of folding from 0 to minus 45 kilojoules per mole. The line begins at one half, bends and then falls "
            "straight: 1.7 percent at minus 10, 310 in a million at minus 20, 5.5 in a million at minus 30. A dot at minus 42.4 marks ribonuclease, one in 27 million.")
def draw(c):
    page(c, FULL, 3.1)
    at = graph(c, 1.75, 1.35, 11.0, 5.5, (0, 45), (-8, 0), range(0, 46, 10), range(-8, 1, 2), "balance of folding, $\\Delta G$ in kJ/mol", "share of the chains that is open",
               fx=lambda v: f"${-v}$" if v else "$0$", fy=lambda v: f"$10^{{{v}}}$" if v else "$1$")
    x = np.linspace(0, 45, 181)
    c.path([at(v, math.log10(open_share(-v))) for v in x], color=PROTEIN, width=2.0)
    assert round(1 / open_share(-42.4) / 1e6) == 27 and round(100 * open_share(-10), 1) == 1.7 and round(1e6 * open_share(-20), -1) == 310 and round(1e6 * open_share(-30), 1) == 5.5
    for v, words in ((10, "1.7 in 100"), (20, "310 in a million"), (30, "5 or 6 in a million")):
        p = at(v, math.log10(open_share(-v)))
        c.circle(p, 0.08, n=24, fill="white", color=PROTEIN, width=1.4)
        c.text((p[0] + 0.12, p[1] + 0.2), STRUT + words, pos="right", gap=2)
    c.circle(at(0, math.log10(0.5)), 0.08, n=24, fill="white", color=PROTEIN, width=1.4)
    c.text(at(0.4, -1.05), STRUT + "half", pos="right", gap=2)
    p = at(42.4, math.log10(open_share(-42.4)))
    c.circle(p, 0.13, n=30, fill=PROTEIN, color=None)
    c.text((p[0] - 0.12, p[1] - 0.12), STRUT + "ribonuclease: 1 in 27 million", pos="left", gap=3)
