"""A1, Chapter 6, fig:act-blood. The pH against the ratio of hydrogencarbonate to carbon dioxide, for three constants."""

import math

from _a1_06 import ONE, STRUT, THREE, TWO, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-problem-blood", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three parallel lines of the pH against the ratio of hydrogencarbonate to carbon dioxide from 5 to 50, for the constants 6.35, 6.30 and 6.10. A dot at the ratio 20 and pH 7.40 lies on the lowest "
            "line.")
def blood(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (math.log10(5), math.log10(50)), (6.6, 8.2), box=(1.4, 1.15, W - 3.5, 6.1))
    f.axes("", "", xticks=[math.log10(v) for v in (5, 10, 20, 30, 50)], xticklabels=("5", "10", "20", "30", "50"), yticks=[6.6 + 0.2 * k for k in range(9)],
           yticklabels=[f"{6.6 + 0.2 * k:.1f}" for k in range(9)], grid=True)
    c.text((5.7, 0.3), STRUT + "hydrogencarbonate for each carbon dioxide", color="mutedtext")
    c.text((1.4, 6.55), "pH", pos="right", gap=0)
    end = math.log10(50)
    for k, ink, dy, words in ((6.35, TWO, 0.22, "6.35: water, 25 °C"), (6.30, ONE, -0.12, "6.30: water, 37 °C"), (6.10, THREE, -0.05, "6.10: hospital")):
        c.path([f(math.log10(5), k + math.log10(5)), f(end, k + end)], color=ink, width=1.6)
        c.text(f(end, k + end) + (0.05, dy), STRUT + words, pos="right", color=ink)
    p = f(math.log10(20), 7.40)
    c.circle(p, 0.13, n=24, fill="#BE123C", color="white", width=0.8)
    c.text(p, STRUT + "healthy blood: 7.40", pos="below right", color="#BE123C", gap=4)
