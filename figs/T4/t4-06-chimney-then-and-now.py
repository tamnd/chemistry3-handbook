"""T4, Chapter 6, Section 5. Sulfur dioxide for one tonne of acid against the conversion."""

from _t4_06 import BACK, CURVE, FULL, GREY, LINE, ROUND, chimney, curve, dot, figure, page, plot, rect, says, tint, words

H = 3.2
POINTS = ((93, 48), (94, 41), (95, 35), (96, 27.5), (97, 20), (98, 13), (99, 7), (99.5, 3.5), (99.7, 2.0))      # epaap421995


@figure("t4-06-chimney-then-and-now", size=(FULL, H), kind="graph",
        alt="A graph of the kilograms of sulfur dioxide for one tonne of acid against the conversion from 93 to 100 percent. The line falls from 49 kilograms at 93 percent through 34 at 95 and 13 at 98 percent to 0 at 100 percent. Nine points from a table lie on the line. A violet band from 95 to 98 percent marks plants that absorb once, and a green band above 99.7 percent marks plants that absorb twice. A dotted line at 2 kilograms is the limit of 1971.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 11.6, 7.0), (93, 100), (0, 50), range(93, 101), (0, 10, 20, 30, 40, 50), "conversion, percent", "kg SO₂ for one tonne of acid", grid=True)
    rect(c, *at(95, 0), *at(98, 50), colour=None, width=0, fill=tint(ROUND, 0.88), layer=BACK)
    rect(c, *at(99.7, 0), *at(100, 50), colour=None, width=0, fill=tint(CURVE, 0.7), layer=BACK)
    curve(c, at, lambda x: chimney(x / 100), 93, 100)
    for x, y in POINTS:
        assert abs(chimney(x / 100) - y) < 1.4, (x, chimney(x / 100))
        dot(c, *at(x, y))
    c.segment(at(93, 2), at(100, 2), color=LINE, width=1.4, dash="dotted")
    words(c, at(96.5, 0)[0], at(0, 45)[1], "absorbs once", colour=ROUND)
    words(c, 11.5, at(0, 34)[1], ["absorbs", "twice"], pos="left", halo=True, colour=CURVE)
    words(c, 11.75, at(0, 2)[1] + 0.2, ["limit", "of 1971"], pos="right", colour=LINE)
    says(c, 13.3, 7.65, "computed line, points from a table")
