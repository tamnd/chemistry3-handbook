"""T3, Chapter 3, fig:cta-error-of-the-lab. E of the lab with three scales."""

import math

from _t3 import GONE, MASS, page, says, words
from _t3_03 import GOT, SALT, SAND, WATER_IN, Paper, dot

from chb.figlib import figure

E = (SAND + SALT + WATER_IN) / GOT - 1
ERROR = {s: (E + 1) * s * math.sqrt(2) / GOT for s in (1.0, 0.1, 0.01)}
assert round(E, 1) == 27.0 and [round(e, 2) for e in ERROR.values()] == [5.28, 0.53, 0.05]


@figure("t3-03-error-bar-of-the-lab", size=(5.3, 2.5), kind="graph",
        alt="Three points at E of 27 with error bars. A scale that shows 1 gram: from 21.7 to 32.3. A scale that shows 0.1 gram: from 26.5 to 27.5. A scale that shows 0.01 gram: the bar is smaller than the point.")
def error(c):
    page(c, 5.3, 2.5)
    f = Paper(c, (4.6, 12.6), (1.7, 5.7), (20, 34), (0, 3))
    f.bottom([20, 22, 24, 26, 28, 30, 32, 34], "E with everything", grid=True)
    for k, (s, e) in enumerate(ERROR.items()):
        v = 2.5 - k
        p, q = f.at(E - e, v), f.at(E + e, v)
        c.segment(p, q, color=GONE, width=2.0)
        for r in (p, q):
            c.segment((r[0], r[1] - 0.18), (r[0], r[1] + 0.18), color=GONE, width=1.4)
        dot(c, f.at(E, v), colour=MASS)
        words(c, 0.3, f.at(20, v)[1], f"scale shows {s:g} g", pos="right")
        words(c, f.at(E, v)[0], f.at(20, v)[1] + 0.4, f"27.0 ± {e:.2f}" if e < 0.1 else f"27.0 ± {e:.1f}" if e < 1 else f"27 ± {e:.0f}")
    says(c, 13.2, 0.4, "computed from two weighings")
