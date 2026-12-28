"""E3, Chapter 11, fig:hur-check-power. A refrigerator on a day with a power cut. Invented data."""

from _e3_11 import FULL, HEAT, dot, figure, graph, np, page, words

KNOTS = [(0, 4), (1.5, 4.2), (3, 3.9), (4.5, 4.2), (6, 4), (7, 8.5), (8, 12), (9, 13.6), (11, 14.1), (13, 14.2), (15, 14.1), (17, 13.9), (18, 9), (19, 5.6), (20, 4.2), (22, 4), (24, 4.1)]


@figure("e3-11-check-power-cut", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Temperature in a refrigerator against the hour of the day. It is near 4 degrees until hour 6, rises to 14 degrees by hour 9, "
            "stays near 14 degrees until hour 17 and is back at 4 degrees at hour 20. Invented data.")
def power(c):
    page(c, FULL, 2.45)
    f = graph(c, (0, 24.6), (0, 16), (1.3, 1.3, 12.0, 5.4), list(range(0, 25, 3)), [0, 4, 8, 12, 16], "hour of the day", "°C")
    xs, ys = zip(*KNOTS, strict=True)
    f.trace(xs, ys, HEAT, 1.8)
    for p in KNOTS:
        dot(c, f.P(p), "open", HEAT)
    for x, name in ((6, "power off"), (17, "power on")):
        u = f.P((x, 0))[0]
        c.segment((u, 1.3), (u, 5.55), color="muted", width=0.9, dash="dashed")
        words(c, u, 5.8, name)
    words(c, 13.35, 5.8, "invented", pos="left", color="mutedtext")
    assert np.interp(13, xs, ys) > 14
