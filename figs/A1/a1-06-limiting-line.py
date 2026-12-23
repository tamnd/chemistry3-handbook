"""A1, Chapter 6, fig:act-limiting-line. The limiting law for one, two and three charges, with table salt."""

import math

from _a1_06 import ONE, STRUT, THREE, TWO, W, A, dot, measured, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-limiting-line", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The logarithm of the activity coefficient against the root of the ionic strength. Three straight lines go down from zero, for one, two and three charges, with slopes as 1 to 4 to 9. "
            "Dots for table salt follow the first line and then lie above it.")
def line(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (0, 0.5), (-1, 0), box=(1.6, 1.15, W - 2.3, 6.3))
    f.axes("", "", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), xticklabels=("0", "0.1", "0.2", "0.3", "0.4", "0.5"), yticks=(-1, -0.8, -0.6, -0.4, -0.2, 0),
           yticklabels=("$-1.0$", "$-0.8$", "$-0.6$", "$-0.4$", "$-0.2$", "0"), grid=True)
    c.text((6.4, 0.3), STRUT + r"$\sqrt{I}$, with $I$ in mol/L", color="mutedtext")
    c.text((1.6, 6.75), r"$\log_{10}\gamma$", pos="right", gap=0)
    for z, ink, name in ((1, ONE, "one charge"), (2, TWO, "two charges"), (3, THREE, "three charges")):
        end = min(0.5, 1 / (A * z * z))
        c.path([f(0, 0), f(end, -A * z * z * end)], color=ink, width=1.7)
        if z == 3:
            c.text(f(end, -1), STRUT + name, pos="above right", color=ink, gap=5)
        elif z == 2:
            c.text(f(0.43, -0.83), STRUT + name, pos="right", color=ink)
        else:
            c.text(f(end, -A * z * z * end), STRUT + name, pos="right", color=ink)
    ms, gs = measured("nacl")
    for m, g in zip(ms, gs, strict=True):
        if m <= 0.21:
            dot(c, *f(math.sqrt(m), math.log10(g)), "ink", 0.095)
    c.text(f(0.45, math.log10(0.734)), STRUT + "table salt, measured", pos="right")
