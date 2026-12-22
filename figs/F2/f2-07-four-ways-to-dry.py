"""F2, Chapter 7, fig:cry-four-ways. Open air, paper, a closed jar with a drying agent, and warm air."""

from _f2_06 import HOT
from _f2_07 import PAPER, SAND, STEEL, heap, tint

from chb.figlib import FULL, figure


def dish(c, x, y, w=6.4, h=0.7):
    """A flat dish with a thin layer in it."""
    c.path([(x - w / 2 + 0.5, y + 0.1), (x + w / 2 - 0.5, y + 0.1), (x + w / 2 - 0.35, y + 0.4), (x - w / 2 + 0.35, y + 0.4)], closed=True, fill=tint(SAND, 0.5), color=SAND, width=0.6)
    c.path([(x - w / 2, y + h), (x - w / 2 + 0.45, y), (x + w / 2 - 0.45, y), (x + w / 2, y + h)], width=1.2)


@figure("f2-07-four-ways-to-dry", size=(FULL, 1.9), panels=4, cols=4, kind="apparatus",
        alt="Four pictures. A flat dish with a thin layer of solid under a bridge of paper. Crystals pressed between two sheets of paper. A closed jar with a dish on a plate full of holes over a layer "
            "of grains. A dish in a box with a glowing coil and arrows of rising air.")
def ways(a, b, c, d):
    for k in (a, b, c, d):
        k.view(-4.6, 4.6, -0.5, 8.2)
        k.segment((-4.3, -0.12), (4.3, -0.12), color=STEEL, width=2.4)
    dish(a, 0, 0)
    a.path([(-3.9, 1.6), (0, 2.5), (3.9, 1.6)], color=PAPER, width=1.4)
    for x in (-1.8, 0.0, 1.8):
        a.arrow((x, 0.8), (x + (0.9 if x > 0 else -0.9 if x < 0 else 0), 4.4), color="#3B78A8", width=1.2)
    for y in (0.0, 1.45):
        b.rounded_rect(-3.4, y, 3.4, y + 0.55, 0.05, fill="white", color=PAPER, width=1.0)
        b.segment((-3.3, y + 0.28), (3.3, y + 0.28), color=PAPER, width=0.6)
    heap(b, 0, 0.55, 5.0, 0.85)
    for x in (-1.6, 1.6):
        b.arrow((x, 4.4), (x, 2.2), color=STEEL, width=1.6)
    c.path([(-3.2, 0), (3.2, 0), (3.2, 5.6), (-3.2, 5.6)], closed=True, width=1.4)
    c.path([(-3.7, 5.6), (3.7, 5.6), (2.6, 6.7), (0.5, 7.0), (0.5, 7.6), (-0.5, 7.6), (-0.5, 7.0), (-2.6, 6.7)], closed=True, fill=tint(STEEL, 0.85), width=1.2)
    heap(c, 0, 0.08, 6.0, 1.2, colour="#3B78A8")
    c.segment((-3.1, 2.2), (3.1, 2.2), color=STEEL, width=2.2, dash="dotted")
    dish(c, 0, 2.35, 4.6)
    for x in (-1.2, 1.2):
        c.arrow((x, 3.9), (x * 2.1, 1.5), color="#3B78A8", width=1.1)
    d.rounded_rect(-4.0, 0, 4.0, 7.2, 0.3, fill=tint(STEEL, 0.9), width=1.4)
    d.path([(-3.0 + 0.5 * k, 0.8 + 0.3 * (k % 2)) for k in range(13)], color=HOT, width=1.8)
    d.segment((-3.8, 2.6), (3.8, 2.6), color=STEEL, width=1.8, dash="dashed")
    dish(d, 0, 2.75, 5.4)
    for x in (-1.6, 0, 1.6):
        d.arrow((x, 4.0), (x, 6.2), color=HOT, width=1.2)
