"""T3, Chapter 6, fig:nrj-lamp-account. Current for one kilogram against the quantum yield."""

import math

from _t3 import GREY, MARK, MASS, WATER, page, words
from _t3_06 import graph, lamp
from chb.figlib import FULL, figure


@figure("t3-06-lamp-account", size=(FULL, 3.0), kind="graph",
        alt="Both axes go in steps of ten. Three straight parallel lines fall from the left to the right, for lamps with 10, 50 and"
            " 90 percent. On the line for 50 percent three points are marked: 98 kilowatt hours at 0.01, 9.8 at 0.1 and 0.98 at 1.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.7, 1.35, 11.3, 6.4), (-2, 0), (-1, 3), range(-2, 1), range(-1, 4), "quantum yield", "kWh for 1 kg of product", xticklabels=["0.01", "0.1", "1"],
              yticklabels=["0.1", "1", "10", "100", "1000"])
    for share, ink, dash in ((0.1, GREY, "dashed"), (0.5, WATER, "solid"), (0.9, MASS, "dotted")):
        f.curve(((-2, 0), (math.log10(lamp(0.01, share)), math.log10(lamp(1, share)))), color=ink, width=1.9, dash=dash)
        x, y = f(0, math.log10(lamp(1, share)))
        words(c, x + 0.15, y + (0.08 if share == 0.5 else -0.15 if share == 0.9 else 0), f"lamp {100 * share:.0f} percent", pos="right", colour=ink)
    for e, t in ((-2, "98"), (-1, "9.8"), (0, "0.98")):
        x, y = f(e, math.log10(lamp(10 ** e, 0.5)))
        c.circle((x, y), 0.08, fill=WATER, color=WATER, layer=MARK)
        words(c, x + (0.42 if e < 0 else -0.3), y + (0.2 if e < 0 else 0.42), t, colour=WATER)
