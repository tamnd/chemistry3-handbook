"""P2, Chapter 2, fig:sol-dye-limit. Molecules against the number of the glass, to the end of the dye."""

import math

from _p2_02 import DYE, M_DYE, MARK, N_DROP

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

LAST = 20
A1 = 1.30e5 * (1e-3 / M_DYE / 0.200) * 6.0          # the first glass, 6 cm deep, as in dye_colour
EYE = N_DROP * -math.log10(0.98) / A1               # 2 percent of the red light is missing
assert N_DROP / 1e2 > EYE > N_DROP / 1e3            # between glass three and glass four
assert round(N_DROP / 1e18, 2) == 0.76


@figure("p2-02-dye-limit", size=(FULL, 3.1), kind="graph",
        alt="A graph with a log axis. The number of dye molecules falls on a straight line from 7.6 times ten to the 17 "
            "in glass 1 to 0.076 in glass 20. A line where the eye gives up crosses it between glass 3 and glass 4. A "
            "line at one molecule crosses it just before glass 19.")
def dye_limit(c):
    f = pl.Frame(c, (0, 21), (-2, 19), box=(0, 0, 12.4, 6.2))
    powers = range(0, 19, 3)
    f.axes("\\text{glass}", "\\text{molecules in the glass}", xticks=[1, 4, 8, 12, 16, 20], yticks=powers,
           yticklabels=[f"10^{{{p}}}" if p else "1" for p in powers])
    eye = math.log10(EYE)
    c.segment(f(0, eye), f(21, eye), color=MARK, width=1.0, dash="dashed")
    c.text(f(20.8, eye + 0.75), "the eye sees no blue below this line", pos="left", gap=0, color=MARK)
    c.segment(f(0, 0), f(21, 0), color="ink", width=1.0, dash="dashed")
    c.text(f(0.8, 0.75), "one molecule", pos="right", gap=0)
    for g in range(1, LAST + 1):
        c.circle(f(g, math.log10(N_DROP) - (g - 1)), 0.11, color="ink", width=0.5,
                 fill=DYE if math.log10(N_DROP) - (g - 1) > 0 else "white")
