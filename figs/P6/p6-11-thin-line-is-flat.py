"""P6, Chapter 11, fig:rdf-thin-line. g for a line that is covered to 10 percent."""

from _p6_11 import MARK, NARROW, WAY, graph, one, page, rod_g, words

from chb.figlib import figure


@figure("p6-11-thin-line-is-flat", size=(NARROW, 2.3), kind="graph",
        alt="Points joined by a line against the distance. They are zero up to 4 places, 1.09 at 5 places, and one from 8 "
            "places on.")
def fig(c):
    page(c, NARROW, 2.3)
    f = graph(c, (1.1, 1.3, 9.4, 4.7), (0, 24), (0, 2), range(0, 25, 5), (0, 1, 2), "distance of the left ends / places", "$g$")
    one(c, f)
    v = rod_g(0.1, 24)
    c.path([f(s, v[s]) for s in range(0, 25)], color=WAY, width=1.4)
    for s in range(0, 25):
        c.circle(f(s, v[s]), 0.055, color=WAY, width=0.4, fill=WAY, layer=MARK)
    words(c, f(5, 0)[0], f(0, 1.35)[1], "1.09", color=WAY)
