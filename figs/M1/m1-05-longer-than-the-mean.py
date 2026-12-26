"""M1, Chapter 5, fig:flr-longer-than-the-mean. The areas beyond the mean for the chains and for the mass."""

from _m1_05 import GREY, ONE, TWO, area, graph, num, page, share, words

from chb.figlib import FULL, figure


@figure("m1-05-longer-than-the-mean", size=(FULL, 3.6), kind="graph",
        alt="The two curves for 98 percent one above the other. The part to the right of 50 units is filled. It is 36 percent of the area under the curve of the chains and 73 percent of the area under the curve of the mass.")
def beyond(c):
    page(c, FULL, 3.6)
    p = 0.98
    chains, mass = sum(num(p, x) for x in range(51, 6000)), sum(share(p, x) for x in range(51, 6000))
    assert round(100 * chains, 1) == 36.4 and round(100 * mass, 1) == 72.8
    for y0, y1, top, ticks, law, colour, name, say, at in ((5.65, 8.4, 2, [0, 1, 2], num, ONE, "share of the chains, percent", rf"{100 * chains:.0f} \% of the chains", 1.3),
                                                       (1.25, 3.95, 0.8, [0, 0.4, 0.8], share, TWO, "share of the mass, percent", rf"{100 * mass:.0f} \% of the mass", 0.62)):
        f = graph(c, (0, 300), (0, top), (1.2, y0, 12.6, y1), range(0, 301, 50), ticks, "length, units" if y0 < 2 else "", name)
        area(c, f, [(x, 100 * law(p, x)) for x in range(50, 301)], colour)
        c.path([f(x, 100 * law(p, x)) for x in range(1, 301)], color=colour, width=1.9)
        c.segment(f(50, 0), f(50, 100 * law(p, 50)), color=GREY, width=1.1, dash="dashed")
        words(c, *f(120, at), say, pos="right", colour=colour)
