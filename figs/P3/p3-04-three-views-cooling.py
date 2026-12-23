"""P3, Chapter 4, fig:one-three-views-cooling. Coffee cools: the cup, the molecules at its wall, the entropy account."""

import math
import random

from _p3_04 import COLD, ENTROPY, GREY, HEAT, STOCK, coffee, cup, say, signed, tint

from chb.figlib import FULL, figure
from chb.figlib.particles import three_views

H = 2.75
SYS, SURR = coffee(80)
TOTAL = SYS + SURR


def knock(c, box, speed, seed, colour):
    """Molecules of one side, each with an arrow for its speed."""
    rnd, spots = random.Random(seed), []
    x0, y0, x1, y1 = box
    while len(spots) < 9:
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all(math.dist(p, q) > 1.25 for q in spots):
            spots.append(p)
    for k, p in enumerate(spots):
        a = rnd.uniform(0, 6.28)
        v = speed * (0.75 + 0.5 * ((k * 7) % 9) / 8)
        c.circle(p, 0.24, color=colour, fill=tint(colour, 0.5), width=0.8)
        c.arrow((p[0] + 0.26 * math.cos(a), p[1] + 0.26 * math.sin(a)), (p[0] + (0.26 + v) * math.cos(a), p[1] + (0.26 + v) * math.sin(a)), color=colour, width=0.9)


@figure("p3-04-three-views-cooling", size=(FULL, H), panels=3, kind="three-views",
        alt="Left: a hot cup of coffee in a room. Middle: on the left of a wall fast molecules, on the right slow ones, and an arrow through the wall for the energy "
            "that goes over. Right: the entropy of the coffee changes by minus 194.6 joules per kelvin, that of the room by plus 213.9, together plus 19.3.")
def cooling(see, do, symbols):
    see, do, symbols = three_views(see, do, symbols)
    cup(see, 4.7, 2.3, 2.8, "coffee", warm=3)
    see.segment((0.8, 2.25), (9.2, 2.25), color=STOCK, width=1.4)
    say(see, 5, 1.25, "it gets cold by itself", "mutedtext")

    do.polygon([(4.6, 1.9), (5.4, 1.9), (5.4, 8.6), (4.6, 8.6)], fill=tint(GREY, 0.6), color=None)
    knock(do, (0.7, 2.7, 3.8, 7.9), 0.95, 5, HEAT)
    knock(do, (6.2, 2.7, 9.3, 7.9), 0.55, 8, COLD)
    do.arrow((3.6, 1.3), (6.4, 1.3), color=HEAT, width=2.2)
    say(do, 1.8, 1.3, "coffee", HEAT)
    say(do, 8.2, 1.3, "room", COLD)

    s = symbols
    for y, a, b in ((7.3, "coffee", SYS), (5.9, "room", SURR)):
        say(s, 0.6, y, a, pos="right", gap=0)
        say(s, 9.5, y, f"${signed(b)}$ J/K", ENTROPY, "left", gap=0)
    s.segment((0.6, 5.0), (9.4, 5.0), color=STOCK, width=0.8)
    say(s, 0.6, 4.1, "sum", pos="right", gap=0)
    say(s, 9.5, 4.1, f"${signed(TOTAL)}$ J/K", ENTROPY, "left", gap=0)
    say(s, 5, 2.0, r"$\Delta S_\mathrm{total} \ge 0$", ENTROPY, size="large")
