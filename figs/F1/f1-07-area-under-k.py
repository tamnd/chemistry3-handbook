"""F1, Chapter 7, fig:req-area-under-k. The constant of 1850 in five parts of the day, and the logarithm as the area."""

import math

from _f1_04 import END, T, TURN
from _f1_07 import A, B

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

LEFT = {float(t): (float(a) - END) / (float(TURN[0]) - END) for t, a in zip(T, TURN)}
CUTS = (0, 120, 240, 330, 450, 630)
RATE = [1000 * math.log(LEFT[a] / LEFT[b]) / (b - a) for a, b in zip(CUTS, CUTS[1:])]
AREA = sum(r * (b - a) for r, a, b in zip(RATE, CUTS, CUTS[1:])) / 1000
PARTS = [round(r, 1) for r in RATE]
assert (PARTS[2], PARTS[4]) == (3.8, 2.8) and abs(AREA + math.log(LEFT[630])) < 1e-9 and round(AREA, 2) == 2.03


@figure("f1-07-area-under-k", size=(FULL, 2.6), kind="graph",
        alt="Five blocks side by side over the day from 0 to 630 minutes. Their heights are the constant in thousandths per minute. The block from 240 to 330 minutes is the highest with 3.8, "
            "and the last one is the lowest with 2.8. A dashed line at 3.15 is the constant of the first two hours, from the best line through the first nine readings.")
def area_under_k(c):
    f = ph.Frame(c, (0, 660), (0, 4.4), box=(0, 0, 18.4, 5.6))
    for r, a, b in zip(RATE, CUTS, CUTS[1:]):
        c.polygon([f(a, 0), f(b, 0), f(b, r), f(a, r)], fill=tint(B, 0.75), color=B, width=1.0)
        c.text(f((a + b) / 2, r / 2), f"{r:.1f}", pos="center", color=B)
    f.axes("t", "", "min", "", xticks=(0, 120, 240, 330, 450, 630), yticks=(0, 1, 2, 3, 4), over=0.25)
    c.segment(f(0, 3.15), f(660, 3.15), color=A, width=1.3, dash="dashed")
    c.text(f(10, 4.05), "15.5 °C", pos="right", gap=0, color="muted")
    c.text(f(336, 4.05), "18 °C", pos="right", gap=0, color="muted")
    c.text(f(625, 4.05), "14.5 °C", pos="left", gap=0, color="muted")
    c.text((0.1, 6.35), "k in thousandths per minute", pos="right", gap=0)
    c.view(-0.8, 20.0, -1.1, 6.7)
