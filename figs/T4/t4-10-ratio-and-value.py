"""T4, Chapter 10, fig:ole-ratio-and-value. The worth of one tonne of the mixture against the ratio of straight to branched, at invented prices."""

from _t4_10 import FULL, GOOD, GREY, dot, figure, graph, page, says, words

H = 3.2
worth = lambda r: 600 + 400 * r / (1 + r)                                                        # noqa: E731
assert [round(worth(r), 1) for r in (1, 4, 10, 16, 24)] == [800, 920, 963.6, 976.5, 984]


@figure("t4-10-ratio-and-value", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve that climbs steeply and then flattens. At a ratio of 1 a tonne is worth 800 dollars, at 4 it is 920, at 10 it is 964, at 16 it is 976 and at 24 "
            "it is 984. A dashed line at 1000 dollars is the pure straight product.")
def views(c):
    page(c, FULL, H)
    g = graph(c, (1.5, 1.35, 12.6, 7.0), (0, 25), (600, 1000), [0, 1, 4, 10, 16, 24], [600, 700, 800, 900, 1000], "ratio of straight to branched", "dollars for one tonne of the mixture")
    c.path([g(0, 1000), g(25, 1000)], color=GREY, width=1.1, dash="dashed")
    c.path([g(k / 10, worth(k / 10)) for k in range(251)], color=GOOD, width=2.0)
    for r, name in ((1, "800"), (4, "920"), (10, "964"), (16, "976"), (24, "984")):
        dot(c, *g(r, worth(r)), kind="invented", colour=GOOD)
        words(c, g(r, worth(r))[0] + (0.6 if r < 5 else 0.0), g(r, worth(r))[1] - (0.2 if r < 5 else 0.4), name, colour=GOOD)
    words(c, *g(18, 1022), "all of it straight: 1000", colour=GREY)
    says(c, 13.2, 0.3, "invented prices")
