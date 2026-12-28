"""T2, Chapter 12, fig:mbr-unused-bed. The seats that are taken in a bed of 2 m when the first trace comes out, with a front of 0.4 m."""

from _t2 import BACK, HEAT, MOLECULES, page, says, tint, words
from _t2_01 import graph
from _t2_12 import bed, front

from chb.figlib import FULL, figure


@figure("t2-12-unused-bed", size=(FULL, 2.7), kind="graph",
        alt="The part of the seats that are taken along a bed of 2 metres. It is 1 as far as 1.6 metres and falls to 0 at 2 metres. "
            "The area below is green, and the area above the fall is pale: one tenth of the bed.")
def views(c):
    page(c, FULL, 2.7)
    L, W = 2.0, 0.4
    g = graph(c, (1.4, 1.5, 9.4, 4.9), (0, L), (0, 1.1), [0, 0.5, 1, 1.6, 2], [0, 0.5, 1], "place in the bed in m", "seats taken, as a share")
    F = [(L * i / 400, front(L * i / 400, L - W / 2, W)) for i in range(401)]
    used = sum(f for _, f in F[1:]) / 400
    assert abs(used - 0.9) < 0.002
    c.path([g(0, 0)] + [g(x, f) for x, f in F] + [g(L, 0)], closed=True, color=None, fill=tint(MOLECULES, 0.65), layer=BACK)
    c.path([g(x, f) for x, f in F if x >= 1.6] + [g(L, 1)], closed=True, color=None, fill=tint(HEAT, 0.8), layer=BACK)
    c.path([g(x, f) for x, f in F], color=MOLECULES, width=2.1)
    c.segment(g(L, 0), g(L, 1.1), color="ink", width=1.2)
    bed(c, 1.4, 5.7, 9.4, 6.5, lambda s: front(s * L, L - W / 2, W), r=0.12, up=False)
    words(c, *g(0.8, 0.5), "used: 90 percent", colour=MOLECULES)
    words(c, 9.7, g(0, 0.85)[1], ["not used:", "10 percent"], pos="right", colour=HEAT)
    words(c, 9.7, g(0, 0.12)[1], "the exit", pos="right")
    says(c, 13.2, 0.35, "computed")
