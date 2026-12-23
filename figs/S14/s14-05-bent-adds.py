"""S14, Chapter 5, fig:une-bent-adds. The arrows of sulfur dioxide with their walk, and the arrows of water with their sum."""

import math

import numpy as np
from _s14_05 import ARROW, DIPOLE, MARK, ball, page, rule, stick, vec, words
from chb.figlib import FULL, figure

HALF = math.radians(104.5 / 2)
STEP = DIPOLE["H2O"] / (2 * math.cos(HALF))
assert f"{STEP:.2f}" == "1.51" and DIPOLE["SO2"] == 1.63


def bent(c, o, angle, middle, end, far, order, rm, re, out):
    """A bent molecule that opens downward, with an arrow beside each bond. out=True: from the middle atom outward. Gives the arrows."""
    a, got = math.radians(angle / 2), []
    for s in (-1, 1):
        u = np.array([s * math.sin(a), -math.cos(a)])
        stick(c, o, np.array(o) + far * u, order)
    for s in (-1, 1):
        u = np.array([s * math.sin(a), -math.cos(a)])
        w = np.array([s * math.cos(a), math.sin(a)])
        ball(c, np.array(o) + far * u, end, re)
        p, q = np.array(o) + 0.25 * u + 0.62 * w, np.array(o) + (far - 0.1) * u + 0.62 * w
        vec(c, p if out else q, q if out else p)
        got.append((q - p) if out else (p - q))
    ball(c, o, middle, rm)
    return got


@figure("s14-05-bent-adds", size=(FULL, 2.3), kind="drawing",
        alt="Left, bent sulfur dioxide with an arrow from each O to S. Beside it the two arrows stand tip to tail, and a thick arrow goes straight up from "
            "the start to the end. Right, bent water with an arrow from O to each H, and a thick arrow straight down from O between the two H.")
def adds(c):
    page(c, FULL, 2.3)
    one, two = bent(c, (2.55, 4.2), 119.5, "S", "O", 1.75, 2, 0.42, 0.4, False)
    start = np.array([6.35, 2.25])
    mid = start + one
    end = mid + two
    vec(c, start, mid)
    vec(c, mid, end)
    c.arrow(start, end, color=MARK, width=3.4)
    c.circle(start, 0.09, fill="ink", color=None)
    words(c, (6.35, 1.75), "start", size="footnotesize")
    words(c, (5.3, 3.75), "the sum", size="footnotesize", colour=MARK)
    c.label((2.55, 0.75), r"\mathrm{SO_2}", pos="center")
    words(c, (6.35, 0.75), "the walk")
    rule(c, 8.15, 0.4, 5.5)
    o = np.array([10.75, 4.25])
    a, b = bent(c, tuple(o), 104.5, "O", "H", 1.75, 1, 0.42, 0.34, True)
    down = a + b
    assert abs(down[0]) < 1e-9 and down[1] < 0
    c.arrow(o + (0, -0.55), o + (0, -0.55) + down, color=MARK, width=3.4)
    words(c, (11.85, 1.75), "the sum", size="footnotesize", colour=MARK)
    c.label((10.75, 0.75), r"\mathrm{H_2O}", pos="center")
    assert ARROW != MARK
