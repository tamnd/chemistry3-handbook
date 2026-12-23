"""F3, Chapter 11, fig:man-more-repeats-or-more-houses. What more results do for the common value: more repeats in nine houses, or more houses."""

import math

from _f3_11 import IN, OUT, S_IN, S_OUT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def common(houses, repeats):
    """The standard uncertainty of the common value, in mg/kg (the squares of eq:man-two-parts divided by the number of houses)."""
    return math.sqrt((S_OUT ** 2 + S_IN ** 2 / repeats) / houses)


REPEATS = [(9 * n, common(9, n)) for n in range(1, 13)]
HOUSES = [(9 * n, common(9 * n, 1)) for n in range(1, 13)]
assert [f"{v:.1f}" for v in (REPEATS[0][1], REPEATS[2][1], REPEATS[-1][1], HOUSES[2][1], HOUSES[-1][1])] == ["9.5", "9.3", "9.2", "5.5", "2.7"]


@figure("f3-11-more-repeats-or-more-houses", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="The uncertainty of the common value against the number of results, from 9 to 108. With more repeats in the same nine laboratories the dots stay near 9 "
            "milligrams per kilogram. With one result from each of more laboratories they fall to 2.7.")
def more_repeats_or_more_houses(c):
    f = ph.Frame(c, (-9, 158), (-2.7, 12.2))
    c.path([f(0, 0), f(114, 0)], width=0.8)
    c.path([f(0, 0), f(0, 11)], width=0.8)
    for v in (0, 27, 54, 81, 108):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v), pos="below", gap=3)
    for v in (0, 5, 10):
        c.path([f(0, v), f(-1.5, v)], width=0.7)
        c.text(f(0, v), str(v), pos="left", gap=5)
    for values, colour, hollow in ((REPEATS, IN, True), (HOUSES, OUT, False)):
        c.path([f(n, u) for n, u in values], color=colour, width=0.8)
        for n, u in values[0 if hollow else 1:]:
            c.point(f(n, u), color=colour, r=2.3, hollow=hollow)
    c.text(f(111, REPEATS[-1][1] + 0.6), "nine laboratories,", pos="right", gap=0, color=IN)
    c.text(f(111, REPEATS[-1][1] - 0.6), "more repeats", pos="right", gap=0, color=IN)
    c.text(f(111, HOUSES[-1][1] + 0.6), "more laboratories,", pos="right", gap=0, color=OUT)
    c.text(f(111, HOUSES[-1][1] - 0.6), "one result each", pos="right", gap=0, color=OUT)
    c.text(f(54, -2.4), "number of results", pos="center")
    c.text(f(0, 11.7), "uncertainty of the common value, mg/kg", pos="right", gap=0)
