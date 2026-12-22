"""F3, Chapter 9, fig:fit-same-line-other-range. The same eleven errors on a long and on a short piece of one line, simulated."""

import numpy as np
from _f3_09 import dots, fit, frame, near, straight

from chb.figlib import FULL, figure

e = np.random.default_rng(3).normal(0, 0.35, 11)
e = e - e.mean()
SETS = []
for lo, hi in ((0, 10), (4, 6)):
    xs = [round(lo + (hi - lo) * k / 10, 6) for k in range(11)]
    SETS.append(fit(xs, [round(float(2 + x + d), 9) for x, d in zip(xs, e, strict=True)]))
LONG, SHORT = SETS
assert near(LONG.u, SHORT.u, 6) and near(LONG.u, 0.60, 2) and near(LONG.r2, 0.97, 2) and near(SHORT.r2, 0.64, 2)      # the errors turn with the line
assert near(LONG.ub, 0.06, 2) and near(SHORT.ub, 0.29, 2) and near(SHORT.ub / LONG.ub, 5, 6)


@figure("f3-09-same-line-other-range", size=(FULL, 2.5), panels=2, cols=2, kind="graph",
        alt="Two simulated graphs on the same axes. Left, eleven points between 0 and 10 with a line, r squared 0.97. Right, eleven "
            "points between 4 and 6 with the same scatter about their line, r squared 0.64.")
def same_line_other_range(*cs):
    for c, s, name in zip(cs, SETS, ("a long range", "a short range"), strict=True):
        f = frame(c, (-0.5, 10.5), (0, 14), (0, 0, 5.8, 4.2), x="x", y="y", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 4, 8, 12), xat=0, grid=False)
        straight(f, s.a, s.b, s.x[0] - 0.3, s.x[-1] + 0.3)
        dots(f, s.x, s.y, r=2.1)
        c.label(f(0, 12.6), f"r^2 = {s.r2:.2f}", pos="right", gap=0)
        c.caption = name
