"""P6, Chapter 10, fig:vir-waals-line. B against 1/T, for the well and for van der Waals."""

from _p6_10 import FACTOR, FULL, GREY, MANY, NINE, WELL, closed, graph, measured, page, well, words

from chb.figlib import figure


@figure("p6-10-van-der-waals-line", size=(FULL, 3.0), kind="graph",
        alt="B against one thousand over the temperature. On the left, in the heat, the curve of the well and the straight "
            "line of van der Waals touch. To the right the curve bends down with the nine dots, and the line stays far over "
            "them: minus 96 against minus 183 at 100 kelvin.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.3, 10.6, 6.3), (0, 10.5), (-200, 50), (0, 2, 4, 6, 8, 10), (-200, -150, -100, -50, 0, 50), "1000 K / $T$", "$B(T)$ / (cm³/mol)")
    c.segment(f(0, 0), f(10.5, 0), color=GREY, width=0.7)
    b, c1 = closed(WELL[0]), closed(WELL[0]) * (WELL[1] ** 3 - 1) * WELL[2]
    assert [round(b - c1 / t, 1) for t in (700, 300)] == [17.5, -7.8] and round(c1 / b) == 364
    f.curve(lambda x: b - c1 * x / 1000, 0, 10.5, color=MANY, width=1.8, dash="dashed")
    f.curve(lambda x: well(1000 / x) if x > 0 else b, 0, 10.4, color=FACTOR, width=1.8)
    measured(c, [f(1000 / t, v) for t, v in NINE], r=0.09)
    words(c, 10.8, f(0, b - c1 / 95)[1], "van der Waals", pos="right", color=MANY)
    words(c, 10.8, f(0, -192)[1], "well", pos="right", color=FACTOR)
    words(c, *f(1.0, 45), "hot", color=GREY)
    words(c, *f(9.6, 45), "cold", color=GREY)
