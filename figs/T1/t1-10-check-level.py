"""T1, Chapter 10, Section 1. The two flows of a tank, and three contents. Only one of them belongs to the flows."""

from _t1_10 import FULL, IN, OUT, WATER, figure, page, plot, poly, words

H = 3.5


@figure("t1-10-check-level", size=(FULL, H), kind="graph",
        alt="Above: two flows for 60 minutes. The inflow is 10 litres a minute for 20 minutes and then 4. The outflow is 6 all the time. Below: three contents. A stays high and flat for 20 minutes and then drops to a lower flat line. B rises for 20 minutes and then falls slowly for 40 minutes back to its start. C rises for 20 minutes and then goes on rising more slowly.")
def way(c):
    page(c, FULL, H)
    top = plot(c, (3.1, 5.0, 10.0, 7.7), (0, 60), (0, 11), (0, 20, 40, 60), (0, 4, 6, 10), "Time, min", "Flow, L/min")
    poly(c, top, [(0, 10), (20, 10), (20, 4), (60, 4)], IN)
    poly(c, top, [(0, 6), (60, 6)], OUT, dash="dashed")
    words(c, 10.4, top(0, 4)[1], "in", pos="right", colour=IN)
    words(c, 10.4, top(0, 6)[1], "out", pos="right", colour=OUT)
    shapes = (("A", [(0, 130), (20, 130), (20, 60), (60, 60)]), ("B", [(0, 60), (20, 140), (60, 60)]), ("C", [(0, 60), (20, 110), (60, 150)]))
    for k, (name, pts) in enumerate(shapes):
        x0 = 0.6 + 4.4 * k
        low = plot(c, (x0, 0.75, x0 + 3.3, 2.8), (0, 60), (0, 160), (0, 20, 60), (), "", "Content")
        poly(c, low, pts, WATER, width=1.8)
        words(c, x0 + 3.0, 3.35, name, size="large")
