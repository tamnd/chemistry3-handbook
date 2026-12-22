"""F3, Chapter 9, fig:fit-problem-four-stories. Four simulated sets of residuals: a fan, no order, a rogue below, a bow."""

import numpy as np
from _f3_09 import REST, dots, fit, frame, near

from chb.figlib import FULL, figure

rng = np.random.default_rng(12)
X = [k + 0.5 for k in range(16)]
E = np.clip(rng.normal(0, 1, 16), -1.8, 1.8)
SETS = [("(a)", [0.17 * x * e for x, e in zip(X, E, strict=True)]), ("(b)", 1.1 * E[::-1]),
        ("(c)", [0.45 * e - (5.5 if k == 9 else 0) for k, e in enumerate(E)]),
        ("(d)", [0.35 * e + 2.6 - 0.125 * (x - 8) ** 2 for x, e in zip(X, E, strict=True)])]
RESTS = [fit(X, [round(float(v), 9) for v in y]).d for _, y in SETS]
assert all(near(sum(d), 0, 6) for d in RESTS)
assert min(RESTS[2]) == RESTS[2][9] < -4 and RESTS[3][0] < 0 < RESTS[3][8] and RESTS[3][15] < 0
assert max(abs(v) for d in RESTS for v in d) < 6


@figure("f3-09-problem-four-stories", size=(FULL, 1.75), panels=4, cols=4, kind="graph",
        alt="Four simulated graphs of residuals. In (a) they are small on the left and spread out to the right. In (b) they lie on both "
            "sides of zero, everywhere about equally far. In (c) one point lies far below the others. In (d) they form a "
            "bow, low at both ends and high in the middle.")
def four_stories(*cs):
    for c, d in zip(cs, RESTS, strict=True):
        f = frame(c, (0, 16), (-6, 6), (0, 0, 3.0, 2.9), x="", y="d", xticks=(), yticks=(), grid=False, xat=0)
        dots(f, X, d, r=1.8, color=REST)
        c.caption = ""
