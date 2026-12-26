"""P6, Chapter 6, fig:oph-measured. The measured points and the mixture that stays."""

from _p6_06 import FULL, GREY, POINTS, STORE, curve, graph, mixed, page, points, words

from chb.figlib import figure


@figure("p6-06-measured-points-of-1948", size=(FULL, 3.0), kind="graph",
        alt="The 27 measured points from 35 to 364 kelvin lie along the line of the mixture of one to three, which rises from 0 below 50 "
            "kelvin to 0.21 at 100, 0.77 at 200 and 0.99 at 350.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.35, 12.9, 6.75), (0, 400), (0, 1.25), [0, 100, 200, 300, 400], [0, 0.5, 1], "$T$ / K", r"$C_\mathrm{rot}\,/\,R$")
    c.segment(g(0, 1), g(400, 1), color=GREY, width=0.8, dash="dashed")
    curve(c, g, mixed, 6, 400, STORE, width=2.0)
    points(c, g, r=0.08)
    assert abs(sum(abs(v - mixed(t)) for t, v in POINTS) / 27 - 0.041) < 5e-4, sum(abs(v - mixed(t)) for t, v in POINTS) / 27
    words(c, *g(172, 0.45), "line: one quarter para, three quarters ortho", pos="right", color=STORE)
    words(c, *g(172, 0.32), "dots: measured", pos="right")
