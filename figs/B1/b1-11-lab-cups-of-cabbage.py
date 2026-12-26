"""B1, Chapter 11, fig:lip-cups. Four cups with squares of red cabbage as we expect them after 30 minutes."""

import numpy as np
from _b1 import page
from _b1_11 import GREY, heading, say, tint
from chb.figlib import FULL, figure

COLOURS = "real"                                            # the violet of the cabbage and of the water
H = 2.4
LEAF, DYE = "#6B2C6E", "#8E3A8C"


@figure("b1-11-lab-cups-of-cabbage", size=(FULL, H), kind="drawing",
        alt="Four cups with ten squares of red cabbage at the bottom. Cold: the water has a trace of violet. Warm: the water is white and has a question mark. Salt: a trace of violet. Frozen: strong violet.")
def f(c):
    page(c, FULL, H)
    rng = np.random.default_rng(4)
    for k, (name, share) in enumerate((("cold", 0.12), ("warm", None), ("salt", 0.1), ("frozen", 0.72))):
        x, y, w, h = 1.75 + 3.32 * k, 1.25, 1.05, 3.5
        slope = lambda t: w + 0.28 * t / h
        c.polygon([(x - w, y), (x + w, y), (x + slope(2.8), y + 2.8), (x - slope(2.8), y + 2.8)], color=None, fill=tint(DYE, 1 - share) if share else "#F8FAFC")
        for j in range(10):
            p = np.array((x - 0.8 + 0.4 * (j % 5), y + 0.27 + 0.42 * (j // 5)))
            a = np.radians(rng.uniform(-25, 25))
            q = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * 0.15
            m = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
            c.polygon(p + q @ m.T, color="white", width=0.6, fill=tint(LEAF, 0.35) if name == "frozen" else LEAF)
        c.path([(x - slope(2.8), y + 2.8), (x + slope(2.8), y + 2.8)], color=GREY, width=0.8)
        c.path([(x - slope(h), y + h), (x - w, y), (x + w, y), (x + slope(h), y + h)], color=GREY, width=1.6)
        if share is None:
            heading(c, x, y + 1.85, "?")
        heading(c, x, 5.35, name)
    say(c, 6.73, 0.55, "after 30 minutes, as we expect it", GREY)
