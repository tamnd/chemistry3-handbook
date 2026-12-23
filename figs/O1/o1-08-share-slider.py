"""O1, Chapter 8, fig:sub-share. The share of the stream with the base for four bromides, the still picture of interactive/share-slider."""

import math

import numpy as np
from _o1_08 import CENTRE, IN, page, table, tint, words

from chb.figlib import FULL, figure

ROWS = [(r["bromide"], float(r["k1_1e-5_per_s"]), float(r["k2_1e-5_l_per_mol_s"] or 0)) for r in table("rates-1940", "bromides")]
share = lambda k, k2, q: 100 * k2 * q / (k + k2 * q)
assert [round(share(0.237, 4.75, q)) for q in (0.01, 0.05, 0.1, 0.5, 1)] == [17, 50, 67, 91, 95]


@figure("o1-08-share-slider", size=(FULL, 2.7), kind="graph",
        alt="The share of the stream with the base against the amount of base on an axis with powers of ten. Three curves rise from 0 to 100 percent: bromomethane passes 50 percent at "
            "0.00016 mol/L, bromoethane at 0.0008 and 2-bromopropane at 0.05. The line of 2-bromo-2-methylpropane stays at 0.")
def share_slider(c):
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 1.9, 11.4, 1.3, 6.0
    X, Y = lambda q: x0 + (x1 - x0) * (math.log10(q) + 5) / 5, lambda s: y0 + (y1 - y0) * s / 100
    for s in (0, 25, 50, 75, 100):
        c.segment((x0, Y(s)), (x1, Y(s)), color="ink" if s == 0 else tint("ink", 0.85), width=0.8 if s == 0 else 0.6)
        c.text((x0 - 0.15, Y(s)), "$%d$" % s, pos="left")
    for n in range(-5, 1):
        c.segment((X(10.0 ** n), y0), (X(10.0 ** n), y0 - 0.1), color="ink", width=0.8)
        c.text((X(10.0 ** n), y0 - 0.4), "$10^{%d}$" % n if n else "$1$")
    for (name, k, k2), (q, dx, side) in zip(ROWS, ((2.4e-4, -1.35, "left"), (2.2e-3, 0.25, "right"), (0.12, 0.25, "right"), (3e-4, 0, "right")), strict=True):
        c.path([(X(10.0 ** t), Y(share(k, k2, 10.0 ** t))) for t in np.linspace(-5, 0, 101)], color=IN if k2 else CENTRE, width=1.6)
        if k2:
            half = k / k2
            c.circle((X(half), Y(50)), 0.09, fill="ink", color=None)
    for x, y, name, side in ((2.75, 5.3, "bromomethane", "center"), (5.85, 3.1, "bromoethane", "right"), (9.75, 2.75, "2-bromopropane", "right"),
                             (11.3, 1.65, "2-bromo-2-methylpropane", "left")):
        words(c, x, y, name, CENTRE if name.startswith("2-bromo-2") else IN, side)
    words(c, (x0 + x1) / 2, 0.3, "base in mol/L", "mutedtext")
    words(c, 0.2, 6.5, r"share of the stream with the base in \%", "mutedtext", "right")
