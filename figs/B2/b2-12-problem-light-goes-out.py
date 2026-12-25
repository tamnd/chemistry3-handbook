"""B2, Chapter 12: two levels after the lamp goes out. The numbers are invented."""

import math

from _b2_12 import BLUE, SUN, graph, page, words

from chb.figlib import BACK, FULL, figure

H = 2.4


@figure("b2-12-problem-light-goes-out", size=(FULL, H), aspect="auto", kind="graph",
        alt="Levels of two substances against the time in seconds. Until time zero both are level. Then line A rises from 4 to nearly 7, and line B falls from 4.6 toward 1. "
            "A bar above the graph shows light until zero and dark after it.")
def dark(c):
    page(c, FULL, H)
    f = graph(c, (-30, 90), (0, 8), (1.5, 1.2, 12.6, 5.0), (-30, 0, 30, 60, 90), (0, 2, 4, 6, 8), "time in s", "", xl=(r"$-30$", "0", "30", "60", "90"))
    c.polygon([f(0, 0), f(90, 0), f(90, 8), f(0, 8)], fill="#E9EBEF", color="#E9EBEF", width=0.1, layer=BACK)
    words(c, 1.4, 5.35, "level", pos="right")
    words(c, *f(-12, 8.7), "light", SUN)
    words(c, *f(45, 8.7), "dark", "mutedtext")
    ts = [k for k in range(0, 91, 2)]
    c.path([f(-30, 4.0), f(0, 4.0)] + [f(t, 7.0 - 3.0 * math.exp(-t / 18)) for t in ts[1:]], color=SUN, width=2.0)
    c.path([f(-30, 4.8), f(0, 4.8)] + [f(t, 1.0 + 3.8 * math.exp(-t / 15)) for t in ts[1:]], color=BLUE, width=2.0, dash="dashed")
    words(c, f(90, 7)[0] + 0.15, f(90, 7)[1], "1", SUN, "right")
    words(c, f(90, 1)[0] + 0.15, f(90, 1)[1], "2", BLUE, "right")
