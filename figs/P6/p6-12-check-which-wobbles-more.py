"""P6, Chapter 12, fig:ups-check-wobble. The energies of two samples in one store; one wobbles three times as much."""

from _p6_12 import FULL, GREY, MANY, SMALL, WAY, chance, graph, mean, page, sqrt, start, variance, words

from chb.figlib import figure


@figure("p6-12-check-which-wobbles-more", size=(FULL, 2.5), kind="graph",
        alt="Two restless lines against the time around the same mean. The line of A stays close to it. The line of B goes three "
        "times as far up and down. No numbers.")
def f(c):
    page(c, FULL, 2.5)
    g = graph(c, (1.2, 1.1, 12.2, 5.4), (0, 300), (-10, 10), [], [], "time", "energy")
    c.segment(g(0, 0), g(300, 0), color=GREY, width=0.9, dash="dashed")
    start(5)
    lines = {}
    for name, s in (("A", 1.0), ("B", 3.0)):
        x, out = 0.0, []
        for i in range(301):
            x = 0.9 * x + sqrt(1 - 0.81) * sum(chance() - 0.5 for _ in range(12))
            out.append(x)
        m, w = mean(out), sqrt(variance(out))
        lines[name] = [s * (v - m) / w for v in out]
    c.path([g(i, v) for i, v in enumerate(lines["B"])], color=MANY, width=0.9)
    c.path([g(i, v) for i, v in enumerate(lines["A"])], color=WAY, width=1.6)
    assert abs(sqrt(variance(lines["B"]) / variance(lines["A"])) - 3) < 1e-9 and max(map(abs, lines["B"])) < 10
    words(c, 12.4, g(0, 0.9)[1], "A", pos="right", color=WAY)
    words(c, 12.4, g(0, 5)[1], "B", pos="right", color=MANY)
    c.segment((12.05, g(0, 4.6)[1]), (12.35, g(0, 5)[1]), color=MANY, width=0.6)
    words(c, 11.9, 5.7, "invented", pos="left", size=SMALL, color=GREY)
