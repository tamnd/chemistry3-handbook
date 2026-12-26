"""M1, Chapter 7: flory again."""

from _m1_07 import FILL, ONE, flory, graph, page, tint, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-flory-again", size=(FULL, H), aspect="auto", kind="graph",
        alt="Share of the mass in percent against the length. The curve climbs to a top of 0.74 percent at about 50 units and falls slowly. The mean by number, 50, "
            "and the mean by mass, 99, are marked.")
def flory_again(c):
    page(c, FULL, H)
    q = 0.98
    f = graph(c, (0, 400), (0, 0.85), (1.5, 1.15, 13.2, 4.8), (0, 50, 100, 150, 200, 250, 300, 350, 400), (0, 0.4, 0.8), "units in the chain", "share of the mass in percent")
    pts = [f(x, 100 * flory(x, q)[1]) for x in range(1, 401, 3)]
    c.polygon([f(0, 0), *pts, f(400, 0)], fill=tint(ONE, 0.9), color=None, layer=FILL)
    c.path(pts, color=ONE, width=1.8)
    for x, t in ((50, "mean by number, 50"), (99, "mean by mass, 99")):
        c.path([f(x, 0), f(x, 100 * flory(x, q)[1])], color="ink", width=1.0, dash="dashed")
    words(c, *f(56, 0.8), "mean by number, 50", pos="right")
    words(c, *f(118, 0.6), "mean by mass, 99", pos="right")
