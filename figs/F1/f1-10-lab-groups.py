"""F1, Chapter 10, fig:wav-lab-groups. The two groups of the whole record on a grid, to be read."""

import numpy as np

from _f1_10 import CH2, CH3, FIRST, QUARTET, SECOND, TRIPLET, line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HEIGHTS = [round(float(line(nu).real), 2) for nu, _ in QUARTET + TRIPLET]
assert sorted(HEIGHTS[:4]) == [0.13, 0.13, 0.38, 0.38] and sorted(HEIGHTS[4:]) == [0.38, 0.38, 0.75]


@figure("f1-10-lab-groups", size=(FULL, 3.2), kind="spectrum",
        alt="Two enlarged pieces of a spectrum on a grid of 2 Hz and 0.05 units. Left: lines at about minus 411.5, minus 418.5, minus 425.6 and minus 432.7 "
            "Hz, with the heights 0.13, 0.38, 0.38 and 0.13. Right: lines at about minus 1403.4, minus 1410.5 and minus 1417.6 Hz, with the heights "
            "0.38, 0.75 and 0.38.")
def lab_groups(c):
    for x0, first, centre, group, colour in ((0, -404, CH2, QUARTET, SECOND), (7.7, -1394, CH3, TRIPLET, FIRST)):
        f = ph.Frame(c, (0, 36), (0, 0.8), box=(x0, 0, x0 + 6.4, 5.4))
        for d in range(0, 37, 2):
            c.segment(f(d, 0), f(d, 0.8), color="muted", width=0.6 if (first - d) % 10 == 0 else 0.25)
        for k in range(17):
            c.segment(f(0, 0.05 * k), f(36, 0.05 * k), color="muted", width=0.6 if k % 4 == 0 else 0.25)
        nu = np.sort(np.concatenate([np.linspace(first - 36, first, 300)] + [q + np.linspace(-2, 2, 81) for q, _ in group]))
        c.curve(f.pts(first - nu, line(nu).real), color=colour, width=1.3)
        for v in range(first - 36, first + 1):
            if v % 10 == 0:
                c.text(f(first - v, 0), f"{v:,}".replace("-", "−"), pos="below", gap=4, tick=True)
        for v in (0, 0.2, 0.4, 0.6, 0.8):
            c.text(f(0, v), f"{v:g}", pos="left", gap=3, tick=True)
        c.text((x0 + 3.2, -1.0), "Hz", pos="center", gap=0)
        assert first - 36 < centre < first
    c.view(-0.8, 14.6, -1.3, 5.6)
