"""P6, Chapter 11, fig:rdf-fuller. g for rods of five places on a long line, for three shares."""

from _p6_11 import ENERGY, FACTOR, FULL, MARK, WAY, graph, one, page, rod_g, words

from chb.figlib import figure


@figure("p6-11-fuller-line-higher-peak", size=(FULL, 2.8), kind="graph",
        alt="Three curves of points joined by lines, against the distance in places from 0 to 24. All are zero up to 4. At 5 "
            "places the line that is 20 percent full has 1.19, the one with 50 percent has 1.67 and the one with 80 percent "
            "has 2.78. The fullest one falls to 0.26 at 9 places and has more hills at 10 to 11 and near 16.")
def fig(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.1, 1.35, 10.6, 5.9), (0, 24), (0, 3), range(0, 25, 5), (0, 1, 2, 3), "distance of the left ends / places", "$g$")
    one(c, f, "")
    for share, color, dash, name, at in ((0.8, ENERGY, "solid", "80 \\% covered", 2.55), (0.5, FACTOR, "solid", "50 \\% covered", 1.95), (0.2, WAY, "dashed", "20 \\% covered", 1.35)):
        v = rod_g(share, 24)
        c.path([f(s, v[s]) for s in range(4, 25)], color=color, width=1.6, dash=dash)
        for s in range(5, 25):
            c.circle(f(s, v[s]), 0.05, color=color, width=0.4, fill=color, layer=MARK)
        words(c, 10.8, f(0, at)[1], name, pos="right", color=color)
