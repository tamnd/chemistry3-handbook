"""T1, Chapter 12, Section 3, for question 1. Three kinds of equipment on paper with powers of ten. The exponents are not on the page."""

from _t1 import page
from _t1_12 import BACK, BILL, LAND, PLANT, log, plot, words

from chb.figlib import FULL, figure

H = 3.3
LINES = [("A", 3.0, 0.67, PLANT), ("B", 1.0, 1.0, BILL), ("C", 5.0, 0.05, LAND)]


@figure("t1-12-check-size", size=(FULL, H), kind="graph",
        alt="A graph with powers of ten on both axes, from 1 to 100 across and from 1 to 100 up. Three straight lines. A goes from 3 at the size 1 to 66 at the size 100. B goes from 1 to 100. C goes from 5 to 6.3 and is almost level.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (3.2, 1.25, 9.9, 7.1), (1, 100), (1, 100), (1, 10, 100), (1, 10, 100), xlabel="size", ylabel="cost", fx=log, fy=log)
    for e in (1, 10):
        for k in range(2, 11):
            heavy = k == 10
            for p, q in ((at(k * e, 1), at(k * e, 100)), (at(1, k * e), at(100, k * e))):
                c.segment(p, q, color="muted" if heavy else "light", width=0.8 if heavy else 0.5, layer=BACK)
    for name, start, slope, colour in LINES:
        end = start * 100**slope
        c.segment(at(1, start), at(100, end), color=colour, width=2.0)
        p = at(100, end)
        words(c, p[0] + 0.3, p[1] + (0.12 if name == "B" else -0.05 if name == "A" else 0), name, colour=colour)
