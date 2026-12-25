"""P6, Chapter 10, fig:vir-hard-gas. One term against a simulated gas of 64 hard balls."""

from _p6_10 import FULL, GREY, MANY, MARK, WAY, graph, hard, page, words

from chb.figlib import figure


@figure("p6-10-hard-ball-gas", size=(FULL, 2.8), kind="graph",
        alt="A straight line rises from one to 2.2 when the balls fill three tenths of the room. Four open rings of a "
            "simulation lie at 1.22, 1.48, 2.53 and 3.98. The first is on the line, and the last is far over it.")
def fig(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.5, 1.3, 10.2, 6.0), (0, 0.35), (1, 4.5), (0, 0.1, 0.2, 0.3), (1, 2, 3, 4), "share of the room that the balls fill", "$pV_\\mathrm{m}/(RT)$")
    f.curve(lambda x: 1 + 4 * x, 0, 0.35, color=WAY, width=1.8)
    c.segment(f(0, 1), f(0.35, 1), color=GREY, width=0.9, dash="dashed")
    points = [(x, hard(x)) for x in (0.05, 0.1, 0.2, 0.3)]
    assert [round(p, 2) for _, p in points] == [1.22, 1.48, 2.53, 3.98]
    for x, p in points:
        c.circle(f(x, p), 0.1, color=MANY, width=1.4, fill="white", layer=MARK)
    words(c, 10.4, f(0, 2.4)[1], "one term", pos="right", color=WAY)
    words(c, f(0.3, 0)[0] + 0.3, f(0, 3.98)[1], "simulated,", pos="right", color=MANY)
    words(c, f(0.3, 0)[0] + 0.3, f(0, 3.98)[1] - 0.45, "64 balls", pos="right", color=MANY)
    words(c, 10.4, f(0, 1.08)[1], "ideal gas", pos="right", color=GREY)
