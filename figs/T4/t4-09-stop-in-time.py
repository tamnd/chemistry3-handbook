"""T4, Chapter 9, fig:crk-stop-in-time. 100 molecules of ethane at 850 °C: ethane falls, ethene climbs and falls again, soot grows."""

from _t4_09 import FEED, FULL, GOOD, LINE, SOOT, dot, figure, graph, page, run, says, words

H = 3.4
ROWS = run(850, 1.0)
BEST = max(ROWS, key=lambda r: r[2])
at = lambda t: min(ROWS, key=lambda r: abs(r[0] - t))                                            # noqa: E731
assert 0.22 < BEST[0] < 0.23 and round(100 * BEST[2]) == 69 and round(100 * at(0.25)[2]) == 69 and round(100 * at(0.5)[2]) == 59


@figure("t4-09-stop-in-time", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three curves against the time in the tube, from 0 to 1 second. Ethane falls steeply. Ethene climbs to 69 of 100 at about a quarter of a "
            "second and then falls, to 59 after half a second. Soot climbs slowly and all the time. A dotted line at a quarter of a second is the end of "
            "the tube.")
def views(c):
    page(c, FULL, H)
    g = graph(c, (1.3, 1.35, 11.3, 7.4), (0, 1), (0, 100), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 20, 40, 60, 80, 100], "time in the tube, in s", "of 100 molecules of ethane")
    for k, ink in ((1, FEED), (2, GOOD), (3, SOOT)):
        c.path([g(r[0], 100 * r[k]) for r in ROWS[::20]], color=ink, width=2.0)
    c.path([g(0.25, 0), g(0.25, 100)], color=LINE, width=1.8, dash="dotted")
    words(c, *g(0.265, 94), "the end of the tube", pos="right", colour=LINE)
    dot(c, *g(BEST[0], 100 * BEST[2]), colour=GOOD)
    words(c, *g(0.235, 77), "69", pos="left", colour=GOOD)
    dot(c, *g(0.5, 100 * at(0.5)[2]), colour=GOOD)
    words(c, *g(0.51, 66), "59", colour=GOOD)
    end = ROWS[-1]
    words(c, 11.45, g(1, 100 * end[1])[1] - 0.05, "ethane", pos="right", colour=FEED)
    words(c, 11.45, g(1, 100 * end[2])[1] - 0.12, "ethene", pos="right", colour=GOOD)
    words(c, 11.45, g(1, 100 * end[3])[1] + 0.12, "to soot", pos="right", colour=SOOT)
    says(c, 13.2, 0.25, "model of ours")
