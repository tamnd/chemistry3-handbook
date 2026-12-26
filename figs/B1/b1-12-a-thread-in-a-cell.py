"""B1, Chapter 12, fig:dna-thread. A cell of 5 cm with a piece of its thread, and 760 dashes for the 760 lengths of the cell."""

import math

import numpy as np
from _b1 import DNA, page, tint
from _b1_12 import GREY, WET, say
from chb.figlib import FULL, figure

H, LONG, ACROSS, TIMES = 3.0, 5.0, 2.0, 760
FINE = 0.05 / 25.4 * 72.27                                  # 0.05 mm in pt


@figure("b1-12-a-thread-in-a-cell", size=(FULL, H), kind="drawing",
        alt="Left, a cell with round ends, drawn 5 centimetres long, with a tangle of a hair-thin blue line in it. Right, a field of 760 short blue dashes in 20 rows of 38. Each dash stands for one length of the cell, so all together they are the length of the thread.")
def f(c):
    page(c, FULL, H)
    x0, y0 = 0.35, 3.1
    c.rounded_rect(x0, y0, x0 + LONG, y0 + ACROSS, ACROSS / 2 - 0.01, color=WET, width=1.4, fill=tint(WET, 0.92))
    o = np.array([x0 + LONG / 2, y0 + ACROSS / 2])
    t = np.linspace(0, 2 * math.pi, 2600)
    rng = np.random.default_rng(12)
    u, v = (sum(rng.normal(0, 1) * np.sin(k * t + rng.uniform(0, 6.28)) for k in range(5, 24)) for _ in range(2))
    r = np.hypot(u, v)
    fit = np.tanh(r / 4) / np.maximum(r, 1e-9)
    way = np.stack([o[0] + 1.95 * u * fit, o[1] + 0.8 * v * fit], axis=1)
    drawn = float(np.sum(np.hypot(*np.diff(way, axis=0).T))) / 100
    for a in range(0, len(way) - 1, 100):
        c.path(way[a:a + 101], color=DNA, width=FINE)
    c.path([(x0, 2.7), (x0 + LONG, 2.7)], color="ink", width=0.8, arrow="<->")
    say(c, o[0], 2.3, "the cell, 5 cm long")
    say(c, o[0], 1.75, f"in it only {drawn:.1f} m of the 38 m", GREY)
    say(c, o[0], 5.75, "the thread, 0.05 mm thick", DNA)
    left, top, dx, dy = 6.3, 6.35, 0.182, 0.262
    for k in range(TIMES):
        i, j = k % 38, k // 38
        c.segment((left + dx * i, top - dy * j), (left + dx * i + 0.12, top - dy * j), color=DNA, width=0.9)
    say(c, left + dx * 19, 6.95, "760 dashes")
    say(c, left + dx * 19, 0.8, "one dash: one length of the cell", GREY)
