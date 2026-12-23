"""A1, Chapter 6, fig:act-size. The thickness of the cloud against the ionic strength, with things of the same size."""

import math

from _a1_06 import MINUS, STRUT, page, thickness

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

THINGS = ((0.28, "a water molecule"), (1.0, "a molecule of table sugar"), (2.0, "the thread of DNA"), (7.0, "a red blood cell is a thousand times larger"))


@figure("a1-06-size-of-the-cloud", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The thickness of the cloud against the ionic strength on two axes of factors of ten. It falls on a straight line from 9.6 nm at 0.001 mol/L through 0.96 nm at 0.1 to "
            "0.30 nm at 1 mol/L, the size of a water molecule.")
def size(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (-3, 0), (-1, 1.1), box=(1.5, 1.15, 9.2, 6.4))
    f.axes("", "", xticks=(-3, -2, -1, 0), xticklabels=("0.001", "0.01", "0.1", "1"), yticks=(-1, math.log10(0.3), 0, math.log10(3), 1),
           yticklabels=("0.1", "0.3", "1", "3", "10"), grid=True)
    c.text((5.35, 0.3), STRUT + "ionic strength in mol/L", color="mutedtext")
    c.text((1.5, 6.9), STRUT + "thickness of the cloud in nm", pos="right", gap=0)
    c.path([f(x, math.log10(thickness(10 ** x))) for x in (-3, 0)], color=MINUS, width=1.8)
    for i, words in ((0.001, "9.6"), (0.01, "3.0"), (0.1, "0.96"), (1.0, "0.30")):
        p = f(math.log10(i), math.log10(thickness(i)))
        assert f"{thickness(i):.2g}" == words or f"{thickness(i):.1f}" == words or f"{thickness(i):.2f}" == words
        c.circle(p, 0.09, n=18, fill=MINUS, color="white", width=0.5)
        c.text(p, words, pos="above right", color=MINUS)
    for d, words in THINGS[:3]:
        y = f(0, math.log10(d))[1]
        c.segment((9.3, y), (9.75, y), color="muted", width=1.0)
        c.text((9.75, y), STRUT + words, pos="right", color="mutedtext")
    c.text((9.75, 6.9), STRUT + "of the same size", pos="right")
