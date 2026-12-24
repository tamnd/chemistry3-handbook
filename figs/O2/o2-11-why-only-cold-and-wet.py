"""O2, Chapter 11, fig:dzn-why-cold-and-wet. The ions far apart in cold water, and packed in a dry powder. No numbers."""

import math

import numpy as np
from _o2 import page
from _o2_11 import GREY, IN, OUT, RICH, at_angle, beaker, block, heading, say, tint

from chb.figlib import FULL, figure

H = 2.8


def ion(c, x, y, turn, gone=False):
    """One ion as a sign: a small six-cornered ring with its two nitrogen balls."""
    p = np.array([x, y])
    c.polygon([p + 0.17 * at_angle(turn + 60 * k) for k in range(6)], color="ink", width=0.7, fill="white")
    if not gone:
        for d in (0.27, 0.42):
            c.circle(p + d * at_angle(turn), 0.085, color="ink", width=0.5, fill=IN)


@figure("o2-11-why-only-cold-and-wet", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a glass with cold water. A few ions, drawn as small rings with two blue balls, stand far apart, and one bubble rises. Right: a dry powder in which the ions lie side by side. One of them in the middle has broken, red arrows lead from it to its neighbours, and a crowd of blue gas pairs flies off.")
def reason(c):
    page(c, FULL, H)
    heading(c, 3.2, 6.75, "in cold water")
    heading(c, 10.1, 6.75, "as a dry powder")
    c.segment((6.65, 0.2), (6.65, 6.9), color="light", width=0.8)
    beaker(c, 3.2, 1.75, 4.6, 4.3, tint("#60A5FA", 0.75), 0.82)
    rng = np.random.default_rng(4)
    ions = ((1.6, 2.5, 20), (3.1, 3.0, 130), (4.7, 2.4, 60), (1.9, 4.1, 250), (4.6, 4.2, 200))
    for x, y in rng.uniform((1.15, 1.95), (5.25, 5.0), (120, 2)):
        if min(math.hypot(x - a, y - b) for a, b, _ in ions) > 0.5 and math.hypot(x - 3.2, y - 4.4) > 0.35:
            c.circle((x, y), 0.045, color=None, fill="#3B82F6")
    for x, y, t in ions:
        ion(c, x, y, t)
    c.circle((3.2, 4.4), 0.2, color=GREY, width=0.9, fill="white")
    block(c, (3.2, 4.68), (3.2, 5.15), 0.05, GREY)
    say(c, 3.2, 1.2, "water takes the heat of each one,")
    say(c, 3.2, 0.72, "and the gas comes out slowly")
    middle = (10.1, 2.95)
    spots = []
    for j, n in enumerate((9, 8, 7, 5, 3)):
        spots += [(10.1 + 0.62 * (i - (n - 1) / 2), 1.95 + 0.5 * j) for i in range(n)]
    for i, (x, y) in enumerate(spots):
        gone = math.hypot(x - middle[0], y - middle[1]) < 0.3
        ion(c, x, y, 40 + 70 * (i % 5), gone)
        if gone:
            c.circle((x, y), 0.3, color=RICH, width=1.4)
            for t in (0, 60, 120, 180, 240, 300):
                block(c, np.array([x, y]) + 0.36 * at_angle(t), np.array([x, y]) + 0.78 * at_angle(t), 0.05, RICH)
    for x, y, t in ((8.0, 4.9, 30), (9.0, 5.5, 80), (10.1, 5.9, 10), (11.3, 5.6, 140), (12.3, 4.9, 60), (8.6, 4.3, 120), (11.7, 4.4, 20)):
        for s in (-0.085, 0.085):
            c.circle(np.array([x, y]) + s * at_angle(t), 0.1, color="ink", width=0.5, fill=IN)
    say(c, 10.1, 1.2, "one breaks and heats its neighbours,", OUT)
    say(c, 10.1, 0.72, "and all the gas comes at once", OUT)
