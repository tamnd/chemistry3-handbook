"""P5, Chapter 6, fig:nmd-with-and-without. The two stretching dances of carbon dioxide from models, and the measured ones."""

import math

from _p5 import SHAKE, page, says
from _p5_06 import C12, O16, UNIT, Axis, straight

from chb.figlib import figure

ONE = UNIT**2                            # the square of the place of 1 N/m and 1 u
first = (1336.8 / UNIT) ** 2 * O16
ROWS = [("one spring, from the line in step", tuple(p for p, _ in straight((first, 0.0)))), ("one spring, 1551 N/m", tuple(p for p, _ in straight((1551.0, 0.0)))),
        ("bonds that feel each other", tuple(p for p, _ in straight())), ("measured", (1336.8, 2349.1))]
assert abs(ROWS[0][1][1] / ROWS[0][1][0] - math.sqrt(1 + 2 * O16 / C12)) < 1e-6
assert [round(x) for r in ROWS[:3] for x in r[1]] == [1337, 2559, 1283, 2456, 1337, 2349]


@figure("p5-06-co2-with-and-without", size=(5.3, 2.4), kind="graph",
        alt="Four rows of two lines each on a scale from 2700 on the left to 1100 on the right. One spring made from the line in step: 2559 and 1337. One spring of 1551 newtons per metre: 2456 and 1283. With a coupling: 2349 and 1337. Measured: 2349 and 1337.")
def four(c):
    page(c, 5.3, 2.4)
    a = Axis(c, 4.4, 13.0, 2700, 1100, 1.25)
    a.draw((2500, 2000, 1500), at=11.4)
    for place in (1336.8, 2349.1):
        c.segment((a(place), 1.25), (a(place), 5.5), color="light", width=0.8, dash="dashed")
    for k, (name, places) in enumerate(ROWS):
        y = 4.72 - 1.02 * k
        c.segment((4.4, y), (13.0, y), color="light", width=0.6)
        c.text((4.25, y + 0.25), r"\strut " + name, pos="left", size="small", gap=0)
        for p in places:
            c.segment((a(p), y), (a(p), y + 0.52), color="ink" if k == 3 else SHAKE, width=2.0)
            c.text((a(p), y + 0.52), rf"\strut {p:.0f}", pos="above", size="small", gap=0)
    says(c, 9.0, 0.5, "calculated, and measured in the last row")
