"""T2, Chapter 12, fig:mbr-push-against-the-salt. The flow through a dense skin against the pressure, for the sea and for a well with little salt."""

from _t2 import BACK, MARK, MOLECULES, WATER, page, says, words
from _t2_01 import graph, rect
from _t2_12 import SALT, flow

from chb.figlib import FULL, figure


@figure("t2-12-push-against-the-salt", size=(FULL, 2.9), kind="graph",
        alt="Two parallel lines of the flow against the pressure from 0 to 70 bar. The line of the sea crosses zero at 26 bar and "
            "the line of a salty well at 3 bar. Below zero the water goes to the salt.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.5, 9.6, 6.3), (0, 70), (-30, 60), [0, 10, 26, 40, 55, 70], [-20, 0, 20, 40, 60], "pressure on the salty side in bar", "water in L/(m² h)")
    rect(c, *g(0, -30), *g(70, 0), colour=None, fill=SALT, k=0.92, width=0, layer=BACK)
    c.segment(g(0, 0), g(70, 0), color="ink", width=0.8)
    c.path([g(0, -26), g(70, 44)], color=WATER, width=2.1)
    c.path([g(0, -3), g(63, 60)], color=MOLECULES, width=1.6, dash="dashed")
    for p in (10, 26, 55):
        c.circle(g(p, flow(p)), 0.1, fill=WATER, color=WATER, layer=MARK)
    words(c, 9.85, g(0, 44)[1], ["the sea,", "26 bar"], pos="right", colour=WATER)
    words(c, 9.85, g(0, 58)[1], ["a well, 3 bar"], pos="right", colour=MOLECULES)
    words(c, *g(69, -24), "the water goes to the salt", pos="left", colour=SALT)
    words(c, 9.85, g(0, 16)[1], ["one more bar gives", "the same more", "on both lines"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed")
