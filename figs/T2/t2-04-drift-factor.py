"""T2, Chapter 4, fig:mfx-drift-factor. The drift factor for water under dry air against its temperature. On screen the interactive mfx-drift-factor."""

from _t2 import HEAT, MARK, MOLECULES, page, says, words
from _t2_04 import drift, graph, share

from chb.figlib import FULL, figure


@figure("t2-04-drift-factor", size=(FULL, 2.8), kind="graph",
        alt="The drift factor against the temperature of the water. It is close to 1 up to 40 °C, 1.11 at 60, 1.35 at 80 and 2.16 "
            "at 95 °C, and it climbs without a limit towards 100 °C.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.6, 1.5, 9.4, 6.0), (0, 100), (1, 3), [0, 20, 40, 60, 80, 100], [1, 1.5, 2, 2.5, 3], "water in °C", "drift factor")
    c.segment(g(100, 1), g(100, 3), color=HEAT, width=1.0, dash="dashed")
    temps = [t for t in [k * 0.5 for k in range(200)] if drift(share(t)) < 3]
    c.path([g(t, drift(share(t))) for t in temps], color=MOLECULES, width=2.0)
    for t in (20, 60, 80, 95):
        c.circle(g(t, drift(share(t))), 0.09, fill=MOLECULES, color=MOLECULES, layer=MARK)
    words(c, *g(20, 1.2), "1.01")
    words(c, *g(57, 1.27), "1.11")
    words(c, *g(76, 1.52), "1.35")
    words(c, *g(90, 2.2), "2.16", pos="left")
    words(c, 9.8, 5.6, "at 100 °C it boils", pos="right", colour=HEAT)
    words(c, 9.8, 4.2, ["the simple law", "is good down here,", "where the curve", "lies on 1"], pos="right")
    says(c, 13.2, 0.4, "computed")
