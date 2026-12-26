"""P6, Chapter 12, fig:ups-how-many. The error of the mean of the factors against the number of pulls."""

import numpy as np

from _p6_12 import ENERGY, FULL, GREY, MANY, MARK, SMALL, WAY, logs, page, sqrt, words

from chb.figlib import figure


@figure("p6-12-how-many-pulls", size=(FULL, 2.8), kind="graph",
        alt="Both scales in powers of ten: 10 to 10,000 pulls, errors from 0.01 to 10 kT. Three falling lines for a mean waste of 1, "
        "3 and 5 kT. For 1 kT the error falls from 0.62 to 0.03, for 5 kT only from 2.6 to 0.37.")
def f(c):
    page(c, FULL, 2.8)
    at = logs(c, (1.5, 1.35, 9.6, 6.1), 1, 4, -2, 1, "number of pulls", "error in $kT$", xnames=["10", "100", "1000", "10,000"])
    rnd = np.random.default_rng(12)
    for waste, table, color, dash in ((1, "0.62 0.23 0.08 0.03", WAY, None), (3, "1.5 0.72 0.33 0.15", MANY, "dashed"),
                                      (5, "2.6 1.3 0.68 0.37", ENERGY, "dotted")):
        pts = []
        for n, v in zip((10, 100, 1000, 10000), map(float, table.split())):
            m = min(4000, 2000000 // n)
            u = rnd.normal(waste, sqrt(2 * waste), (m, n))
            a = u.min(axis=1)
            e = a - np.log(np.exp(-(u - a[:, None])).mean(axis=1))
            assert abs(float(np.sqrt((e**2).mean())) - v) < max(0.16 * v, 0.006), (waste, n)
            pts.append(at(n, v))
        c.path(pts, color=color, width=1.8, **({"dash": dash} if dash else {}))
        for p in pts:
            c.circle(p, 0.09, color=color, width=1.4, fill="white", layer=MARK)
        words(c, pts[-1][0] + 0.25, pts[-1][1], f"waste {waste} $kT$", pos="right", color=color)
    words(c, 1.7, 1.75, "false pulls of a program", pos="right", size=SMALL, color=GREY)
