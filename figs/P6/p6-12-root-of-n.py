"""P6, Chapter 12, fig:ups-root. The size of ideal chains against the number of links."""

import numpy as np

from _p6_12 import FACTOR, FULL, GREY, MARK, SMALL, logs, page, pi, sqrt, words

from chb.figlib import figure


@figure("p6-12-root-of-n", size=(FULL, 2.8), kind="graph",
        alt="Both scales in powers of ten: the number of links from 10 to 10,000 and the distance of the ends from 1 to 1000 links. "
        "Seven computed points lie on the line of the root. A dashed line far above shows chains pulled straight.")
def f(c):
    page(c, FULL, 2.8)
    at = logs(c, (1.5, 1.35, 9.6, 6.1), 1, 4, 0, 3, "number of links $N$", "distance of the ends, in $b$", xnames=["10", "100", "1000", "10,000"])
    c.segment(at(10, 10**0.5), at(1e4, 100), color=FACTOR, width=2.0)
    c.segment(at(10, 10), at(1000, 1000), color=GREY, width=1.2, dash="dashed")
    rnd = np.random.default_rng(12)
    for n in (10, 30, 100, 300, 1000, 3000, 10000):
        q, a = rnd.uniform(-1, 1, (400, n)), rnd.uniform(0, 2 * pi, (400, n))
        s = np.sqrt(1 - q * q)
        r = float(np.sqrt(((s * np.cos(a)).sum(axis=1) ** 2 + (s * np.sin(a)).sum(axis=1) ** 2 + q.sum(axis=1) ** 2).mean()))
        assert abs(r / sqrt(n) - 1) < 0.08
        c.circle(at(n, r), 0.09, color=FACTOR, width=1.4, fill="white", layer=MARK)
    words(c, 9.85, at(1e4, 100)[1], "left to itself:", pos="right", color=FACTOR)
    words(c, 9.85, at(1e4, 100)[1] - 0.45, "$\\sqrt{N}\\,b$", pos="right", color=FACTOR)
    words(c, at(1000, 1000)[0] + 0.25, 5.8, "pulled straight: $Nb$", pos="right", color=GREY)
    words(c, 9.4, 1.75, "rings: a program", pos="left", size=SMALL, color=FACTOR)
