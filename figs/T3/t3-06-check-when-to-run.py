"""T3, Chapter 6, fig:nrj-check-when-to-run. An invented day with three bars."""

import math

from _t3 import GREY, MASS, WATER, page, says
from _t3_06 import graph, rect
from chb.figlib import FULL, figure


@figure("t3-06-check-when-to-run", size=(FULL, 2.8), kind="graph",
        alt="A curve over 24 hours that is high in the morning at eight, low at two in the night and in the early afternoon, and "
            "highest at seven in the evening. Three bars with the letters A, B and C lie under the curve. A reaches from 6 to 10 "
            "o'clock, B from 12 to 16, C from 17 to 21.")
def views(c):
    page(c, FULL, 2.8)
    def g(h):
        return 180 + 90 * math.exp(-((h - 8) / 2.2) ** 2) + 140 * math.exp(-((h - 19) / 2.5) ** 2) - 90 * math.exp(-((h - 14) / 2.6) ** 2) - 40 * math.exp(-((h - 2) / 2.5) ** 2)

    f = graph(c, (1.6, 1.35, 13.0, 5.9), (0, 24), (0, 350), range(0, 25, 2), range(0, 351, 50), "hour of the day", "g of carbon dioxide for 1 kWh")
    hs = [i / 10 for i in range(241)]
    f.curve((hs, [g(h) for h in hs]), color=GREY, width=1.9)
    for name, a, ink in (("A", 6, MASS), ("B", 12, WATER), ("C", 17, "#8F5B00")):
        p, q = f(a, 20), f(a + 4, 55)
        rect(c, *p, *q, ink, ink, 0.5, 1.0)
        c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), r"\textbf{" + name + "}")
    says(c, 13.0, 6.35, "invented day")
