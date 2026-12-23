"""A1, Chapter 2, fig:sep-recovery-line. Found against added for a method with a recovery of 90 percent, with small scatter."""

import numpy as np
from _a1_02 import ANALYTE, STRUT, TITRANT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.7
START, SLOPE = 4.10, 0.90
ADDED = (0, 1, 2, 3, 4, 5, 6)
FOUND = (4.10, 5.05, 5.86, 6.83, 7.68, 8.60, 9.52)          # invented, close to the line
fit = np.polyfit(ADDED, FOUND, 1)
assert round(fit[0], 2) == SLOPE and round(fit[1], 1) == 4.1 and FOUND[5] == 8.60


@figure("a1-02-recovery-on-a-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="Found iron against added iron, both in milligrams. Seven points from 0 to 6 added lie on a line that starts at 4.10 and rises by 0.90 for each milligram. A dashed line from the same "
            "start rises by 1 for each milligram.")
def line(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 6.5), (0, 11), box=(1.5, 1.05, 12.4, 6.1))
    f.axes("", "", "", "", xticks=range(7), yticks=(0, 2, 4, 6, 8, 10), grid=True)
    c.text((1.65, 6.5), STRUT + "found, mg", pos="right", color="mutedtext")
    c.text((7.0, 0.25), STRUT + "added before the first step, mg", color="mutedtext")
    c.segment(f(0, START), f(6.4, START + 6.4), color="muted", width=1.2, dash="dashed")
    c.segment(f(0, START), f(6.4, START + SLOPE * 6.4), color=ANALYTE, width=1.8)
    for x, y in zip(ADDED, FOUND, strict=True):
        c.circle(f(x, y), 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
    a, b, d = f(2, START + 2 * SLOPE), f(5, START + 2 * SLOPE), f(5, START + 5 * SLOPE)
    c.path([a, b, d], color=TITRANT, width=1.2)
    c.text(((a[0] + b[0]) / 2, a[1]), STRUT + "3 mg more added", pos="below", color=TITRANT)
    c.text((b[0] + 0.1, (b[1] + d[1]) / 2), STRUT + "2.7 mg more found", pos="right", color=TITRANT)
    p = f(0, START)
    c.text((p[0] + 0.25, p[1] - 0.15), STRUT + "4.10 mg without an addition", pos="below right", color=ANALYTE)
    c.text(f(3.6, 9.1), STRUT + "no loss", color="mutedtext")
    assert round(3 * SLOPE, 1) == 2.7
