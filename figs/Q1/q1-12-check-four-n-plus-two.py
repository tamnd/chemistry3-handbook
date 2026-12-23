"""Q1, Chapter 12, fig:huc-check-four-n-plus-two. Six rings with their charges."""

from _q1_12 import FULL, card, corners, page, radius, ring, sticks

from chb.figlib import figure

RINGS = (("A", 4, ""), ("B", 3, "+"), ("C", 5, "+"), ("D", 5, "{-}"), ("E", 7, "+"), ("F", 8, ""))
FULL_TOP = {"B", "D", "E"}


@figure("q1-12-check-four-n-plus-two", size=(FULL, 2.9), kind="structure",
        alt="Six rings in cards. A, a ring of four without a charge. B, a ring of three with a plus. C, a ring of five with a plus. D, a ring of five with a minus. E, "
            "a ring of seven with a plus. F, a ring of eight without a charge.")
def six(c):
    page(c, FULL, 2.9)
    for i, (name, n, sign) in enumerate(RINGS):
        electrons = n - {"": 0, "+": 1, "{-}": -1}[sign]
        assert (electrons % 4 == 2) == (name in FULL_TOP)
        x, y = 0.35 + 4.35 * (i % 3), 3.85 if i < 3 else 0.3
        card(c, x, y, x + 4.05, y + 3.3, color="light")
        at = (x + 2.25, y + 1.6)
        sticks(c, corners(n, 1.0 * radius(n), at, 90 if n % 2 else 90 + 180 / n), ring(n), width=1.8)
        if sign:
            c.label(at, sign, pos="center", size="large")
        c.text((x + 0.4, y + 2.9), name, size="large")
