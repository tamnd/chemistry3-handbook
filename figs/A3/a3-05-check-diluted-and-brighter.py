"""A3, Chapter 5, fig:glw-check-brighter. For the check question: two readings on the curve of the middle of the cup, a model."""

from _a3_05 import DISTURB, GLOW, GREY, NARROW, ball, graph, middle, page, words

from chb.figlib import figure


@figure("a3-05-check-diluted-and-brighter", size=(NARROW, 2.9), kind="graph",
        alt="A curve of the glow against the concentration rises to a top and then falls. Two points lie on it. One, at the "
            "right, is marked the sample, with 40. The other one, at half its concentration and near the top, is marked half "
            "as strong, with 52.")
def fig(c):
    page(c, NARROW, 2.9)
    a, b = 1.0, 3.0
    for _ in range(60):
        a, b = ((a + b) / 2, b) if middle((a + b) / 4) / middle((a + b) / 2) < 1.3 else (a, (a + b) / 2)
    g = lambda x: 40 * middle(x * a) / middle(a)
    assert (round(g(1)), round(g(0.5))) == (40, 52)
    f = graph(c, (1.5, 1.35, 8.9, 6.5), (0, 1.4), (0, 62), (0, 0.5, 1), (0, 20, 40, 60), "concentration, sample = 1", "glow")
    f.curve(g, 0, 1.4, color=GLOW, width=2.0)
    for x, rows, y in ((1, ("the sample: 40",), 0.45), (0.5, ("diluted: 52",), 0.45)):
        p = f(x, g(x))
        c.segment((p[0], 1.35), p, color=GREY, width=0.7, dash="dashed")
        ball(c, *p, 0.12, color=DISTURB)
        words(c, p[0] + 0.15, p[1] + y, *rows, pos="right", color="ink")
    words(c, 9.2, 1.9, "a model", pos="right", color="mutedtext")
