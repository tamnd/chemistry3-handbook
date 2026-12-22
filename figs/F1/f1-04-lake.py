"""F1, Chapter 4, fig:slo-lake. A lake that cools from above, before and after its water is at 4 °C."""

import math

from chb.figlib import FULL, figure, tint

WATER, GROUND, ICE = "#3E86B5", "#9A7B4F", "#DCEBF3"
LEVELS = 5


def width(depth):
    """Half of the width of the lake at a depth from 0 to 1."""
    return 4.4 * math.cos(math.pi / 2 * depth * 0.97) ** 0.55


def layer(c, x, top, height, a, b, fill):
    """The water between the depths a and b."""
    ds = [a + (b - a) * i / 12 for i in range(13)]
    right = [(x + width(d), top - d * height) for d in ds]
    left = [(x - width(d), top - d * height) for d in reversed(ds)]
    c.polygon(right + left, fill=fill, color="none", width=0)


@figure("f1-04-lake", size=(FULL, 2.1), kind="apparatus",
        alt="Two cross-sections of a lake. (a) In autumn the top is at 5 degrees Celsius and the rest at 6. Arrows go down in the "
            "middle and up at the sides. (b) In winter ice lies on the lake. Below it the water is at 0 degrees, further down "
            "at 2, and at the ground at 4. There are no arrows.")
def lake(c):
    for x, name in ((4.8, "(a) autumn: the top sinks"), (15.6, "(b) winter: the top stays")):
        top, height = 4.0, 4.0
        bank = [(x + width(i / 30), top - height * i / 30) for i in range(31)]
        bank += [(x - width(i / 30), top - height * i / 30) for i in range(30, -1, -1)]
        c.polygon([(x + 5.0, top + 0.2), *bank, (x - 5.0, top + 0.2), (x - 5.0, -0.7), (x + 5.0, -0.7)], fill=tint(GROUND, 0.45),
                  color="none", width=0)
        first = x < 10
        shades = (0.35, 0.72, 0.72, 0.72, 0.72) if first else (0.80, 0.70, 0.60, 0.48, 0.38)
        for i, s in enumerate(shades):
            layer(c, x, top, height, i / LEVELS, (i + 1) / LEVELS + (0.004 if i < 4 else 0), tint(WATER, s))
        c.text((x - 5.0, 5.4), name, pos="right", gap=0)
        if first:
            for dx in (-0.55, 0.55):
                c.arrow((x + dx, 3.35), (x + dx, 0.9), color="ink", width=1.1)
            for dx in (-2.6, 2.6):
                c.arrow((x + dx, 1.9), (x + dx, 3.35), color="ink", width=1.1)
            c.text((x, 3.62), "5 °C", pos="center", gap=0)
            c.text((x - 1.55, 2.2), "6 °C", pos="center", gap=0)
            c.text((x + 1.55, 2.2), "6 °C", pos="center", gap=0)
        else:
            c.polygon([(x - 4.4, 4.0), (x + 4.4, 4.0), (x + 4.4, 4.62), (x - 4.4, 4.62)], fill=ICE, color="ink", width=0.7)
            for y, t in ((3.6, "0 °C"), (2.1, "2 °C"), (0.6, "4 °C")):
                c.text((x, y), t, pos="center", gap=0)
            c.text((x + 2.6, 4.31), "ice", pos="center", gap=0)
