"""T6, Chapter 2, fig:rfd-spread-the-points. Six rates with a random error of 5 percent (random.Random(1)), once with concentrations from 0.45 to 0.55 and once from 0.1 to 1.0, evenly spaced as logarithms. The fans are one error of the slope wide on each side. Truth: order 1."""

import math
import random

from _t6 import A, mol, page, plot, ring, says, words
from _t6_02 import band, line, same

from chb.figlib import FULL, figure


@figure("t6-02-spread-the-points", size=(FULL, 3.3), kind="graph",
        alt="Two graphs of rate against concentration on axes that count in factors. On the left six rings stand close together, "
            "and a wide fan of lines passes through them. On the right the six rings are spread over a factor of ten, and the fan "
            "is as thin as a line.")
def views(c):
    page(c, FULL, 3.3)
    L = math.log10
    for k, (x, lo, hi, want, name) in enumerate(((1.5, 0.45, 0.55, 0.30, "all in one place"), (8.2, 0.1, 1.0, 0.03, "spread"))):
        rnd = random.Random(1)
        us = [L(lo) + (L(hi) - L(lo)) * i / 5 for i in range(6)]
        pts = [(u, L(0.05) + u + L(1 + rnd.gauss(0, 0.05))) for u in us]
        s, foot, sxx = line(pts)
        err = L(math.e) * 0.05 / math.sqrt(sxx)
        same(err, want, 2)
        m, v = sum(us) / 6, foot + s * sum(us) / 6
        at = plot(c, (x, 1.75, x + 4.6, 6.1), (-1.1, 0.1), (L(0.0035), L(0.07)), (-1, L(0.3), 0), (L(0.005), L(0.01), L(0.02), L(0.05)), "concentration, mol/L", "rate, mol/(L min)" if k == 0 else "", tick=lambda u: f"{10 ** u:.1f}", ytick=(lambda v: f"{10 ** v:g}") if k == 0 else (lambda v: ""))
        band(c, at, -1.08, m, lambda u: v + (s + err) * (u - m), lambda u: v + (s - err) * (u - m), colour=A, share=0.75)
        band(c, at, m, 0.08, lambda u: v + (s - err) * (u - m), lambda u: v + (s + err) * (u - m), colour=A, share=0.75)
        for u, w in pts:
            ring(c, *at(u, w), r=0.08)
        words(c, x + 2.3, 7.65, name)
        words(c, x + 2.3, 7.22, f"order known to {err:.2f}", colour=A)
    says(c, 13.2, 0.35, "simulated with an error of 5 percent")
