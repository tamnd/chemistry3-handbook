"""T2, Chapter 12, fig:mbr-price-against-recovery. The work for a cubic metre of fresh water against the share that is taken: one pump without and with the return of the energy of the brine, and the least work."""

import math

from _t2 import MARK, STILL, WATER, page, says, words
from _t2_01 import graph
from _t2_12 import FIRST, SALT

from chb.figlib import FULL, figure


@figure("t2-12-price-against-recovery", size=(FULL, 2.9), kind="graph",
        alt="Three curves of the work for a cubic metre against the share of the sea water that is taken. The upper curve for one "
            "pump without return has its lowest point of 2.9 at one half. The middle curve with return rises from 0.7 to nearly 5. "
            "The lowest curve, the least work, rises from 0.7 to 1.9.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.5, 9.3, 6.3), (0, 0.9), (0, 5), [0, 0.2, 0.4, 0.5, 0.6, 0.8], [0, 1, 2, 3, 4, 5], "share of the sea water that is taken", "work in kWh for one m³ of fresh water")
    last = lambda r: FIRST / (1 - r)
    least = lambda r: -FIRST * math.log(1 - r) / r
    assert [round(v, 2) for v in (last(0.5) / 0.5, last(0.5), least(0.5))] == [2.89, 1.44, 1.0]
    R = [0.01 * i for i in range(1, 91)]
    for fn, ink, dash in ((lambda r: last(r) / r, SALT, "solid"), (last, STILL, "solid"), (least, WATER, "solid")):
        c.path([g(r, fn(r)) for r in R if fn(r) <= 5], color=ink, width=2.0, dash=dash)
        c.circle(g(0.5, fn(0.5)), 0.1, fill=ink, color=ink, layer=MARK)
    words(c, 9.55, g(0, 4.4)[1], ["one pump, the push", "of the brine is lost:", "2.89 at one half"], pos="right", colour=SALT)
    words(c, 9.55, g(0, 2.9)[1], ["the brine gives", "its push back: 1.44"], pos="right", colour=STILL)
    words(c, 9.55, g(0, 1.45)[1], "the least: 1.00", pos="right", colour=WATER)
    says(c, 13.2, 0.35, "computed without losses")
