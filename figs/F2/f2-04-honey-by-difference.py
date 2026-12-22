"""F2, Chapter 4, fig:wei-honey. Honey weighed out of its jar: the spoon that keeps some goes back on the scale."""

import math

from _f2_04 import PUSH, SOLID, STEEL, jar, scale, tint

from chb.figlib import FULL, figure


def spoon(c, x, y, angle, length=2.1, honey=0.0):
    """A spoon with the tip of its bowl at (x, y); its handle goes up in the direction `angle`. honey is the film on it."""
    a = math.radians(angle)

    def at(u, v):
        return (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a))
    if honey:
        c.path([at(0.31 - 0.38 * math.cos(t), (0.17 + honey) * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(24)]], closed=True,
               fill=tint(SOLID, 0.4), color=SOLID, width=0.5)
    c.path([at(0.31 - 0.31 * math.cos(t), 0.15 * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(24)]], closed=True,
           fill=tint(STEEL, 0.55), width=0.7)
    c.path([at(0.6, 0), at(length, 0.0)], color=STEEL, width=2.0)


@figure("f2-04-honey-by-difference", size=(FULL, 2.05), panels=3, kind="drawing",
        alt="Three pictures. A: a jar of honey with a spoon in it stands on a scale that shows 0 grams. B: the spoon lets honey run into a bowl. "
            "C: the jar stands on the scale again, with less honey, and the spoon with its film of honey is back in it. The scale shows minus 19 grams.")
def honey(a, b, d):
    for c, level, words, cap in ((a, 0.72, "0 g", "jar and spoon, tare"), (d, 0.55, "−19 g", "jar and spoon again")):
        c.view(-2.3, 2.3, -0.1, 3.9)
        top = scale(c, 0, 0, words, w=3.6, h=0.95, colour=PUSH if c is d else "ink")
        jar(c, 0, top, 1.5, 1.45, fill=level)
        spoon(c, -0.4, top + 0.12 if c is a else top + 0.62, 62, 2.3, honey=0.05 if c is d else 0)
        c.caption = cap
    b.view(-2.3, 2.3, -0.1, 3.9)
    b.path([(-1.35, 1.25), (-1.1, 0.45), (-0.55, 0.05), (0.55, 0.05), (1.1, 0.45), (1.35, 1.25)], width=1.0)
    b.path([(-0.9, 0.29), (-0.55, 0.05), (0.55, 0.05), (0.9, 0.29)], closed=True, color=None, fill=tint(SOLID, 0.5))
    spoon(b, -0.18, 2.55, 14, 2.3, honey=0.1)
    b.path([(-0.12, 2.45), (-0.02, 1.4), (0.0, 0.3)], color=SOLID, width=2.4)
    b.caption = "honey into the bowl"
