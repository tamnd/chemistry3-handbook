"""P2, Chapter 1, fig:eqp-with-and-without-the-gas. The same reaction in an open glass and in a strong closed vessel."""

import random

from _p2_01 import CO2, WATER, heap, reading, scale, tumbler

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

STEEL = 5000.0            # g, what the closed vessel has more than the glass: a round number for a drawing
ALT = ("Four scales. An open glass: 300.0 g before and 295.0 g after, with dots of gas in the air above the glass. A "
       "thick steel vessel with a lid: 5300.0 g before, with the powders on a shelf over the water, and 5300.0 g "
       "after, with all the gas inside.")


def gas(c, box, n, seed):
    """n dots of gas in a box."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    at = []
    while len(at) < n:
        p = x0 + (x1 - x0) * rnd.random(), y0 + (y1 - y0) * rnd.random()
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.03 for q in at):
            at.append(p)
            c.circle(p, 0.05, n=20, color=CO2, width=0.3, fill=CO2)


def vessel(c, x, y, after):
    """A steel vessel with its lid screwed on; before the reaction the powders lie on a shelf over the water."""
    a, b, top = x - 1.0, x + 1.0, y + 2.4
    c.rounded_rect(a, y, b, top, 0.16, width=0.8, fill=tint("ink", 0.55))
    c.rounded_rect(a - 0.12, top - 0.42, b + 0.12, top - 0.14, 0.05, width=0.8, fill=tint("ink", 0.4))
    c.path([(a + 0.17, y + 0.17), (b - 0.17, y + 0.17), (b - 0.17, top - 0.5), (a + 0.17, top - 0.5)], closed=True,
           width=0.5, fill="white")
    c.path([(a + 0.17, y + 0.17), (b - 0.17, y + 0.17), (b - 0.17, y + 0.9), (a + 0.17, y + 0.9)], closed=True,
           color=None, fill=tint(WATER, 0.8))
    c.segment((a + 0.17, y + 0.9), (b - 0.17, y + 0.9), color=WATER, width=0.6)
    if after:
        gas(c, (a + 0.27, y + 1.0, b - 0.27, top - 0.6), 22, 5)
    else:
        for at in (-0.4, 0.4):
            heap(c, x + at, y + 1.25, 0.44, "ink")


@figure("p2-01-with-and-without-the-gas", size=(FULL, 2.25), alt=ALT, kind="drawing")
def with_and_without_the_gas(c):
    for k, (closed, after) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
        x = 3.42 * k + 0.35 * closed
        grams = reading(120 * after) if not closed else 300.0 + STEEL
        pan = scale(c, x, 0, f"{grams:.1f} g", w=3.1)
        c.text((x, -0.45), ("closed" if closed else "open") + (", after" if after else ", before"))
        if closed:
            vessel(c, x, pan, after)
            continue
        tumbler(c, x - 0.72, pan, w=1.4, level=0.42)
        for at in (0.4, 1.1):
            heap(c, x + at, pan, 0.44, None if after else "ink")
        if after:
            gas(c, (x - 1.3, pan + 1.5, x + 1.3, pan + 3.0), 22, 3)
            c.text((x + 0.55, pan + 1.0), "gas", pos="right", color=CO2)
