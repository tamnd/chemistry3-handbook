"""P6, Chapter 11, fig:rdf-check-more-rods. Three curves of rods without their numbers."""

from _p6_11 import FULL, GREY, MARK, WAY, graph, page, rod_g, words

from chb.figlib import figure


@figure("p6-11-check-more-rods", size=(FULL, 2.4), kind="graph",
        alt="Three graphs beside each other. In A the first point is 1.32 high and the rest is near one. In B it is 2.50 "
            "high, with a deep valley and more hills. In C it is 1.92 high, with a small valley.")
def fig(c):
    page(c, FULL, 2.4)
    for x0, share, name in ((0.8, 0.3, "A"), (5.2, 0.75, "B"), (9.6, 0.6, "C")):
        f = graph(c, (x0, 1.3, x0 + 3.5, 4.9), (0, 20), (0, 3), (0, 5, 10, 15, 20), (0, 1, 2, 3), "places", "$g$" if name == "A" else "")
        c.segment(f(0, 1), f(20, 1), color=GREY, width=0.9, dash="dashed")
        v = rod_g(share, 20)
        print(name, round(v[5], 2))
        c.path([f(s, v[s]) for s in range(4, 21)], color=WAY, width=1.4)
        for s in range(5, 21):
            c.circle(f(s, v[s]), 0.05, color=WAY, width=0.4, fill=WAY, layer=MARK)
        words(c, x0 + 2.9, 4.4, name, size="large")
