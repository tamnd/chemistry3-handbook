"""T2, Chapter 3, fig:cdc-warm-front. A thick brick wall gets a hot face; the profile after 1, 4 and 16 hours."""

from _t2_03 import FULL, GREY, HEAT, MARK, figure, graph, math, page, says, words


@figure("t2-03-warm-front", size=(FULL, 2.9), kind="graph",
        alt="A graph of the change of the temperature against the depth in a brick wall. Three curves start at the hot face and fall to zero: after 1 hour, "
            "after 4 hours and after 16 hours. The way of the clock is 6, 12 and 24 centimetres.")
def views(c):
    page(c, FULL, 2.9)
    way = lambda h: math.sqrt(2 * 5e-7 * 3600 * h)                  # noqa: E731
    assert [round(100 * way(h)) for h in (1, 4, 16)] == [6, 12, 24]
    g = graph(c, (1.3, 1.4, 12.8, 6.2), (0, 60), (0, 1.08), [0, 10, 20, 30, 40, 50, 60], [], "depth in the wall in cm", "how much warmer than before")
    for h, dash, w in ((1, "dotted", 1.6), (4, "dashed", 1.7), (16, "solid", 2.1)):
        c.path([g(x / 5, 1 - math.erf(x / 500 / math.sqrt(4 * 5e-7 * 3600 * h))) for x in range(301)], color=HEAT, width=w, dash=dash)
        at = 100 * way(h)
        y = 1 - math.erf(at / 100 / math.sqrt(4 * 5e-7 * 3600 * h))
        c.circle(g(at, y), 0.1, fill="ink", color="ink", width=0.5, layer=MARK)
        c.segment(g(at, 0), g(at, y), color=GREY, width=0.7, dash="dashed")
        k = {1: 0, 4: 1, 16: 2}[h]
        yy = 0.92 - 0.12 * k
        c.segment(g(27, yy), g(32, yy), color=HEAT, width=w, dash=dash)
        words(c, *g(33, yy), f"after {h} hour{'s' if h > 1 else ''}: {at:.0f} cm", pos="right")
    words(c, *g(27, 0.53), "dots: the way of the clock", pos="right", colour="mutedtext")
    says(c, 13.2, 0.25, "computed")
