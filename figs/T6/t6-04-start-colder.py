"""T6, Chapter 4, section 3. Three inlets, and three ends on the curve of equilibrium."""

# names
from _t6 import MADE, mark, page, says, words
from _t6_04 import RISE, chart, climb, end, limit, same

from chb.figlib import FULL, figure
# end

H = 3.35


@figure("t6-04-start-colder", size=(FULL, H), kind="graph",
        alt="The upper part of the map, from conversion 0.86 to 1. Three red lines reach the falling curve of equilibrium: from an inlet at 250 degrees at 367 degrees and 0.973, from 300 at 415 and 0.957, from 350 at 463 and 0.938. The colder the inlet, the higher the end.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.9, 1.4, 11.4, 7.2), xs=(0.86, 1.0), xx=(0.88, 0.90, 0.92, 0.94, 0.96, 0.98, 1.0), digits=2)
    limit(c, at, width=2.4)
    for t, u, x in ((250, 367, 0.973), (300, 415, 0.957), (350, 463, 0.938)):
        a, b = end(t)
        same(a, u, 0)
        same(b, x, 3)
        climb(c, at, t + RISE * 0.86, 0.86, a, b, width=2.6 if t == 300 else 1.7)
        mark(c, *at(a, b), "ink", r=0.1)
        words(c, at(a, b)[0] + 0.15, at(a, b)[1] + 0.32, f"{x:.3f}", pos="right")
        words(c, at(t + RISE * 0.88, 0.88)[0] + 0.2, at(0, 0.875)[1], f"in at {t}", pos="right", colour=MADE)
    says(c, 13.35, 0.4, "computed")
