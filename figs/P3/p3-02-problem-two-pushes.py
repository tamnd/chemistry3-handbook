"""P3, Chapter 2, fig:acc-problem-two-pushes. From 24.9 L to 12.5 L: way S in a bath of 300 K, way F without heat and then cooled."""

import numpy as np
from _p3 import STRUT
from _p3_02 import COOL, HOT, litres

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

V1, V2, RT = litres(300, 1), 12.5, 300 * 0.08314462618
TOP = 300 * (V1 / V2) ** 0.4
assert round(V1, 1) == 24.9 and round(TOP) == 395 or round(TOP) == 396


@figure("p3-02-problem-two-pushes", size=(WIDE, 2.6), kind="graph", aspect="auto",
        alt="Pressure against volume. Way S goes along the curve of 300 kelvin from A at 24.9 litres to B at 12.5 litres. Way F goes along a steeper curve to a higher pressure at 12.5 litres and then straight down to B.")
def pushes(c):
    ph.plot_frame(c, 10, 28, 0, 3.0, x="V", xunit="L", y="p", yunit="bar", xticks=(12.5, 15, 20, 25), yticks=(0, 1, 2), xticklabels=("12.5", "15", "20", "25"))
    v = np.linspace(V2, V1, 80)
    slow, fast = [(a, RT / a) for a in v], [(a, (V1 / a) ** 1.4) for a in v]
    c.path(slow, color=COOL, width=2.2)
    c.path(fast, color=HOT, width=2.2)
    c.segment(fast[0], slow[0], color=HOT, width=2.2)
    for pts, k, colour in ((slow, 38, COOL), (fast, 38, HOT)):
        c.arrow(pts[k + 3], pts[k], color=colour, width=2.2)
    c.arrow((V2, 2.4), (V2, 2.25), color=HOT, width=2.2)
    for q, name, side in ((slow[-1], "A", "above right"), (slow[0], "B", "below left")):
        c.point(q, color="ink", r=3.4)
        c.text(q, name, pos=side, gap=3)
    c.text((18.6, 1.72), "F", color=HOT)
    c.text((16.6, 1.22), "S", color=COOL)
