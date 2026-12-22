"""P1, Chapter 2, fig:mol-lab-one-pencil. The tube stands over one pencil, and never over both."""

import math

from _p1_02 import EURO1, MARK, tint

from chb.figlib import FULL, figure

GRAPHITE, WATER, STOP = tint("ink", 0.25), tint("accent", 0.86), "#B91C1C"
FLOOR, LEVEL, MOUTH = 0.25, 2.9, 1.75


def pencil(c, tip, dry):
    """A pencil from its wet point `tip` to its dry point `dry`."""
    (x0, y0), (x1, y1) = tip, dry
    long = math.hypot(x1 - x0, y1 - y0)
    u, n = ((x1 - x0) / long, (y1 - y0) / long), (-(y1 - y0) / long, (x1 - x0) / long)

    def at(s, h):
        return x0 + s * u[0] + h * n[0], y0 + s * u[1] + h * n[1]
    c.path([at(0.7, 0.24), at(long, 0.24), at(long, -0.24), at(0.7, -0.24)], closed=True, width=0.7, fill=tint(EURO1, 0.6))
    c.path([at(0, 0), at(0.7, 0.24), at(0.7, -0.24)], closed=True, width=0.6, fill=tint(EURO1, 0.88))
    c.path([at(0, 0), at(0.32, 0.11), at(0.32, -0.11)], closed=True, width=0.6, fill=GRAPHITE)


def bowl(c, x0, x1):
    c.path([(x0, FLOOR), (x1, FLOOR), (x1, LEVEL), (x0, LEVEL)], color=None, closed=True, fill=WATER)
    c.path([(x0, 3.7), (x0, FLOOR), (x1, FLOOR), (x1, 3.7)], width=1.8)
    c.segment((x0, LEVEL), (x1, LEVEL), color="accent", width=0.8)


def tube(c, x, half, top, gas):
    """An open tube with its mouth under water, its gas down to the height `gas`."""
    c.path([(x - half, MOUTH), (x + half, MOUTH), (x + half, gas), (x - half, gas)], color=None, closed=True, fill=WATER)
    c.path([(x - half, gas), (x + half, gas), (x + half, top), (x - half, top)], color=None, closed=True, fill="white")
    c.segment((x - half, gas), (x + half, gas), color="accent", width=1.0)
    c.path([(x - half, MOUTH), (x - half, top), (x - 0.18, top), (x - 0.18, top + 0.5)], width=1.2)
    c.path([(x + half, MOUTH), (x + half, top), (x + 0.18, top), (x + 0.18, top + 0.5)], width=1.2)
    c.circle((x, top + 0.6), 0.33, width=0.7, fill=tint("#7C2D12", 0.45))


def bubbles(c, spots):
    for x, y in spots:
        c.circle((x, y), 0.1, width=0.6, fill="white")


@figure("p1-02-lab-one-pencil", size=(FULL, 2.7), kind="apparatus",
        alt="Two bowls. On the left, marked yes, the open mouth of the tube is over the negative pencil only. The positive "
            "pencil is at the other end, at least 5 cm away, and its bubbles go into the air. On the right, crossed out "
            "with a large red cross and marked never, one wide tube stands over both pencils and catches both gases.")
def lab_one_pencil(c):
    bowl(c, 0.6, 11.0)
    pencil(c, (3.4, 0.75), (-0.2, 3.95))
    pencil(c, (8.6, 0.75), (12.2, 3.95))
    tube(c, 3.4, 0.62, 6.6, 5.0)
    bubbles(c, [(3.45, 1.3), (3.2, 2.1), (3.6, 2.9), (3.3, 3.8), (3.55, 4.5), (8.6, 1.4), (8.45, 2.0), (8.7, 2.6)])
    c.text((1.1, 5.8), "hydrogen", pos="center")
    c.text((8.2, 3.4), "oxygen, into the air", pos="center")
    c.segment((4.02, MOUTH), (4.02, 1.05), color=MARK, width=0.6, dash="dashed")
    c.arrow((4.6, 1.2), (4.07, 1.2), color=MARK, width=0.9)
    c.arrow((7.9, 1.2), (8.45, 1.2), color=MARK, width=0.9)
    c.text((6.25, 1.2), "5 cm or more", pos="center", color=MARK)
    c.text((5.8, -0.35), "(a) Yes: one pencil under the tube", pos="below", gap=0)
    s = 14.6
    bowl(c, s, s + 8.4)
    pencil(c, (s + 3.4, 0.75), (s - 0.2, 3.95))
    pencil(c, (s + 5.0, 0.75), (s + 8.6, 3.95))
    tube(c, s + 4.2, 1.7, 6.6, 4.6)
    bubbles(c, [(s + 3.4, 1.3), (s + 3.3, 2.3), (s + 3.6, 3.3), (s + 3.4, 4.1), (s + 5.0, 1.4), (s + 4.9, 2.6), (s + 5.1, 3.7)])
    c.text((s + 4.2, 5.95), "both", pos="center")
    c.text((s + 4.2, 5.25), "gases", pos="center")
    for a, b in (((s + 0.4, 0.0), (s + 8.0, 7.3)), ((s + 0.4, 7.3), (s + 8.0, 0.0))):
        c.segment(a, b, color=STOP, width=3.0)
    c.text((s + 4.2, -0.35), "(b) Never: both pencils", pos="below", gap=0, color=STOP)
