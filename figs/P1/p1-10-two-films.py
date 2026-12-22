"""P1, Chapter 10, fig:lew-two-films. Two films of ozone: the wrong one jumps, the right one does not."""

import numpy as np
from _p1_10 import BAD, LENGTH, MARK, Dots, draw

from chb.figlib import FULL, figure, tint

A = np.radians(116.8 / 2)
LONG, SHORT, SAME = LENGTH["H2O2"], LENGTH["O2"], LENGTH["O3"]


def frame(c, x, y, left, right, orders):
    k = 0.72 / SAME
    s = [("O", 0, 0), ("O", k * left * np.sin(A), k * left * np.cos(A)), ("O", k * (left + right) * np.sin(A), k * (left - right) * np.cos(A))]
    draw(c, Dots(s, {(0, 1): orders[0], (1, 2): orders[1]}), (x, y), bond=1.0, signs=False, lone=False)


@figure("p1-10-two-films", size=(FULL, 2.35), kind="drawing",
        alt="Two strips of film with five frames each. In the upper strip, marked wrong, ozone has its double bond in turn on "
            "the right and on the left, and the lengths change. In the lower strip, marked right, all five frames are the same, "
            "with two equal bonds.")
def films(c):
    c.fixed = 1.0
    for y, col, word in ((2.55, BAD, "wrong"), (0, MARK, "right")):
        c.polygon([(1.5, y - 0.45), (12.75, y - 0.45), (12.75, y + 1.45), (1.5, y + 1.45)], width=1.2, color=col, fill="white")
        for k in range(1, 5):
            c.segment((1.5 + 2.25 * k, y - 0.45), (1.5 + 2.25 * k, y + 1.45), color=col, width=1.0)
        for k in range(29):
            for yy in (y - 0.32, y + 1.32):
                c.polygon([(1.62 + 0.39 * k + a, yy + b) for a, b in ((0, -0.06), (0.14, -0.06), (0.14, 0.06), (0, 0.06))], width=0.4, color=col, fill=tint(col, 0.6))
        c.text((1.25, y + 0.5), word, pos="left", gap=0, color=col)
    for k in range(5):
        x = 1.5 + 2.25 * k + 0.52
        a, b, o = (LONG, SHORT, (1, 2)) if k % 2 == 0 else (SHORT, LONG, (2, 1))
        frame(c, x, 2.55 + 0.27, a, b, o)
        frame(c, x, 0.27, SAME, SAME, (1, 1))
        at = [(x, 0.27), (x + 0.72 * np.sin(A), 0.27 + 0.72 * np.cos(A)), (x + 1.44 * np.sin(A), 0.27)]
        for i, j in ((0, 1), (2, 1)):
            p, q = np.array(at[i]), np.array(at[j])
            u = (q - p) / np.hypot(*(q - p))
            n = np.array([u[1], -u[0]]) * (1 if i == 0 else -1)
            c.segment(p + 0.2 * u + 0.11 * n, q - 0.2 * u + 0.11 * n, width=1.1, dash="dashed", color=MARK)
