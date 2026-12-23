"""A1, Chapter 2, fig:sep-door-adds. The iron that each door brings along, against a sample with 20 micrograms. By tens."""

import math

from _a1_02 import ANALYTE, STRUT, TITRANT, box, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.35
ADDS = (("water", 0.02), ("acid", 0.3), ("oxidising acid", 5), ("melt", 60))
SMALL, LARGE = 20, 5000
assert ADDS[2][1] / SMALL == 0.25 and ADDS[3][1] / SMALL == 3 and ADDS[3][1] / LARGE < 0.02


@figure("a1-02-what-the-door-adds", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars on a scale by tens, in micrograms of iron. Water brings 0.02, acid 0.3, oxidising acid 5, a melt 60. A dashed line at 20 is a sample with little iron; the bar "
            "of the oxidising acid is a quarter of it and the bar of the melt is above it. A line at 5000 is a sample with much iron, far above all bars.")
def adds(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 4), (-2, 4), box=(1.6, 0.8, 10.0, 5.25))
    for k in range(-2, 5):
        p = f(0, k)
        c.segment(p, (10.0, p[1]), color="light", width=0.6)
        c.text((1.5, p[1]), STRUT + ("0.01", "0.1", "1", "10", "100", "1000", r"10{,}000")[k + 2], pos="left")
    for i, (name, v) in enumerate(ADDS):
        a, b = f(i + 0.22, -2), f(i + 0.78, math.log10(v))
        bad = i > 1
        box(c, a[0], a[1], b[0], b[1], fill=tint(TITRANT if bad else "#6B7280", 0.5), color=TITRANT if bad else "#6B7280", width=1.1)
        c.text(((a[0] + b[0]) / 2, b[1]), STRUT + f"{v:g}", pos="below" if i == 2 else "above")
        c.text(((a[0] + b[0]) / 2, 0.4), STRUT + name)
    c.segment((1.6, 0.8), (10.0, 0.8), color="ink", width=1.0)
    c.segment((1.6, 0.8), (1.6, 5.4), color="ink", width=1.0)
    for v, t in ((SMALL, r"a sample with 20 $\mu$g"), (LARGE, r"a sample with 5000 $\mu$g")):
        y = f(0, math.log10(v))[1]
        c.segment((1.6, y), (10.1, y), color=ANALYTE, width=1.4, dash="dashed")
        c.text((10.2, y), STRUT + t, pos="right", color=ANALYTE)
    c.text((1.6, 5.65), STRUT + r"iron, $\mu$g", color="mutedtext")
