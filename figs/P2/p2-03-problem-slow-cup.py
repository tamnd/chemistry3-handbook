"""P2, Chapter 3, fig:hea-problem-slow-cup. A cup whose reaction takes time, and its cooling curve drawn back to zero.

Computed from the exact solution, with k = 0.030 per second and a leak ten times that of the cup in Section 3.3.
"""

import math

from _p2_03 import HEAT_OUT, SYSTEM

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import physics as ph

K, LAM = 0.030, 1.5 / 433
F = K / (K - LAM)        # the drawn-back start, with the rise of a cup with no leak as the unit
small = 0.15 / 433
assert round(K / (K - small), 3) == 1.012 and round(math.log(K / (K - small)) / small, 1) == 33.5
TIMES = [2 * i for i in range(0, 181)]
curve = [(t, F * (math.exp(-LAM * t) - math.exp(-K * t))) for t in TIMES]


@figure("p2-03-problem-slow-cup", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The rise of the temperature against the time in a cup with a large leak. The curve climbs to three quarters of the rise "
            "with no leak and falls again. Its late part, drawn back to time zero as a dashed curve, meets the axis above the "
            "level of the cup with no leak. The area under the curve is shaded.")
def slow_cup(c):
    ph.plot_frame(c, 0, 360, 0, 1.3, x="t", y="", xunit="s", yunit=None, xticks=range(0, 361, 60), yticks=())
    c.label((0, 1.42), r"\theta", pos="center")
    c.polygon([*curve, (360, 0)], fill=tint(SYSTEM, 0.85), color=None, layer=BACK)
    c.path(curve, color=SYSTEM, width=1.5)
    c.path([(t, F * math.exp(-LAM * t)) for t in TIMES if t <= 200], color=HEAT_OUT, width=1.2, dash="dashed")
    c.segment((0, 1), (360, 1), color="muted", width=0.8, dash="dashed")
    c.point((0, F), color=HEAT_OUT, r=2.4)
    c.label((0, 1), r"\theta_0", pos="left", gap=3)
    c.text((130, 1.0), "a cup with no leak", pos="above right", gap=2)
    c.text((8, F + 0.03), "the late curve, drawn back", pos="right", gap=2, color=HEAT_OUT)
    c.text((150, 0.25), "area", pos="center", color=SYSTEM)
