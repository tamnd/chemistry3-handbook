"""A1, Chapter 6, fig:act-answer-ladder. The three curves of the ladder on one line: the logarithm by the product of the charges."""

import math

from _a1_06 import GREY, ONE, STRUT, THREE, TWO, W, page, step

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-answer-ladder-of-salts", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The logarithm of the mean coefficient divided by the product of the charges, against the root of the ionic strength. Six points of three salts, at 0.001 and 0.01 mol/L, lie on one falling "
            "curve.")
def one(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 0.3), (-0.12, 0), box=(1.7, 1.15, W - 0.6, 5.7))
    f.axes("", "", xticks=(0, 0.1, 0.2, 0.3), xticklabels=("0", "0.1", "0.2", "0.3"), yticks=(-0.12, -0.08, -0.04, 0), yticklabels=("$-0.12$", "$-0.08$", "$-0.04$", "0"), grid=True)
    c.text((7.3, 0.3), STRUT + r"$\sqrt{I}$, with $I$ in mol/L", color="mutedtext")
    c.text((1.7, 6.2), r"$\log_{10}\gamma_\pm$ divided by the product of the charges", pos="right", gap=0)
    xs = [0.003 * k for k in range(1, 101)]
    c.path([f(0, 0)] + [f(x, -step(x * x)) for x in xs], color=GREY, width=1.3)
    for k, ink, name in ((1, ONE, "MX"), (2, TWO, r"MX$_2$"), (3, THREE, r"MX$_3$")):
        for conc, words in ((0.001, "0.001"), (0.01, "0.01")):
            i = conc * (k * k + k) / 2
            p = f(math.sqrt(i), -step(i))
            c.circle(p, 0.12, n=22, fill=ink, color="white", width=0.6)
            c.text(p, STRUT + f"{name}, {words}", pos="above right" if k != 2 or conc > 0.005 else "below left", color=ink, gap=3)
