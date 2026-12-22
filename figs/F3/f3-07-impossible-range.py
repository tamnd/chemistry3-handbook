"""F3, Chapter 7, fig:rep-impossible-range. Three ranges for 95 in 100 for pure water; one lies wholly below zero."""

from _f3_07 import GOOD, MEAN, READ, inside, ruler, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

U = 0.3                                          # standard uncertainty of one result, mg/L, well known
RESULTS = [(0.2, GOOD, "holds zero"), (0.8, READ, "misses it"), (-0.7, MEAN, "cannot be")]
assert [round(m - 1.96 * U, 1) for m, _, _ in RESULTS] == [-0.4, 0.2, -1.3] and round(-0.7 + 1.96 * U, 1) == -0.1
assert round(100 * inside(-1.96), 1) == 2.5


@figure("f3-07-impossible-range", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="An axis for the iron content from minus 1.5 to 1.5 milligrams per litre. The part below zero is shaded and marked as no such "
            "water. Three horizontal bars: the first goes from minus 0.4 to 0.8 and holds zero, the second from 0.2 to 1.4, and the third "
            "from minus 1.3 to minus 0.1, wholly in the shaded part.")
def impossible_range(c):
    f = ph.Frame(c, (-1.6, 2.3), (0, 4))
    c.polygon([f(-1.6, 0), f(0, 0), f(0, 4), f(-1.6, 4)], fill=tint("#808080", 0.8), color=tint("#808080", 0.8), width=0.1)
    ruler(c, f, [-1.5, -1, -0.5, 0, 0.5, 1, 1.5], ["−1.5", "−1.0", "−0.5", "0", "0.5", "1.0", "1.5"])
    c.path([f(0, 0), f(0, 4)], color="ink", width=0.8)
    c.text(f(-1.55, 3.55), "no such water", pos="right", gap=0)
    for y, (m, colour, words) in zip((2.75, 1.8, 0.85), RESULTS):
        c.segment(tuple(f(m - 1.96 * U, y)), tuple(f(m + 1.96 * U, y)), color=colour, width=2.4)
        c.point(f(m, y), color=colour, r=2.6)
        c.text(f(1.55, y), words, pos="right", gap=0, color=colour)
    c.text(f(0.0, -0.85), "iron in mg/L", pos="below", gap=0)
