"""B1, Chapter 5, fig:fld-melt. The open share of ribonuclease against the temperature, from 476 kJ/mol and 335 K."""

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_03 import graph
from _b1_05 import COLD, HOT, share
from chb.figlib import FULL, figure


@figure("b1-05-melting-curve", size=(FULL, 3.0), kind="graph",
        alt="A graph of the open share of ribonuclease in percent against the temperature from 315 to 355 K. The curve lies near zero up to 325 K, climbs steeply, passes 50 percent at 335 K and is near 100 from 345 K on. "
            "Two marks show 10 percent at 330.9 K and 90 percent at 339.4 K.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.4, 1.35, 11.3, 5.3, (315, 355), (0, 100), range(315, 356, 10), range(0, 101, 25), "temperature in K", "open chains, in percent")
    t = np.linspace(315, 355, 321)
    s = np.array([100 * share(v) for v in t])
    low, high = np.interp((10, 90), s, t)
    assert 8.3 < high - low < 8.9
    for v, y in ((low, 10), (high, 90)):
        c.segment(at(v, 0), at(v, 100), color="muted", width=0.8, dash="dashed")
        c.circle(at(v, y), 0.08, n=24, fill="white", color=PROTEIN, width=1.4)
    c.path([at(*q) for q in zip(t, s)], color=PROTEIN, width=2.2)
    c.segment(at(315, 50), at(340, 50), color="muted", width=0.8, dash="dotted")
    c.circle(at(335, 50), 0.12, n=30, fill=PROTEIN, color=None)
    c.text(at(340, 50), STRUT + r"half are open: $T_\mathrm{m} = 335$ K", pos="right", gap=3)
    p, q = at(low, 106), at(high, 106)
    c.arrow(p, q, both=True, color="ink", width=0.8)
    c.text(q, STRUT + "about 9 degrees", pos="right", gap=3)
    c.text(at(317, 12), STRUT + "folded", pos="right", color=COLD, gap=0)
    c.text(at(354, 88), STRUT + "open", pos="left", color=HOT, gap=0)
