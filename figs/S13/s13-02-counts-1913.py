"""S13, Chapter 2, fig:foi-counts. The counts of 1913 for gold against the angle, on a scale of tens."""

import math

from _s13_02 import BACKWAY, COUNT

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

assert COUNT[15] == 132000 and COUNT[150] == 33.1 and round(COUNT[15] / COUNT[150], -3) == 4000


@figure("s13-02-counts-1913", size=(WIDE, 2.55), aspect="auto", kind="graph",
        alt="Counts against the angle from 0 to 180 degrees. Each step up the axis is ten times more. Eleven dots fall from "
            "132,000 at 15 degrees to 33 at 150 degrees: steep at first, and nearly flat at the end. None of them is at zero.")
def counts_1913(c):
    ph.plot_frame(c, 0, 180, 1, 5.5, x="", y="", xticks=(0, 30, 60, 90, 120, 150, 180), yticks=())
    for k in range(1, 6):
        c.segment((0, k), (180, k), color="light", width=0.4)
        c.label((0, k), ("10", "100", "1000", "10{,}000", "100{,}000")[k - 1], pos="left", gap=4)
    pts = [(a, math.log10(n)) for a, n in sorted(COUNT.items())]
    c.path(pts, color="light", width=1.0)
    c.points([p for p in pts if p[0] < 90], color="ink", r=2.4)
    c.points([p for p in pts if p[0] > 90], color=BACKWAY, r=2.4)
    for a, words, pos in ((15, "132,000", "right"), (30, "7800", "right"), (60, "477", "above right"), (150, "33", "above")):
        c.text((a, math.log10(COUNT[a])), words, pos=pos, gap=5, color=BACKWAY if a > 90 else "ink")
    c.text((0, 5.5), "count", pos="above right", gap=3)
    c.text((90, 1), "angle in degrees", pos="below", gap=17)
    c.text((135, 2.35), "came back", pos="center", color=BACKWAY)
