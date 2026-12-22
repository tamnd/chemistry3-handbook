"""P1, Chapter 9, fig:bon-problem-cube. A grain of salt with five ions along each edge, seen from outside."""

import itertools
import math

from _p1_09 import anion, cation

from chb.figlib import WIDE, figure

TURN, TILT = math.radians(-30), math.radians(24)
SIDE = range(5)


def seen(p):
    """A point of the crystal on the page: (right, up, toward the reader)."""
    x, y, z = p
    u, w = x * math.cos(TURN) + z * math.sin(TURN), z * math.cos(TURN) - x * math.sin(TURN)
    return u, y * math.cos(TILT) - w * math.sin(TILT), y * math.sin(TILT) + w * math.cos(TILT)


# The ions with 6, 5, 4 and 3 neighbours, for the solution of the problem.
ways = [sum((i > 0) + (i < 4) for i in p) for p in itertools.product(SIDE, repeat=3)]
assert [ways.count(n) for n in (6, 5, 4, 3)] == [27, 54, 36, 8] and sum(ways) == 600


@figure("p1-09-problem-cube", size=(WIDE, 2.5), kind="crystal",
        alt="A cube of ions seen from a corner, with five ions along each edge. Small sodium ions with a plus and large "
            "chloride ions with a minus take turns. At each corner sits a chloride ion.")
def problem_cube(c):
    front = [p for p in itertools.product(SIDE, repeat=3) if 4 in (p[1], p[2]) or p[0] == 4]
    for p in sorted(front, key=lambda p: seen(p)[2]):
        x, y, _ = seen(p)
        minus = sum(p) % 2 == 0
        (anion if minus else cation)(c, x, y, r=0.5 if minus else 0.36, show="none")
        c.label((x, y), "-" if minus else "+", pos="center", size="scriptsize")
