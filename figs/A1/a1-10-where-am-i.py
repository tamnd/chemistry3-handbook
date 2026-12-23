"""A1, Chapter 10, fig:bee-where. Four samples on the valley of the error."""

import numpy as np
from _a1_10 import ANALYTE, PRODUCT, STRUT, W, WRONG, page, price, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A = np.linspace(0.02, 2.1, 800)
SAMPLES = (("A", 0.08, "3.26", WRONG), ("B", 0.434, "1.36", PRODUCT), ("C", 0.9, "1.92", PRODUCT), ("D", 1.7, "6.40", WRONG))
for _, a, words, _ in SAMPLES:
    assert f"{price(a):.2f}" == words, (a, price(a))


@figure("a1-10-where-am-i", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The valley of the error with four points: A at 0.08 with 3.26 percent, B at 0.434 with 1.36 percent, C at 0.9 with 1.92 percent and D at 1.7 with 6.40 percent.")
def where(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 2.1), (0, 9), box=(1.0, 1.3, W - 0.3, 6.3))
    f.axes("", "", "", "", xticks=(0, 0.5, 1.0, 1.5, 2.0), xticklabels=("0", "0.5", "1", "1.5", "2"), yticks=(0, 2, 4, 6, 8), yticklabels=("0", "2", "4", "6", "8"), grid=True)
    y = price(A)
    f.curve((A[y <= 9], y[y <= 9]), color=ANALYTE, width=2.0)
    for name, a, words, colour in SAMPLES:
        p = f(a, price(a))
        c.circle(p, 0.13, fill=colour, color=None)
        dx, pos = (0.25, "right") if name == "A" else (-0.25, "left") if name == "D" else (0, None)
        dy = 0.1 if dx else 0.45
        c.text((p[0] + dx, p[1] + dy), STRUT + f"{name}: {words}" + r"\,\%", color=colour, **({"pos": pos} if pos else {}))
    c.text((W - 0.3, 0.35), STRUT + "absorbance", pos="left", color="mutedtext")
    yaxis(c, "error of the concentration, percent", 6.7)
