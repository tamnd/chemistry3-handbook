"""S13, Chapter 6, fig:tea-sodium-prices-tens. The eleven prices of sodium on a scale of tens."""

import math

from _s13 import page
from _s13_06 import PRICES

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NA = PRICES["Na"]


@figure("s13-06-sodium-prices-tens", size=(FULL, 2.8), kind="graph",
        alt="The eleven prices of sodium as points on a scale where each step upward is ten times as much: 1, 10, 100, 1000 "
            "electronvolts. The first point lies at 5. A leap leads to 47, and eight points climb slowly to 300. A second leap leads "
            "to the last two at 1465 and 1649.")
def tens(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 11.6), (0, 3.5), box=(1.4, 1.1, 12.8, 6.3))
    f.axes("", r"\text{Price}", "", "eV", xticks=range(1, 12), yticks=(0, 1, 2, 3), yticklabels=["1", "10", "100", "1000"], grid=True)
    pts = [(k, math.log10(v)) for k, v in enumerate(NA, 1)]
    for a, b in ((0, 1), (1, 9), (9, 11)):
        if b - a > 1:
            c.path([f(*p) for p in pts[a:b]], color="accent", width=1.2)
    for a in (0, 8):
        c.path([f(*pts[a]), f(*pts[a + 1])], color="muted", width=0.9, dash="dashed")
    for p in pts:
        c.point(f(*p), r=2.8, color="accent")
    c.text(f(1.75, 1.05), "a leap", pos="right", gap=6)
    c.text(f(9.3, 2.95), "a leap", pos="left", gap=4)
    c.text((7.1, 0.35), "Number of the electron")
