"""S14, Chapter 11, fig:gia-tape-and-graphite. Tape on graphite: press, fold, pull open."""

import math

from _s14_11 import CARBON, LONE, STRUT, page

from chb.figlib import FULL, figure

TAPE = "#C9A227"


def pile(c, x, y, n, long=1.3, gap=0.13):
    """Layers seen from the edge, with the lowest one at the height y."""
    for k in range(n):
        c.segment((x - long / 2, y + gap * k), (x + long / 2, y + gap * k), color=CARBON, width=2.4)


@figure("s14-11-tape-and-graphite", size=(FULL, 1.95), kind="apparatus",
        alt="Three steps from the side. 1: a strip of tape is pressed on a pile of dark layers. 2: the tape is folded, and a flake of eight layers sits between two sticky sides. "
            "3: the tape is pulled open, and each side has four layers.")
def tape_and_graphite(c):
    page(c, FULL, 1.95)
    # 1: tape on a lump of graphite
    pile(c, 2.1, 1.15, 13, long=2.6)
    c.segment((0.3, 2.92), (3.9, 2.92), color=TAPE, width=5.0)
    for x in (1.35, 2.85):
        c.arrow((x, 3.95), (x, 3.2), color=LONE, width=1.6)
    c.text((0.35, 3.35), STRUT + "tape", pos="right", gap=0)
    # 2: folded
    x, y, r = 7.55, 2.35, 0.6
    turn = [(x + r * math.cos(t), y + r * math.sin(t)) for t in (math.pi / 2 - math.pi * k / 24 for k in range(25))]
    c.path([(5.1, y + r), *turn, (5.1, y - r)], color=TAPE, width=5.0)
    pile(c, 6.0, y - 0.455, 8)
    for s in (-1, 1):
        c.arrow((6.0, y + 1.45 * s), (6.0, y + 0.8 * s), color=LONE, width=1.6)
    # 3: open
    a = math.radians(33)
    corner = (12.75, 1.75)
    low = lambda d, h: (corner[0] - d, corner[1] + h)                                                                             # noqa: E731
    top = lambda d, h: (corner[0] - d * math.cos(a) - h * math.sin(a), corner[1] + 0.25 + d * math.sin(a) - h * math.cos(a))      # noqa: E731
    c.path([low(3.6, 0), low(0, 0), (corner[0] + 0.12, corner[1] + 0.12), top(0, 0), top(3.6, 0)], color=TAPE, width=5.0)
    for at in (low, top):
        for k in range(4):
            c.segment(at(1.95, 0.17 + 0.13 * k), at(3.25, 0.17 + 0.13 * k), color=CARBON, width=2.4)
    c.arrow(top(3.45, -0.25), top(3.45, -0.9), color=LONE, width=1.6)
    for x, words in ((2.1, "1. press"), (6.4, "2. fold"), (11.1, "3. pull open")):
        c.text((x, 0.4), STRUT + words)
