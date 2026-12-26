"""B2, Chapter 13, ten times the enzyme."""

from _b2_13 import DOWN, GREY, UP, curve, dot, flux, graph, page, words

from chb.figlib import FULL, figure

H = 2.8


@figure("b2-13-ten-times-the-enzyme", size=(FULL, H), kind="graph",
        alt="The flux against the amount of one enzyme from 0 to 10. The curve of gate 1 rises steeply through 10 at the amount 1, reaches 25 at 10 and runs towards a dashed line at 30. The curve of gate 2 is nearly flat between 10 and 12. A dashed straight line rises out of the frame.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 10), (0, 35), (1.3, 1.3, 11.0, 6.1), range(0, 11), range(0, 36, 5), "amount of the enzyme, times the start", "flux", down=0.9)
    c.segment(f(0, 0), f(3.5, 35), color=GREY, width=1.2, dash="dashed")
    words(c, f(3.65, 0)[0], f(0, 33.0)[1], "in proportion", GREY, pos="right")
    for ink, g, flat, name, at in ((DOWN, lambda x: flux(12 / x, 3, 3), 30, "gate 1", 25), (UP, lambda x: flux(12, 3 / x, 3), 12, "gate 2", 11.76)):
        curve(c, f, g, 0.02, 10, ink, width=2.0)
        c.segment(f(0, flat), f(10, flat), color=ink, width=0.9, dash="dotted")
        assert abs(g(10) - at) < 0.02
        words(c, 11.2, f(0, g(10))[1], name, ink, pos="right")
    dot(c, f(1, 10), "ink", 0.12)
    words(c, f(1.15, 0)[0], f(0, 7.7)[1], "now", pos="right")
    words(c, f(8.9, 0)[0], f(0, 31.7)[1], "flat end 30", DOWN)
