"""A3, Chapter 5, fig:glw-bends. The glow against the concentration of quinine, for three detectors, computed."""

from _a3_05 import DISTURB, FULL, GLOW, GREY, PER_MG, TOP, absorbance, ball, graph, log, middle, page, whole, words

from chb.figlib import figure


@figure("a3-05-glow-bends-down", size=(FULL, 3.4), kind="graph",
        alt="A graph of the glow against the concentration from 0 to 130 milligrams in a litre. A dashed straight line rises "
            "and leaves the picture near 30. A dark curve for the whole cup rises and becomes flat. A blue curve for the "
            "middle fifth of the cup rises to a top at 53 and then falls. A dotted line meets the blue curve twice.")
def fig(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.0, 1.4, 9.2, 7.4), (0, 130), (0, 1.1), (0, 25, 50, 75, 100, 125), (), "quinine in the cell / (mg/L)", "glow")
    line = lambda x: log(10) * absorbance(x)
    mid = lambda x: middle(absorbance(x)) / 0.2
    f.curve(line, 0, 1.1 / line(1), color=GREY, width=1.6, dash="dashed")
    f.curve(lambda x: whole(absorbance(x)), 0, 130, color="ink", width=1.8)
    f.curve(mid, 0, 130, color=GLOW, width=2.2)
    top = TOP / PER_MG
    p = f(top, mid(top))
    c.segment((p[0], 1.4), p, color=GLOW, width=0.8, dash="dotted")
    ball(c, *p, 0.11)
    assert abs(mid(top) - max(mid(x) for x in range(131))) < 1e-3
    a, b = 0.0, top
    for _ in range(50):
        a, b = ((a + b) / 2, b) if mid((a + b) / 2) < mid(110) else (a, (a + b) / 2)
    c.segment(f(a, mid(110)), f(110, mid(110)), color=DISTURB, width=1.1, dash="dotted")
    for x in (a, 110):
        ball(c, *f(x, mid(110)), 0.1, color=DISTURB)
    words(c, *f(31, 1.04), "the line you would like", pos="right", color="mutedtext")
    words(c, 9.5, f(0, whole(absorbance(130)))[1], "the whole cup", pos="right")
    words(c, 9.5, f(0, mid(130))[1] + 0.1, "its middle fifth", pos="right", color=GLOW)
    words(c, p[0] + 0.15, p[1] - 1.6, "top at 53 mg/L", pos="right", color=GLOW)
    words(c, 9.5, 2.7, "orange: two amounts,", "one glow", pos="right", color=DISTURB)
