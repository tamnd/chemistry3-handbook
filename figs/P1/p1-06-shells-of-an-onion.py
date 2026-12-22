"""P1, Chapter 6, fig:orb-shells-of-an-onion. Five shells of the same thickness, cut through the middle, and the room in
each: the differences of the cubes 1, 8, 27, 64, 125."""

import math

from _p1_06b import TEAL

from chb.figlib import BACK, WIDE, figure, tint

ROOM = [k ** 3 - (k - 1) ** 3 for k in range(1, 6)]
assert ROOM == [1, 7, 19, 37, 61] and sum(ROOM) == 125


@figure("p1-06-shells-of-an-onion", size=(WIDE, 2.1), kind="drawing",
        alt="On the left five circles around one point, like a cut onion, with shells of equal thickness. On the right five "
            "bars show the room in each shell: 1, 7, 19, 37 and 61 times the room of the little ball in the middle.")
def shells(c):
    t = 0.46
    for k in range(5, 0, -1):
        c.circle((0, 0), k * t, color="ink", width=0.7, fill=tint(TEAL, 0.95 - 0.11 * k), layer=BACK)
    for k in range(1, 6):
        c.text(((k - 0.5) * t, 0), str(k), pos="center", gap=0, size="footnotesize")
    x0, w = 4.4, 0.052
    for k, v in enumerate(ROOM, 1):
        y = 2.1 - 0.84 * (k - 1) - 0.35
        c.polygon([(x0, y - 0.22), (x0 + w * v, y - 0.22), (x0 + w * v, y + 0.22), (x0, y + 0.22)], color="ink", width=0.5,
                  fill=tint(TEAL, 0.95 - 0.11 * k))
        c.text((x0, y), f"shell {k}", pos="left", gap=5, size="footnotesize")
        c.text((x0 + w * v, y), str(v), pos="right", gap=4)
    assert math.isclose(sum(ROOM[:3]), 27)
