"""T6, Chapter 7, after the labs. What the model says for one cup and for the third of three cups."""

from _t6 import REAL, TANK, mark, page, plot, says, words
from _t6_07 import FULL, ONE, THREE, figure, same

H = 2.9
same(ONE[3], 0.51, 2), same(ONE[6], 0.26, 2), same(ONE[9], 0.13, 2)


@figure("t6-07-lab-model-lines", size=(FULL, H), kind="graph",
        alt="The share of the colour against the rounds. One cup: it falls from one, 0.51 after three rounds, 0.26 after six, 0.13 after nine. The third of three cups: it starts at zero, climbs to one third at rounds five and six, and is almost clear after eighteen.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 12.4, 6.1), (0, 18.5), (0, 1.08), (0, 3, 6, 9, 12, 15, 18), (0, 0.125, 0.25, 0.5, 1), "rounds", "share of the first colour", ytick=lambda v: {0: "0", 0.125: "1/8", 0.25: "1/4", 0.5: "1/2", 1: "1"}[v])
    for v, n in ((0.5, 4), (0.25, 7), (0.125, 10)):
        c.segment(at(0, v), at(n, v), width=0.7, dash="dotted")
    for pts, col in (([0.8 ** n for n in range(19)], TANK), ([THREE[n][2] for n in range(19)], REAL)):
        c.path([at(n, y) for n, y in enumerate(pts)], color=col, width=1.4)
        for n, y in enumerate(pts):
            mark(c, *at(n, y), colour=col, r=0.07)
    words(c, *at(2.3, 0.72), "one cup", pos="right", colour=TANK)
    words(c, *at(8.0, 0.36), "the third of three cups", pos="right", colour=REAL)
    says(c, 13.3, 0.3, "computed, perfect stirring")
