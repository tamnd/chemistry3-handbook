"""P3, Chapter 1, fig:zer-two-numbers-enough. The states of 1 mol of an ideal gas as points on a map of p against V."""

import numpy as np
from _p3 import STRUT
from _p3_01 import bar

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

P = bar(20, 300)
assert round(P, 2) == 1.25


@figure("p3-01-two-numbers-enough", size=(WIDE + 0.2, 2.9), kind="graph", aspect="auto",
        alt="Pressure against volume, 0 to 40 litres and 0 to 4 bar. Three falling curves are the lines of 150, 300 and 600 kelvin. A point stands at 20 litres and 1.25 bar, on the curve of "
            "300 kelvin. Dashed lines lead from the point to the two axes.")
def state_map(c):
    ph.plot_frame(c, 0, 40, 0, 4, x="V", xunit="L", y="p", yunit="bar", xticks=(0, 10, 20, 30, 40), yticks=(0, 1, 2, 3, 4))
    for kelvin in (150, 300, 600):
        v = np.linspace(bar(1, kelvin) / 4, 40, 200)
        here = kelvin == 300
        c.path(list(zip(v, bar(v, kelvin), strict=True)), color="accent" if here else "muted", width=1.5 if here else 1.0)
        c.text((40, bar(40, kelvin)), STRUT + f"{kelvin} K", pos="right", color="accent" if here else "mutedtext", gap=2)
    c.helper((20, 0), (20, P))
    c.helper((0, P), (20, P))
    c.point((20, P), color="ink", r=3.0)
    c.path([(21.2, 3.05), (20.3, 1.45)], color="muted", width=0.6)
    c.text((21, 3.6), STRUT + "20 L and 1.25 bar:", pos="right", gap=0)
    c.text((21, 3.25), STRUT + "it must be 300 K", pos="right", gap=0)
