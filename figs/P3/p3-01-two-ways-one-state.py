"""P3, Chapter 1, fig:zer-two-ways-one-state. The two ways of ex:zer-two-ways-one-state on the map of p against V."""

import numpy as np
from _p3 import STRUT, tint
from _p3_01 import T1, T2, V1, V2, WORK_1, WORK_2, bar

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A, B, C, D = (V1, bar(V1, T1)), (V1, bar(V1, T2)), (V2, bar(V2, T2)), (V2, bar(V2, T1))
assert [round(q[1], 2) for q in (A, B, C, D)] == [2.49, 2.99, 1.50, 1.25]
ONE, TWO = "#BE123C", "#1D4ED8"


@figure("p3-01-two-ways-one-state", size=(FULL, 3.2), kind="graph", aspect="auto",
        alt="Pressure against volume. The start is at 10 litres and 2.49 bar, 300 kelvin. The end is at 20 litres and 1.50 bar, 360 kelvin. Way 1 goes straight up to 2.99 bar and then along the "
            "curve of 360 kelvin. Way 2 goes along the curve of 300 kelvin to 1.25 bar and then straight up. The area under way 2 is 1729 joules, and the strip between the two ways is 346 joules.")
def two_ways(c):
    ph.plot_frame(c, 6, 24, 0, 3.5, x="V", xunit="L", y="p", yunit="bar", xticks=(10, 15, 20), yticks=(0, 1, 2, 3))
    v = np.linspace(V1, V2, 80)
    hot, cold = list(zip(v, bar(v, T2), strict=True)), list(zip(v, bar(v, T1), strict=True))
    c.polygon([(V1, 0), *cold, (V2, 0)], fill=tint(TWO, 0.88), color=None)
    c.polygon([*cold, *hot[::-1]], fill=tint(ONE, 0.82), color=None)
    c.path([A, B], color=ONE, width=1.8)
    c.path(hot, color=ONE, width=1.8)
    c.path(cold, color=TWO, width=1.8)
    c.path([D, C], color=TWO, width=1.8)
    c.arrow((V1, 2.6), (V1, 2.88), color=ONE, width=1.8)
    c.arrow(hot[38], hot[42], color=ONE, width=1.8)
    c.arrow(cold[38], cold[42], color=TWO, width=1.8)
    c.arrow((V2, 1.3), (V2, 1.43), color=TWO, width=1.8)
    for q in (A, C):
        c.point(q, color="ink", r=3.4)
    c.text((9.75, 2.62), STRUT + "start:", pos="left", gap=0)
    c.text((9.75, 2.34), STRUT + "300 K", pos="left", gap=0)
    c.text((20.3, 1.64), STRUT + "end:", pos="right", gap=0)
    c.text((20.3, 1.36), STRUT + "360 K", pos="right", gap=0)
    c.text((12.6, 2.62), STRUT + "way 1, warm first", pos="right", color=ONE, gap=0)
    c.text((12.4, 1.42), STRUT + "way 2, expand first", color=TWO, gap=0)
    c.text((14.6, 0.7), STRUT + f"under way 2: {round(-WORK_2)} J", color=TWO)
    c.text((15.9, 2.27), STRUT + f"the strip: {round(WORK_2 - WORK_1)} J", pos="right", color=ONE, gap=0)
    c.path([(16.6, 2.14), (15.6, 1.76)], color="muted", width=0.6)
