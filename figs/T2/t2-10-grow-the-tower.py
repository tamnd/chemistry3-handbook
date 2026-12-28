"""T2, Chapter 10, fig:abx-grow-the-tower. The share in the gas and the share at rest with the water, against the height. The still picture of the moving figure abx-grow-the-tower."""

from _t2 import BACK, GREY, MOLECULES, page, tint, words
from _t2_10 import PHI, UNIT, Y_OUT, graph, profile, units

from chb.figlib import FULL, figure

Z = UNIT * units(PHI)
P = profile(PHI, Z)
assert round(Z, 1) == 3.8 and abs(P[-1][1] - Y_OUT) < 1e-9 and round(100 * P[0][2], 2) == 1.33


@figure("t2-10-grow-the-tower", size=(FULL, 3.4), kind="graph",
        alt="A graph of the share against the height of a tower. The share in the gas falls from 2 percent at the bottom to 0.1 "
            "percent at the top at 3.8 metres. The dashed line of the share that agrees with the water runs below it and ends at "
            "zero at the top.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.7, 1.5, 9.6, 7.3), (0, 4), (0, 2), [0, 1, 2, 3, 4], [0, 0.5, 1, 1.5, 2], "height over the bottom in m", "share in percent")
    c.path([*[g(z, 100 * y) for z, y, _ in P], *[g(z, 100 * s) for z, _, s in reversed(P)]], closed=True, color=None, fill=tint(MOLECULES, 0.86), layer=BACK)
    c.path([g(z, 100 * y) for z, y, _ in P], color=MOLECULES, width=2.0)
    c.path([g(z, 100 * s) for z, _, s in P], color=MOLECULES, width=1.5, dash="dashed")
    i = 22
    c.arrow(g(P[i][0], 100 * P[i][1] - 0.03), g(P[i][0], 100 * P[i][2] + 0.03), color="ink", width=1.0)
    c.segment(g(Z, 0), g(Z, 2), color=GREY, width=1.0, dash="dashed")
    words(c, 9.95, 5.4, ["in the gas"], pos="right", colour=MOLECULES)
    c.segment((9.85, 5.4), g(P[45][0], 100 * P[45][1]) + (0.1, 0.05), color=GREY, width=0.6)
    words(c, 9.95, 3.7, ["at rest with", "the water"], pos="right", colour=MOLECULES)
    c.segment((9.85, 3.7), g(P[40][0], 100 * P[40][2]) + (0.1, 0.0), color=GREY, width=0.6)
    words(c, g(Z, 0)[0], 7.55, "top")
    words(c, *(g(0, 0) + (0.65, 0.35)), "bottom")
