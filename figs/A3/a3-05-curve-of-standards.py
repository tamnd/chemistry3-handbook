"""A3, Chapter 5, fig:glw-standards. Six standards without an error, their best straight line, and what is left."""

from _a3_05 import DISTURB, FULL, GREY, absorbance, ball, graph, log, page, whole, words

from chb.figlib import figure


@figure("a3-05-curve-of-standards", size=(FULL, 3.6), kind="graph",
        alt="Two graphs with the concentration from 0 to 5 milligrams in a litre. Top: six blue points that rise, with a "
            "straight line through them. Bottom: the six residuals on a scale fifty times finer: minus, plus, plus, plus, "
            "plus, minus, on a dotted arch.")
def fig(c):
    page(c, FULL, 3.6)
    xs = [0, 1, 2, 3, 4, 5]
    g = lambda x: 1000 * whole(absorbance(x)) / (log(10) * absorbance(5))
    ys = [g(x) for x in xs]
    mx, my = 2.5, sum(ys) / 6
    b1 = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)
    b0 = my - b1 * mx
    left = [y - b0 - b1 * x for x, y in zip(xs, ys, strict=True)]
    assert [round(r, 1) for r in left] == [-11.8, 2.5, 9.4, 9.2, 2.1, -11.5]
    assert round(1 - sum(r * r for r in left) / sum((y - my) ** 2 for y in ys), 4) == 0.9992
    f = graph(c, (1.6, 4.55, 10.4, 8.2), (0, 5), (0, 1000), xs, (0, 500, 1000), "", "glow")
    f.curve(lambda x: b0 + b1 * x, 0, 5, color="ink", width=1.4)
    h = graph(c, (1.6, 1.35, 10.4, 3.55), (0, 5), (-16, 16), xs, (-10, 0, 10), "quinine in the cell / (mg/L)", "")
    h.curve(lambda x: g(x) - b0 - b1 * x, 0, 5, color=GREY, width=1.1, dash="dotted")
    c.segment(h(0, 0), h(5, 0), color="ink", width=1.2)
    for x, y, r in zip(xs, ys, left, strict=True):
        ball(c, *f(x, y), 0.11)
        c.segment(h(x, 0), h(x, r), color=DISTURB, width=1.4)
        ball(c, *h(x, r), 0.11)
    words(c, 10.7, 7.2, "the line fits:", "$R^2 = 0.9992$", pos="right")
    words(c, 10.7, 3.2, "what is left", "stands in an", "arch", pos="right", color=DISTURB)
    words(c, 10.7, 5.0, "a model", pos="right", color="mutedtext")
