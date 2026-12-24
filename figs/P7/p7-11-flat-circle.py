"""P7, Chapter 11, fig:imp-flat-circle. One arc and three descriptions of it."""

import math

from _p7 import page
from _p7_05 import graph
from _p7_11 import BELL, CELL, FITS, SPREAD, STRUT, dots, fitted, miss, plane, say, sweep

from chb.figlib import FULL, figure

HEADS = (("one", "one half circle"), ("three", "three half circles"), ("crowd", "a smooth crowd"))


@figure("p7-11-flat-circle", size=(FULL, 3.1), kind="graph",
        alt="Three columns. Above, the measured arc of the cell as dots with a computed curve. One half circle runs above the dots at the top and below them at the sides, 0.21 thousandths of an ohm away in the mean. "
            "Three half circles and a smooth crowd go through the dots, 0.03 away. Below, the times of each description: one bar, three bars, and a smooth hill.")
def flat(c):
    page(c, FULL, 3.1)
    for k, (key, head) in enumerate(HEADS):
        x0 = 0.85 + 4.45 * k
        f = plane(c, x0, 4.3, 0.665, (13.4, 18.8), (-0.7, 2.1), (14, 15, 16, 17, 18), (0, 1, 2), words=False)
        dots(c, f, [p for p in CELL if p[0] < 2200 and p[1] < 18.75], r=0.045)
        zs = [fitted(nu, *FITS[key]) for nu in sweep(2000, 0.3, 200)]
        c.curve([f(z.real, -z.imag) for z in zs if z.real < 18.7 and -z.imag > -0.65], width=1.4)
        c.text((x0 + 1.8, 7.3), STRUT + r"\textbf{" + head + "}")
        c.text((x0 + 1.8, 6.75), STRUT + f"off by {miss(key):.2f}" + " mohm")
        g = graph(c, (-5.2, -1.2), (0, 1), (x0, 1.2, x0 + 3.6, 3.1), (-5, -4, -3, -2), (), "time, s", "", xl=[f"$10^{{{n}}}$" for n in (-5, -4, -3, -2)], down=0.75)
        arcs = FITS[key][3]
        if key == "crowd":
            width = FITS[key][4]
            pts = [((arcs[0][1] + width * x) / math.log(10), b) for x, b in zip(SPREAD, BELL, strict=True)]
            c.curve([g(x, 0.72 * b) for x, b in pts if -5.2 < x < -1.2], width=1.6)
        else:
            for r, t in arcs:
                c.segment(g(t / math.log(10), 0), g(t / math.log(10), r / 5), color="accent", width=3.0)
                say(c, g(t / math.log(10), r / 5), f"{r:.1f}", pos="above", gap=1)
    say(c, (0.85, 3.45), "how much of the arc has which time", gap=0)
