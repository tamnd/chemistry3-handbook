"""E1, Chapter 6, fig:pan-hot-first. How fast the lowest 0.1 mm of an egg reaches 84 degrees, in a hot pan and in a cold one.

Left: a body at 10 degrees whose lower side is kept at 150 degrees from the start, T = 10 + 140 erfc(z / sqrt(4 a t)), with
a = 1.43e-7 m^2/s, the value of water, and z = 0.1 mm. Right: a pan from 20 degrees that gains 1 degree in each second; heat needs
about 0.1 s through this layer, so the layer has the temperature of the pan.
"""

import math

from _e1 import page
from _e1_06 import CHAIN, HOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A, Z = 1.43e-7, 1e-4


def layer(t):
    return 10 + 140 * math.erfc(Z / math.sqrt(4 * A * t)) if t > 1e-5 else 10


def when(goal=84.0):
    lo, hi = 1e-4, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if layer(m) < goal else (lo, m)
    return lo


@figure("e1-06-hot-before-food", size=(FULL, 2.4), kind="graph",
        alt="Two graphs of the temperature of the lowest 0.1 mm of an egg against time, with a dashed line at 84 degrees. Left, in a hot pan, the "
            "curve rises steeply and crosses the line after 0.09 seconds; the time axis ends at 0.3 seconds. Right, egg and cold pan together, a "
            "slow straight line crosses it after 64 seconds; the time axis ends at 90 seconds.")
def hot_first(c):
    page(c, FULL, 2.4)
    for x, words, f, end, ticks, cross, label in ((1.0, "into a hot pan, 150 °C", layer, 0.3, [0, 0.1, 0.2, 0.3], when(), "0.09 s"),
                                                  (7.9, "into a cold pan, then heat", lambda t: 20 + t, 90, [0, 30, 60, 90], 64.0, "64 s")):
        p = ph.Frame(c, (0, end), (0, 120), box=(x, 1.35, x + 4.9, 4.7))
        p.axes("", "", "", "", xticks=ticks, yticks=[0, 40, 80, 120])
        c.segment(p(0, 84), p(end, 84), color=HOT, width=0.9, dash="dashed")
        p.curve(f, 0, end, color=CHAIN)
        c.circle(p(cross, 84), 0.08, fill=CHAIN, color=CHAIN)
        c.segment(p(cross, 0), p(cross, 84), color="mutedtext", width=0.7, dash="dashed")
        c.text((x + 2.45, 5.75), words, pos="center")
        c.text((x + 0.2, 5.2), "°C", pos="right", gap=0)
        c.text((x + 2.45, 0.5), "time, s", pos="center")
        q = p(cross, 42)
        c.text((q[0] + (0.1 if cross < 1 else -0.1), q[1]), label, pos="right" if cross < 1 else "left")
    q = p(0, 84)
    c.text((q[0] + 0.15, q[1] + 0.27), "84 °C: ovalbumin opens", pos="right", gap=0, color=HOT)


if __name__ == "__main__":
    print(when())
