"""F1, Chapter 9, fig:eig-lab-expect. The time of one exchange against the sag of the string, computed, with the spread for 0.01 s in a period."""

import numpy as np

from _f1_09 import FIRST, KEEP
from _f1_09d import EXCHANGE, three_times

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-09-beat-data", size=(WIDE, 2.6), kind="graph",
        alt="A curve that falls from 60 seconds at a sag of 3 centimetres to 20 seconds at 10 centimetres and 14 seconds at 15 centimetres. A "
            "shaded band around it is wide on the left and narrow on the right. A point marks 10 centimetres and 20 seconds.")
def beat_data(c):
    f = ph.Frame(c, (0, 16), (0, 80), box=(0, 0, 8.2, 4.8))
    h = np.linspace(3.3, 15.5, 130)
    up, lo, mid = [], [], []
    for v in h:
        a, b, t = three_times(v / 100)
        mid.append(t)
        up.append(1 / (1 / b - 1 / a - 0.01 / b**2))
        lo.append(1 / (1 / b - 1 / a + 0.01 / b**2))
    keep = [i for i in range(len(h)) if 0 < up[i] < 80]
    c.region([f(h[i], up[i]) for i in keep] + [f(h[i], lo[i]) for i in reversed(range(len(h)))], color=FIRST, k=0.8)
    f.axes("", "", xticks=(0, 5, 10, 15), yticks=(0, 20, 40, 60, 80), over=0.2)
    c.path([f(u, v) for u, v in zip(h, mid, strict=True)], color=FIRST, width=1.8)
    p = f(10, EXCHANGE)
    c.path([f(10, 0), p, f(0, EXCHANGE)], color="muted", width=0.7, dash="dashed")
    c.point(p, color=KEEP, r=3.0)
    c.text((p[0] + 0.1, p[1] + 0.42), "the lab", pos="right", gap=0, color=KEEP)
    c.text((0, 5.4), "time of one exchange (s)", pos="right", gap=0)
    c.text((4.1, -0.95), "how far the string hangs down (cm)", pos="center", gap=0)
    c.view(-0.9, 8.9, -1.25, 5.7)
