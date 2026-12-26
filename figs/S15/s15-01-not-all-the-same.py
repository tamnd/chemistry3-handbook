"""S15, Chapter 1, fig:gra-not-all-the-same. The masses of sixty invented grains of rice."""

import statistics

from _s15 import MARK, page
from _s15_01 import RICE, sixty_grains

from chb.figlib import WIDE, figure, tint

M = sixty_grains()
assert round(min(M)) == 14 and round(max(M)) == 26 and abs(statistics.fmean(M) - 20) < 1e-9


@figure("s15-01-not-all-the-same", size=(WIDE, 1.75), kind="graph",
        alt="A line from 12 to 28 mg with sixty dots in piles above it, marked as made up. The piles are highest near 20 mg, where a dashed line marks the mean. The outermost "
            "dots are at 14 and 26 mg.")
def dots(c):
    page(c, WIDE, 1.75)
    x0, u = 0.9, 0.56
    c.path([(x0 - 0.2, 0.95), (x0 + 16 * u + 0.4, 0.95)], width=1.0, arrow="->")
    for m in range(12, 29, 2):
        x = x0 + u * (m - 12)
        c.segment((x, 0.83), (x, 0.95), width=0.8)
        c.text((x, 0.6), str(m), size="footnotesize")
    c.text((x0 + 8 * u, 0.15), "mass of one grain in mg", size="footnotesize", color="mutedtext")
    count = {}
    for m in sorted(M):
        k = round(m)
        count[k] = count.get(k, 0) + 1
        c.circle((x0 + u * (k - 12), 0.95 + 0.25 * count[k] - 0.1), 0.11, width=0.5, color=RICE, fill=tint(RICE, 0.6))
    high = 1.05 + 0.25 * max(count.values())
    c.segment((x0 + 8 * u, 0.95), (x0 + 8 * u, high + 0.35), color=MARK, width=1.1, dash="dashed")
    c.text((x0 + 8 * u, high + 0.45), "mean 20 mg", pos="right", color=MARK)
    c.text((x0 - 0.2, high + 0.2), "made up", pos="right", color="mutedtext")
