"""T2, Chapter 1, fig:stw-width-against-root. The root of the mean square of 400 simulated walkers against the root of the steps."""

from _t2 import MOLECULES, words
from _t2_01 import MARK, graph, math, page, random, walk

from chb.figlib import FULL, figure

CROWD = [walk(random.Random(100 + k), 400) for k in range(400)]
FOUND = [(r, math.sqrt(sum(w[r * r] ** 2 for w in CROWD) / 400)) for r in range(1, 21)]
assert all(abs(d / r - 1) < 0.12 for r, d in FOUND)


@figure("t2-01-width-against-root", size=(FULL, 2.75), kind="graph",
        alt="Points from a simulated crowd of 400 walkers lie close to a straight line through zero. After 100 steps the typical "
            "distance is about 10 steps, and after 400 steps about 20.")
def views(c):
    page(c, FULL, 2.75)
    g = graph(c, (1.3, 1.45, 8.9, 5.9), (0, 21), (0, 21), [0, 5, 10, 15, 20], [0, 5, 10, 15, 20], "square root of the number of steps",
            "typical distance in steps")
    c.path([g(0, 0), g(20.5, 20.5)], color="ink", width=1.3)
    for r, d in FOUND:
        c.circle(g(r, d), 0.085, fill=MOLECULES, color=MOLECULES, width=0.5, layer=MARK)
    c.circle((9.7, 5.3), 0.085, fill=MOLECULES, color=MOLECULES, width=0.5)
    words(c, 9.95, 5.1, ["400 walkers,", "simulated"], pos="right", colour=MOLECULES)
    c.segment((9.5, 4.0), (9.9, 4.0), color="ink", width=1.3)
    words(c, 9.95, 3.8, ["the theorem:", "root of the steps"], pos="right")
    words(c, 9.5, 2.5, ["100 steps: 10", "400 steps: 20"], pos="right", colour="mutedtext")
