"""S15, Chapter 1, fig:gra-spread-gets-small. The mean of 1, 10 and 100 invented grains, forty times each."""

import statistics

from _s15 import MARK, page
from _s15_01 import RICE, tries

from chb.figlib import FULL, figure, tint

T = {n: tries(n) for n in (1, 10, 100)}
S = {n: statistics.stdev(t) for n, t in T.items()}
assert 9 < S[1] / S[100] < 12 and all(12 < m < 28 for t in T.values() for m in t)


@figure("s15-01-spread-gets-small", size=(FULL, 2.5), kind="graph",
        alt="Three columns with forty dots each. With one grain the dots go from 17 to 27 mg, with ten grains from 18 to 21 mg, and with 100 grains they lie close to "
            "the line at 20 mg.")
def columns(c):
    page(c, FULL, 2.5)
    y0, u = 0.05, 0.38
    for m in range(16, 29, 2):
        y = y0 + u * (m - 13)
        c.segment((1.2, y), (12.8, y), color="light", width=0.5)
        c.text((0.95, y), str(m), size="footnotesize", pos="left")
    c.text((1.2, 6.1), "mean mass of one grain in mg", size="footnotesize", pos="right", color="mutedtext")
    c.segment((1.2, y0 + 7 * u), (12.8, y0 + 7 * u), color=MARK, width=1.1, dash="dashed")
    for k, (n, t) in enumerate(T.items()):
        x = 3.0 + 3.95 * k
        for i, m in enumerate(t):
            c.circle((x + 0.085 * (i - 19.5) * 0.9, y0 + u * (m - 13)), 0.075, width=0.4, color=RICE, fill=tint(RICE, 0.55))
        c.text((x, 0.45), f"mean of {n} grains" if n > 1 else "one grain")
