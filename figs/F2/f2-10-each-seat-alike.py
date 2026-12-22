"""F2, Chapter 10, fig:mel-seats. A crystal of one kind: two molecules in its inside have the same neighbours; at its surface two traffics meet."""

import math
import random

from _f2_04 import PUSH
from _f2_10 import CRYSTAL, MELT, tint

from chb.figlib import FULL, figure

DX, DY = 1.0, 0.86


def molecule(c, p, turn, fill, edge=CRYSTAL, r=0.42, width=0.6):
    """A flat molecule from the side, longer than it is thick."""
    a = math.radians(turn)
    pts = [(p[0] + r * math.cos(t) * math.cos(a) - 0.6 * r * math.sin(t) * math.sin(a), p[1] + r * math.cos(t) * math.sin(a) + 0.6 * r * math.sin(t) * math.cos(a))
           for t in [2 * math.pi * i / 28 for i in range(28)]]
    c.path(pts, closed=True, fill=fill, color=edge, width=width)


def seat(i, k):
    return (0.6 + DX * i + (DX / 2 if k % 2 else 0), 0.55 + DY * k)


@figure("f2-10-each-seat-alike", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two pictures of molecules as flat ovals. In the first they stand in regular rows; two of them are dark, and each of the two has six neighbours at the same distances. "
            "In the second the rows end under a liquid in which the molecules lie in no order. One arrow goes from the rows into the liquid, and one goes back.")
def seats(a, b):
    for c in (a, b):
        c.view(0, 9.2, 0, 6.6)
    marked = ((2, 2), (6, 4))
    for k in range(7):
        for i in range(9 if k % 2 == 0 else 8):
            p = seat(i, k)
            dist = [math.hypot(p[0] - seat(*m)[0], p[1] - seat(*m)[1]) for m in marked]
            chosen, near = min(dist) < 0.1, min(dist) < 1.1
            molecule(a, p, 35, MELT if chosen else tint(MELT, 0.55) if near else tint(CRYSTAL, 0.72))
    a.caption = "two seats, the same neighbours"
    for k in range(4):
        for i in range(9 if k % 2 == 0 else 8):
            if (i, k) != (5, 3):
                molecule(b, seat(i, k), 35, tint(CRYSTAL, 0.72))
    rnd = random.Random(11)
    placed = []
    while len(placed) < 21:
        p = (rnd.uniform(0.5, 8.7), rnd.uniform(4.0, 6.2))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.84 for q in placed) and math.hypot(p[0] - 5.4, p[1] - 4.0) > 0.7 and math.hypot(p[0] - 2.7, p[1] - 4.3) > 0.75:
            placed.append(p)
            molecule(b, p, rnd.uniform(0, 180), tint(MELT, 0.6), MELT)
        elif rnd.random() < 0.0004:
            break
    b.arrow((2.6, 3.2), (2.8, 4.7), color=PUSH, width=1.6)
    b.arrow((5.4, 4.7), (6.0, 3.35), color=MELT, width=1.6)
    b.caption = "leaving and coming back"
