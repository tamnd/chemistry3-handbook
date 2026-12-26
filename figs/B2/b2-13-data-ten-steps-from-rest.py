"""B2, Chapter 13, data ten steps from rest."""

from _b2_13 import GREY, graph, page, words

from chb.figlib import FULL, figure

H = 2.9


@figure("b2-13-data-ten-steps-from-rest", size=(FULL, H), kind="graph",
        alt="An empty grid with ten rows, one for each step of glycolysis. The axis is the quotient Q over K prime from one millionth to 10 in powers of ten. A strong line stands at 1.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (-6, 1), (0.4, 10.6), (1.6, 1.25, 12.9, 6.6), range(-6, 2), range(1, 11), r"$Q/K'$", xl=[rf"$10^{{{k}}}$" if k else "1" for k in range(-6, 2)], yl=[str(11 - k) for k in range(1, 11)], down=0.9)
    words(c, 0.45, 6.95, "step", pos="right")
    c.segment(f(0, 0.4), f(0, 10.6), color="ink", width=1.4)
    c.segment(f(-2, 0.4), f(-2, 10.6), color=GREY, width=1.2, dash="dashed")
    words(c, f(0, 0)[0], 6.95, "at rest")
    words(c, f(-2, 0)[0], 6.95, "1/100", GREY)
