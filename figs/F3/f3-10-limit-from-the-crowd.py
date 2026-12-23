"""F3, Chapter 10, fig:odd-limit-from-the-crowd. The G of 20,000 simulated honest sets of 24, the limit that 5 of 100 pass, and the G of the flour."""

import numpy as np
from _f3_10 import FAR, READ, TESTS, limit, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SETS, N, STEP = 20000, 24, 0.1
_d = np.random.default_rng(1950).normal(size=(SETS, N))
_m = _d.mean(axis=1, keepdims=True)
G = np.abs(_d - _m).max(axis=1) / np.sqrt(((_d - _m) ** 2).sum(axis=1) / (N - 1))
LIMIT, FLOUR_G = limit(N), TESTS[0][1]
SHARE = float((G > LIMIT).mean())
assert round(LIMIT, 2) == 2.80 and round(FLOUR_G, 2) == 4.66 and abs(SHARE - 0.05) < 0.005 and G.max() < FLOUR_G
BARS = [(k * STEP, int(((G >= k * STEP - 1e-9) & (G < (k + 1) * STEP - 1e-9)).sum())) for k in range(12, 48)]
assert sum(n for _, n in BARS) == SETS


@figure("f3-10-limit-from-the-crowd", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Bars that show how often each distance G came up in 20,000 simulated sets of 24 readings. Most lie between 1.8 and 2.6. A dashed line stands at "
            "2.80, and the few bars to the right of it are dark, 5 of 100 sets. Far to the right, where no bar is, an arrow marks the flour at 4.66.")
def limit_from_the_crowd(c):
    f = ph.Frame(c, (1.2, 5.0), (0, 3100))
    f.axes("$G$, in standard deviations", "", xticks=(1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5), yticks=(0, 1000, 2000, 3000),
           yticklabels=("0", r"1{,}000", r"2{,}000", r"3{,}000"), over=(0, 0), grid=False)
    for x, n in BARS:
        if n:
            far = x + STEP / 2 > LIMIT
            c.polygon([f(x, 0), f(x + STEP, 0), f(x + STEP, n), f(x, n)], fill=FAR if far else tint(READ, 0.6), color=FAR if far else READ, width=0.6)
    c.segment(f(LIMIT, 0), f(LIMIT, 2500), width=0.9, dash="dashed")
    c.text(f(LIMIT + 0.04, 2350), "limit 2.80", pos="right", gap=0)
    c.text(f(LIMIT + 0.09, 1050), "5 of 100 sets", pos="right", gap=0, color=FAR)
    c.text(f(1.22, 2750), "sets", pos="right", gap=0)
    c.arrow(f(FLOUR_G, 900), f(FLOUR_G, 40), width=1.4)
    c.text(f(FLOUR_G, 1150), "the flour: 4.66", gap=0)
