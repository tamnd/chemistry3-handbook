"""T6, Chapter 8, Section 3, question 1. Four tubes with one volume and one flow."""

import math

from _t6 import TUBE, page, says, tint, words
from _t6_08 import FULL, figure

H = 3.1
FILL_ = tint(TUBE, 0.82)


def straight(c, x, y, length, h):
    c.path([(x, y - h / 2), (x + length, y - h / 2), (x + length, y + h / 2), (x, y + h / 2)], closed=True, color=None, width=0, fill=FILL_)
    for s in (-1, 1):
        c.segment((x, y + s * h / 2), (x + length, y + s * h / 2), color=TUBE, width=1.6)
    c.arrow((x - 0.75, y), (x - 0.08, y), width=1.2)
    c.arrow((x + length + 0.08, y), (x + length + 0.75, y), width=1.2)


VOLUME = 10.0 * 0.22 ** 2


@figure("t6-08-check-long-thin", size=(FULL, H), kind="drawing",
        alt="Four tubes with the same volume. A is short and thick. B has a middle length and a middle width. C is long, thin and straight. D is as long and as thin as C, and it is laid in four bends.")
def way(c):
    page(c, FULL, H)

    def wide(length):
        return math.sqrt(VOLUME / length)

    words(c, 0.5, 6.6, "A")
    straight(c, 1.8, 6.6, 1.0, wide(1.0))
    words(c, 6.0, 6.6, "B")
    straight(c, 7.3, 6.6, 4.4, wide(4.4))
    words(c, 0.5, 5.2, "C")
    straight(c, 1.8, 5.2, 10.0, wide(10.0))
    words(c, 0.5, 3.0, "D")
    pts, w, gap = [], 1.62, 0.68
    for k in range(5):
        y, d = 4.1 - k * gap, 1 if k % 2 == 0 else -1
        a, b = (1.8, 1.8 + w) if d == 1 else (1.8 + w, 1.8)
        pts += [(a + (b - a) * i / 10, y) for i in range(11)]
        if k < 4:
            pts += [(b + d * gap / 2 * math.sin(math.pi * i / 10), y - gap / 2 + gap / 2 * math.cos(math.pi * i / 10)) for i in range(1, 10)]
    out = []
    for s in (-1, 1):
        line = []
        for i, (x, y) in enumerate(pts):
            (xa, ya), (xb, yb) = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
            n = math.hypot(xb - xa, yb - ya)
            line.append((x - s * wide(10) / 2 * (yb - ya) / n, y + s * wide(10) / 2 * (xb - xa) / n))
        out.append(line)
    c.path(out[0] + out[1][::-1], closed=True, color=None, width=0, fill=FILL_)
    for line in out:
        c.path(line, color=TUBE, width=1.6)
    c.arrow((1.05, 4.1), (1.72, 4.1), width=1.2)
    c.arrow((3.5, 1.38), (4.2, 1.38), width=1.2)
    words(c, 8.6, 2.9, ["The same volume, the same flow,", "a turbulent stream in all four."], colour="mutedtext")
    says(c, 13.3, 0.35, "drawn, not to scale")
