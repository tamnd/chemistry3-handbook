"""F7, Chapter 11, fig:oct-one-two-three. The list of the six balls is the sum of three rows."""

import math

from _f7_07 import CLASS, HEAD, ROWS, move, row
from _f7_11 import SIX, TURN, act, colour, page, square

from chb.figlib import FULL, figure

PARTS = ("A1g", "Eg", "T1u")


@figure("f7-11-six-into-one-two-three", size=(FULL, 1.75), kind="drawing",
        alt="A table for the ten kinds of moves of the octahedron. The rows A1g, Eg and T1u stand one below the other. Their sum in the last line is 6, 0, 0, 2, 2, 0, 0, 2, 0, 4, the numbers of balls that stay.")
def table(c):
    page(c, FULL, 1.75)
    w, first = 1.08, 2.45
    count = [sum(math.dist(act(m[0], p), p) < 0.01 for p in SIX) for m in CLASS["Oh"]]
    assert count == [sum(ROWS["Oh"][r][k] for r in PARTS) for k in range(10)]
    square(c, (0.1, 0.12), (13.36, 0.92), color=TURN, fill="white", width=1.0)
    for k, (many, name) in enumerate(HEAD["Oh"]):
        x = first + 0.5 + w * k
        c.label((x, 4.0), move(name, many), pos="center", color=colour(name))
        for j, r in enumerate(PARTS):
            c.label((x, 3.2 - 0.75 * j), str(ROWS["Oh"][r][k]), pos="center")
        c.text((x, 0.52), str(count[k]))
    c.segment((0.1, 3.62), (13.36, 3.62), width=0.8)
    for j, r in enumerate(PARTS):
        c.label((1.2, 3.2 - 0.75 * j), row(r), pos="center")
    c.text((1.2, 0.52), "six balls", size="small")
