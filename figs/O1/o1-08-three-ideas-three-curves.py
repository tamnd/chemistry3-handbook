"""O1, Chapter 8, fig:sub-three-ideas. The rotation that is left for three ideas, with the angles of experiment 8 of 1935.

The acts of each molecule come from the first clock: x = k2 b t with k2 = 3.00e-5/(0.1377 x 0.160) L/(mol s)."""

import math

import numpy as np
from _o1_08 import EXCHANGE, TURNED, page, table, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RUN = [r for r in table("hughes-1935", "runs") if r["experiment"] == "8"]
K = np.mean(EXCHANGE) * 1e-5 / (0.1377 * 0.160)
X = [K * float(r["b_mol_per_l"]) * float(r["seconds"]) for r in RUN]
Y = [float(r["degrees"]) / float(RUN[0]["degrees"]) for r in RUN]
MISS = [max(abs(y - f(x)) for x, y in zip(X, Y, strict=True)) for f in (lambda x: math.exp(-2 * x), lambda x: math.exp(-x), lambda x: 1)]
assert len(RUN) == 9 and MISS[0] < 0.06 < 0.2 < MISS[1] < MISS[2], MISS


@figure("o1-08-three-ideas-three-curves", size=(FULL, 2.8), kind="graph",
        alt="A graph of the part of the rotation that is left against the acts for each molecule, from 0 to 1.4. The upper line stays at 1: no act turns. The "
            "middle curve falls to 0.25: half and half. The lowest curve falls to 0.06: each act turns. Nine measured points lie on the lowest curve.")
def three_ideas(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 1.4), (0, 1), box=(1.5, 1.15, 9.0, 6.2))
    f.axes(x="x", y="", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4], yticks=[0, 0.25, 0.5, 0.75, 1])
    words(c, 0.4, 6.75, "part of the rotation that is left", "ink", "right")
    words(c, 5.2, 0.35, "acts for each molecule", "mutedtext")
    for fn, colour, dash, t, dy in ((lambda x: 1.0, "ink", "dashed", "no act turns: 1", 0), (lambda x: math.exp(-x), "ink", "dotted", "half and half: $\\mathrm{e}^{-x}$", 0),
                                (lambda x: math.exp(-2 * x), TURNED, "solid", "each act turns: $\\mathrm{e}^{-2x}$", 0)):
        f.curve(fn, 0, 1.4, color=colour, dash=dash)
        words(c, 9.25, f(1.4, fn(1.4))[1] + dy, t, colour, "right")
    for x, y in zip(X, Y, strict=True):
        c.circle(f(x, y), 0.095, fill="ink", color="white", width=0.6)
    words(c, 9.25, 1.15 + 5.05 * 0.62, "points: angles of 1935", "mutedtext", "right")
