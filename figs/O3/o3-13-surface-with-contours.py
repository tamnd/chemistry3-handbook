"""O3, Chapter 13: surface with contours."""

from _o3_13 import IN, OUT, STEPS, Land, lines, model, page, road, words
from chb.figlib import FULL, figure


@figure("o3-13-surface-with-contours", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A map with lines of equal energy. Across is the distance from A to B, upwards the distance from B to C, both from "
            "1.0 to 3.4 angstrom. One valley lies along the lower edge at the right, the other one along the left edge at the "
            "top. They meet in a bend, where a cross marks the pass.")
def surface_with_contours(c):
    page(c, FULL, 2.9)
    m = Land(c, road, (0.95, 3.4), (0.95, 3.4), (3.6, 0.95, 5.9, 5.9), STEPS)
    d = 1.389
    m.cross(d, d)
    p = m(d, d)
    words(c, p[0] + 0.25, p[1] + 0.3, "pass, 33", pos="right")
    for v in (1, 2, 3):
        words(c, m(v, 1)[0], 0.65, str(v))
        words(c, 3.4, m(1, v)[1], str(v), pos="left")
    words(c, 6.5, 0.22, "distance from A to B in Å")
    lines(c, 2.0, 6.2, ["distance from", "B to C in Å"])
    lines(c, 11.5, 1.4, ["valley of", "A and BC"], IN)
    lines(c, 2.0, 4.5, ["valley of", "AB and C"], OUT)
    c.arrow((10.6, 1.4), m(3.25, 1.2), color=IN, width=0.9)
    c.arrow((2.85, 4.5), m(1.2, 2.5), color=OUT, width=0.9)
    words(c, m(2.7, 2.7)[0], m(2.7, 2.7)[1], "more than 100")
    model(c, 13.2, 6.6)
