"""P2, Chapter 1, fig:eqp-row-reduction-steps. The table of the ethanol flame on its way to the answer, as the program
sims/P2/balance does it."""

import json
import os

from chb.figlib import FULL, figure, tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
RUN = json.load(open(os.path.join(ROOT, "sims", "P2", "balance", "out", "equations.json"), encoding="utf-8"))["equations"][0]
STEPS = [(s["ops"] or [], s["matrix"]) for s in RUN["steps"]]
ALT = ("Four tables of three rows and four columns. (a) The start, 2 0 1 0, 6 0 0 2, 1 2 2 1. (b) The first column has "
       "zeros under the 2. (c) The second and the third row have changed places. (d) The end, 3 0 0 1, 0 1 0 1, "
       "0 0 3 -2: each of the first three columns has one number that is not zero.")
WORDS = ["the count of the atoms", "clear the first column", "swap two rows", "clear the third column"]


@figure("p2-01-row-reduction-steps", size=(FULL, 2.6), alt=ALT, kind="drawing", panels=True)
def row_reduction_steps(c):
    assert RUN["substances"] == ["C2H5OH", "O2", "CO2", "H2O"] and len(STEPS) == 4
    assert STEPS[-1][1] == [[3, 0, 0, 1], [0, 1, 0, 1], [0, 0, 3, -2]]
    dx, dy = 0.72, 0.62
    for k, (ops, m) in enumerate(STEPS):
        x0, y0 = 8.2 * (k % 2), -3.3 * (k // 2)
        c.text((x0, y0 + 0.75), f"({'abcd'[k]}) {WORDS[k]}", pos="right", gap=0)
        for i, row in enumerate(m):
            for j, a in enumerate(row):
                p = (x0 + 0.5 + dx * j, y0 - dy * i)
                if a == 0:
                    c.rounded_rect(p[0] - 0.27, p[1] - 0.25, p[0] + 0.27, p[1] + 0.25, 0.06, color=None,
                                   fill=tint("accent", 0.8))
                c.label(p, str(a), pos="center")
        for s, x in ((1, x0), (-1, x0 + 1.0 + 3 * dx)):
            top, low = y0 + 0.36, y0 - 2 * dy - 0.36
            c.path([(x + 0.14 * s, top), (x, top), (x, low), (x + 0.14 * s, low)], width=1.1)
        for i, o in enumerate(ops):
            row = int(o[2]) - 1
            c.label((x0 + 1.35 + 3 * dx, y0 - dy * (row if len(ops) > 1 else 1.5)), o, pos="right", gap=0, size="small")
