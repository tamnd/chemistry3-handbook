"""O1, Chapter 8, fig:sub-check-front. Three curves of the rotation for a check question."""

import math

from _o1_08 import page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("o1-08-check-what-if-front", size=(FULL, 1.9), kind="graph",
        alt="A graph of the part of the rotation that is left against the acts for each molecule. Curve A falls from 1 to 0.30 at 1.2 acts. Curve B stays at "
            "1. Curve C falls faster than A, to 0.09.")
def check_front(c):
    page(c, FULL, 1.9)
    f = ph.Frame(c, (0, 1.2), (0, 1), box=(3.6, 0.95, 9.8, 3.95))
    f.axes(x="x", y="", xticks=[0, 0.4, 0.8, 1.2], yticks=[0, 0.5, 1])
    words(c, 2.5, 4.5, "part of the rotation that is left", "ink", "right")
    words(c, 6.7, 0.2, "acts for each molecule", "mutedtext")
    for fn, t, dash in ((lambda x: math.exp(-x), "A", "solid"), (lambda x: 1.0, "B", "dashed"), (lambda x: math.exp(-2 * x), "C", "dotted")):
        f.curve(fn, 0, 1.2, color="ink", dash=dash)
        words(c, 10.05, f(1.2, fn(1.2))[1], t, "ink", "right")
