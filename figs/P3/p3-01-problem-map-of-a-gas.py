"""P3, Chapter 1, fig:zer-problem-map-of-a-gas. A round trip of 1 mol of an ideal gas in three steps."""

import numpy as np
from _p3 import STRUT
from _p3_01 import bar

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B, C = (10, bar(10, 300)), (20, bar(20, 600)), (20, bar(20, 300))
assert abs(A[1] - B[1]) < 1e-9 and round(A[1], 2) == 2.49 and round(C[1], 2) == 1.25


@figure("p3-01-problem-map-of-a-gas", size=(WIDE, 2.8), kind="graph", aspect="auto",
        alt="Pressure against volume. A is at 10 litres and 2.49 bar, B at 20 litres and 2.49 bar, C at 20 litres and 1.25 bar. A level arrow leads from A to B, an upright arrow down from B to C, "
            "and a curve back from C to A.")
def gas_map(c):
    ph.plot_frame(c, 0, 25, 0, 3, x="V", xunit="L", y="p", yunit="bar", xticks=(0, 5, 10, 15, 20, 25), yticks=(0, 1, 2, 3))
    v = np.linspace(20, 10, 80)
    curve = list(zip(v, bar(v, 300), strict=True))
    c.path([A, B], color="accent", width=1.6)
    c.path([B, C], color="accent", width=1.6)
    c.path(curve, color="accent", width=1.6)
    c.arrow((14, A[1]), (15.6, A[1]), color="accent", width=1.6)
    c.arrow((20, 2.0), (20, 1.78), color="accent", width=1.6)
    c.arrow(curve[38], curve[43], color="accent", width=1.6)
    for name, q, pos, words in (("A", A, "above left", "2.49 bar"), ("B", B, "above right", "2.49 bar"), ("C", C, "below right", "1.25 bar")):
        c.point(q, color="ink", r=3.0)
        c.text(q, STRUT + f"{name}: {words}", pos=pos, gap=2)
    c.helper((10, 0), A)
    c.helper((20, 0), C)
