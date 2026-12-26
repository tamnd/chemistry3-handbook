"""M1, Chapter 6, fig:gel-three-numbers-on-a-line. Three answers on one axis."""

from _m1_06 import GREY, ONE, TWO, critical, dot, page, words

from chb.figlib import FULL, figure


@figure("m1-06-three-numbers-on-a-line", size=(FULL, 1.6), kind="graph",
        alt="A line for the conversion from 0.5 to 0.8. Three marks: 0.59 by the count of arms, 0.66 in the experiment and 0.75 by the older estimate.")
def three_numbers_on_a_line(c):
    page(c, FULL, 1.6)
    X = lambda p: 1.0 + (p - 0.5) * 38
    c.arrow((0.8, 1.35), (13.0, 1.35), color="ink", width=1.1)
    for k in range(4):
        x = X(0.5 + 0.1 * k)
        c.segment((x, 1.25), (x, 1.45), color="ink", width=1.0)
        words(c, x, 0.95, f"{0.5 + 0.1 * k:.1f}")
    words(c, 6.9, 0.42, "conversion at the gel point")
    for p, kind, ink, a, b in ((0.593, "circle", ONE, "0.59", "count of arms"), (0.66, "square", TWO, "0.66", "measured"), (0.75, "open", GREY, "0.75", "older estimate")):
        c.segment((X(p), 1.35), (X(p), 2.35), color=ink, width=1.1)
        dot(c, (X(p), 1.35), kind, ink, 0.13)
        words(c, X(p), 3.05, a, ink)
        words(c, X(p), 2.62, b, ink)
    assert abs(critical(3.84, 1) - 0.593) < 0.001
