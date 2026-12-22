"""F3, Chapter 1, fig:val-lab-setup. The set-up of the home lab: a syringe over a cup on a scale, and a jug read at its height."""

import math

from _f3_01 import MEAN, READ, tint
from _f3_04 import kitchen_scale

from chb.figlib import FULL, figure


def syringe(c, x, y):
    """A syringe that points down, with its tip at (x, y) and half full."""
    c.polygon([(x - 0.28, y + 0.55), (x + 0.28, y + 0.55), (x + 0.28, y + 1.9), (x - 0.28, y + 1.9)], color=None, fill=tint(READ, 0.55))
    c.polygon([(x - 0.28, y + 1.9), (x + 0.28, y + 1.9), (x + 0.28, y + 2.1), (x - 0.28, y + 2.1)], color=None, fill="muted")
    c.path([(x - 0.28, y + 3.1), (x - 0.28, y + 0.55), (x - 0.09, y + 0.55), (x - 0.09, y), (x + 0.09, y), (x + 0.09, y + 0.55),
            (x + 0.28, y + 0.55), (x + 0.28, y + 3.1)], width=1.0)
    c.segment((x - 0.55, y + 3.1), (x + 0.55, y + 3.1), width=1.3)
    c.polygon([(x - 0.09, y + 2.1), (x + 0.09, y + 2.1), (x + 0.09, y + 3.9), (x - 0.09, y + 3.9)], width=0.6, fill="white")
    c.segment((x - 0.4, y + 3.9), (x + 0.4, y + 3.9), width=1.5)
    for k in range(6):
        c.segment((x + 0.28, y + 0.6 + 0.4 * k), (x + 0.08, y + 0.6 + 0.4 * k), width=0.5)


@figure("f3-01-lab-setup", size=(FULL, 2.7), kind="apparatus",
        alt="Left: a cup with some water stands on a kitchen scale that shows 142 grams. A syringe without a needle is held above the cup "
            "with its tip down, and one drop falls. Right: a jug with seven lines stands on a table. The water stands between the fourth "
            "and the fifth line, and an eye looks at it from the side, at the height of the water.")
def lab_setup(c):
    top = kitchen_scale(c, 0, 0, "142 g", w=6.4)
    c.polygon([(-1.12, top + 0.06), (1.12, top + 0.06), (1.2, top + 0.85), (-1.2, top + 0.85)], color=None, fill=tint(READ, 0.6))
    c.path([(-1.4, top + 2.4), (-1.1, top + 0.05), (1.1, top + 0.05), (1.4, top + 2.4)], width=1.2)
    syringe(c, 0, top + 3.0)
    c.circle((0, top + 2.0), 0.13, color=READ, width=0.8, fill=tint(READ, 0.5))
    c.text((0.8, top + 5.0), "syringe, no needle", pos="right", gap=0)
    c.text((1.8, top + 2.0), "one drop", pos="right", gap=0, color=READ)
    c.segment((1.7, top + 2.0), (0.25, top + 2.0), color="muted", width=0.7)
    c.text((-1.8, top + 1.4), "cup, not tared", pos="left", gap=0)
    # the jug, 1 line = 0.75 units
    x, low, step, level = 14.0, 0.35, 0.75, 4.6
    y = low + step * level
    c.segment((x - 7.0, 0), (x + 3.2, 0), color="muted", width=0.8)
    c.polygon([(x - 1.5, 0.08), (x + 1.5, 0.08), (x + 1.5, y), (x - 1.5, y)], color=None, fill=tint(READ, 0.75))
    c.segment((x - 1.5, y), (x + 1.5, y), color=READ, width=1.3)
    c.path([(x - 1.8, low + 7.9 * step), (x - 1.5, low + 7.6 * step), (x - 1.5, 0.05), (x + 1.5, 0.05), (x + 1.5, low + 7.9 * step)], width=1.2)
    c.path([(x + 1.5, low + 6.6 * step), (x + 2.6, low + 6.4 * step), (x + 2.6, low + 2.4 * step), (x + 1.5, low + 2.2 * step)], width=1.2)
    for k in range(1, 8):
        c.segment((x - 1.5, low + k * step), (x - 0.8, low + k * step), width=0.9)
        c.text((x - 0.6, low + k * step), str(k), pos="right", gap=0, size="footnotesize")
    assert math.isclose(y - (low + 4 * step), 0.6 * step)
    far = x - 6.2
    c.segment((far, y), (x - 1.5, y), color=MEAN, width=1.0, dash="dashed")
    c.circle((far - 0.4, y), 0.4, color=MEAN, width=1.0, fill="white")
    c.circle((far - 0.17, y), 0.13, color=MEAN, width=0.6, fill=MEAN)
    c.text((far + 1.6, y + 0.5), "4.6 steps", pos="center", color=MEAN)
    c.text((0, -0.75), "(a) parts one and two", pos="center")
    c.text((x - 1.5, -0.75), "(b) part three", pos="center")
