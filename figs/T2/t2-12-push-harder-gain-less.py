"""T2, Chapter 12, fig:mbr-push-harder-gain-less. The flow with and without the pile of salt at the wall."""

from _t2 import BACK, GREY, MARK, WATER, page, pile, says, tint, words
from _t2_01 import graph
from _t2_12 import K_FILM, SALT, flow

from chb.figlib import FULL, figure


@figure("t2-12-push-harder-gain-less", size=(FULL, 2.8), kind="graph",
        alt="The flow against the pressure from 20 to 120 bar. The straight line without the pile reaches 94 at 120 bar. The line "
            "with the pile bends and reaches 65.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.4, 1.5, 9.4, 6.0), (20, 120), (0, 100), [26, 40, 60, 80, 100, 120], [0, 20, 40, 60, 80, 100], "pressure in bar", "water in L/(m² h)")
    P = [26 + 94 * i / 100 for i in range(101)]
    c.path([g(p, flow(p)) for p in P] + [g(p, flow(p, k=K_FILM)) for p in reversed(P)], closed=True, color=None, fill=tint(SALT, 0.9), layer=BACK)
    c.path([g(26, 0), g(120, 94)], color=GREY, width=1.6, dash="dashed")
    c.path([g(p, flow(p, k=K_FILM)) for p in P], color=WATER, width=2.1)
    for p in (40, 60, 80, 100, 120):
        c.circle(g(p, flow(p, k=K_FILM)), 0.09, fill=WATER, color=WATER, layer=MARK)
    words(c, 9.65, g(0, 94)[1], ["without the pile"], pos="right", colour="mutedtext")
    words(c, 9.65, g(0, 79)[1], ["what the pile takes"], pos="right", colour=SALT)
    words(c, 9.65, g(0, 63)[1], ["with the pile"], pos="right", colour=WATER)
    says(c, 13.2, 0.35, "computed")
