"""F3, Chapter 5, fig:bud-lab-setup. The way of the jug: empty, filled at the sink, dried and weighed, poured out."""

from _f3_04 import kitchen_scale
from _f3_05 import JUG_WATER, MEAN, READ

from chb.figlib import BACK, FULL, figure, tint

EMPTY = 142                                            # the mass of the empty jug, invented


def jug(c, x, y, k=1.0, water=True):
    """A plastic jug in section, (x, y) the middle of its floor, with its mark."""
    def p(u, v):
        return (x + k * u, y + k * v)
    if water:
        c.polygon([p(-1.7, 0), p(1.7, 0), p(1.7, 2.2), p(-1.7, 2.2)], color=None, fill=tint(READ, 0.6))
    c.path([p(-2.0, 3.35), p(-1.7, 3.1), p(-1.7, 0), p(1.7, 0), p(1.7, 3.2)], width=1.0)
    c.path([p(1.7, 2.8), p(2.4, 2.6), p(2.4, 0.9), p(1.7, 0.7)], width=1.0)
    c.segment(p(-1.7, 2.2), p(-0.9, 2.2), color=MEAN, width=1.4)


@figure("f3-05-lab-setup", size=(FULL, 2.2), kind="apparatus",
        alt="Four small pictures in a row. The empty jug on a kitchen scale that shows 142 grams. The jug beside the sink with a teaspoon above it, "
            "water at the mark, and an eye at the height of the water. The dried jug on the scale, which shows 649 grams. The jug pours its water "
            "into a bowl.")
def lab_setup(c):
    c.segment((-3.6, 0), (32.5, 0), color="muted", width=0.8, layer=BACK)
    for x, shown, water in ((0, EMPTY, False), (19, EMPTY + JUG_WATER[0], True)):
        top = kitchen_scale(c, x, 0, f"{shown} g", w=6.4)
        jug(c, x, top + 0.03, water=water)
    x = 9
    jug(c, x, 0.05, 1.25)
    c.path([(x - 2.0, 5.9), (x + 1.4, 4.7)], width=1.4, color="muted")
    c.polygon([(x + 1.2, 4.95), (x + 1.9, 4.75), (x + 1.6, 4.3), (x + 1.0, 4.4)], width=0.7, fill="white")
    c.segment((x + 1.3, 4.2), (x + 1.3, 3.75), color=READ, width=1.4)
    level = 0.05 + 1.25 * 2.2
    c.segment((x - 5.0, level), (x - 2.3, level), color=MEAN, width=0.8, dash="dashed")
    c.path([(x - 6.1, level + 0.45), (x - 5.4, level + 0.35), (x - 5.05, level), (x - 5.4, level - 0.35), (x - 6.1, level - 0.45)], width=1.0)
    c.point((x - 5.35, level), r=2.0)
    x = 28.5
    c.polygon([(x - 3.0, 1.6), (x + 3.0, 1.6), (x + 2.2, 0.1), (x - 2.2, 0.1)], color=None, fill=tint(READ, 0.6))
    c.path([(x - 3.6, 2.6), (x - 2.2, 0.05), (x + 2.2, 0.05), (x + 3.6, 2.6)], width=1.0)
    # the jug, tilted to the left
    c.polygon([(x - 0.4, 4.5), (x + 2.35, 3.9), (x + 3.1, 6.4)], color=None, fill=tint(READ, 0.6))
    c.path([(x - 0.9, 4.75), (x - 0.4, 4.5), (x + 2.35, 3.9), (x + 3.6, 7.2), (x + 0.4, 8.2)], width=1.0)
    c.path([(x - 0.9, 4.75), (x - 1.25, 3.7), (x - 1.3, 1.7)], color=READ, width=2.0)
    for x, one, two in ((0, "1. the empty", "jug"), (9, "2. to the mark,", "eye at the height"), (19, "3. dry outside,", "then weigh"),
                        (28.5, "4. keep the water", "for the next filling")):
        c.text((x, -0.8), one)
        c.text((x, -1.7), two)
