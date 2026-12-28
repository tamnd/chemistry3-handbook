"""T2, Chapter 10, fig:abx-two-questions-one-tower. The number of chances and the height of one chance."""

from _t2 import BACK, MOLECULES, STILL, WATER, page, tint, words
from _t2_10 import PHI, UNIT, graph, heap, random, shell, units

from chb.figlib import FULL, figure

N = units(PHI)
assert round(N, 1) == 6.4 and round(UNIT * N, 1) == 3.8


@figure("t2-10-two-questions-one-tower", size=(FULL, 3.0), kind="drawing",
        alt="On the left a small graph with a line and a curve and the question how many chances, with the answer 6.4 and no unit. "
            "On the right a piece of wet packing and the question how high is one chance, with the answer 0.6 metres. Below, the "
            "product is 3.8 metres.")
def views(c):
    page(c, FULL, 3.0)
    for x, t, col in ((0.3, "How many chances?", MOLECULES), (7.0, "How high is one chance?", WATER)):
        c.rounded_rect(x, 1.75, x + 6.2, 7.35, 0.15, color=col, width=1.0, fill=tint(col, 0.96), layer=BACK)
        words(c, x + 3.1, 6.85, t, colour=col)
    g = graph(c, (1.2, 2.5, 3.9, 5.9), (0, 2), (0, 2.2), [], [], "", "", over=0.1)
    c.path([g(0, 0), g(1.8, 1.2 * 1.1)], color=MOLECULES, width=1.8)
    c.path([g(0, 0.25), g(1.4, 2)], color=STILL, width=1.8)
    for x in (0.35, 0.7, 1.05, 1.4):
        c.segment(g(x, 1.32 / 1.8 * x), g(x, 0.25 + 1.75 / 1.4 * x), color="ink", width=0.8)
    words(c, 5.2, 4.7, ["line", "and curve"])
    words(c, 5.2, 3.0, "6.4", colour=MOLECULES)
    rng = random.Random(5)
    shell(c, 7.7, 2.4, 9.7, 6.2)
    heap(c, rng, 7.75, 2.6, 9.65, 6.0, r=0.3)
    c.arrow((10.05, 3.3), (10.05, 5.1), color="ink", width=0.8, both=True)
    words(c, 11.7, 5.1, ["films, surface", "and speed"])
    words(c, 11.7, 3.4, r"0.6 m", colour=WATER)
    words(c, 6.73, 0.95, r"height = 6.4 $\times$ 0.6 m = 3.8 m")
