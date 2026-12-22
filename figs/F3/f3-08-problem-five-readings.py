"""F3, Chapter 8, fig:two-problem-five-readings. The five readings and the gaps of the ten deals (made-up numbers)."""

import itertools

from _f3_08 import AIR, GAP, MADE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B = [3, 5], [4, 7, 8]
V = A + B
GAPS = sorted((sum(V) - V[i] - V[j]) / 3 - (V[i] + V[j]) / 2 for i, j in itertools.combinations(range(5), 2))
REAL = sum(B) / 3 - sum(A) / 2
assert [f"{g:.2f}" for g in GAPS] == ["-3.50", "-1.83", "-1.00", "-1.00", "-0.17", "-0.17", "0.67", "1.50", "2.33", "3.17"]
assert f"{REAL:.2f}" == "2.33" and sum(abs(g) >= REAL - 1e-9 for g in GAPS) == 3


@figure("f3-08-problem-five-readings", size=(WIDE, 1.0), aspect="auto", kind="graph",
        alt="An axis from 2 to 9 milligrams per litre with five dots: two of the upper reach at 3 and 5, three of the lower reach at 4, 7 and 8.")
def problem_five_readings(c):
    f = ph.Frame(c, (-0.6, 9.4), (-0.8, 2.6))
    c.path([f(2, 0), f(9, 0)], width=0.8)
    for v in range(2, 10):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v), pos="below", gap=3)
    c.text(f(5.5, -1.5), "nitrate, mg/L", pos="center")
    for g, colour, y, name in ((A, MADE, 1.8, "above"), (B, AIR, 0.75, "below")):
        c.text(f(1.7, y), name, pos="left", gap=0, color=colour)
        for v in g:
            c.point(f(v, y), color=colour, r=2.4)
