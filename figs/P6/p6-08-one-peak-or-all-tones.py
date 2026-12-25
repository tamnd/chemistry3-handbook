"""P6, Chapter 8, fig:qui-peak. How many tones have a frequency: one peak, or a parabola with an edge."""

from _p6_08 import EDGE_OF, FACTOR, FULL, GREY, SMALL, STEP_OF, WAY, graph, page, rect, tint, words

from chb.figlib import figure


@figure("p6-08-one-peak-or-all-tones", size=(FULL, 2.7), kind="graph",
        alt="Two panels with the step from 0 to 400 kelvin. Left: a single narrow peak at 236. Right: a number that grows with the square and"
        " drops to zero at 313.")
def f(c):
    page(c, FULL, 2.7)
    one, edge = STEP_OF["Cu"], EDGE_OF["Cu"]
    assert round(one) == 236 and round(edge) == 313
    for x0, name, color in ((1.0, "one step for all", FACTOR), (7.4, "all tones", WAY)):
        g = graph(
            c, (x0, 1.4, x0 + 5.3, 5.3), (0, 400), (0, 1.2), [0, 100, 200, 300, 400], [], "step $h\\nu/k$ in K", "how many tones" if x0 < 2 else ""
        )
        words(c, x0 + 2.65, 6.45, name, color=color)
        if x0 < 2:
            a, b = g(one - 7, 0), g(one + 7, 1.1)
            rect(c, a[0], a[1], b[0], b[1], color=color, fill=color, k=0.4)
            words(c, b[0] + 0.15, b[1] - 0.4, "236 K", pos="right", color=color)
            words(c, *g(110, 0.55), "all $3N$ tones here", size=SMALL, color=color)
        else:
            pts = [g(edge * i / 60, 0.9 * (i / 60) ** 2) for i in range(61)]
            c.path([*pts, g(edge, 0)], closed=True, color=color, width=1.6, fill=tint(color, 0.8))
            words(c, *g(edge + 8, 0.8), "313 K", pos="right", color=color)
            words(c, *g(110, 0.55), "$3N$ tones in all", size=SMALL, color=color)
    words(c, 6.75, 0.2, "copper", size=SMALL, color=GREY)
