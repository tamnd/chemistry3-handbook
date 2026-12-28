"""M1, Chapter 10: answer second hump."""

import math

import numpy as np
from _m1_10 import ONE, RADICAL, graph, lines, page, peak, words

from chb.figlib import FULL, figure


H = 2.4


@figure("m1-10-answer-second-hump", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs of the mass against the logarithm of the chain mass. Joined: a high peak at 10,000 g/mol and a small one at 20,000. Handed over: one peak at 10,000 and a low tail to the left "
            "of it, which a dashed line shows ten times higher.")
def answer(c):
    page(c, FULL, H)
    marks, s = (2000, 5000, 10000, 20000), 0.055
    xs = np.linspace(3.0, 4.7, 700)
    # Twenty chains stay alive. Two others died at any mass up to 10,000, so their mass on the scale of the logarithm goes with the square of the mass.
    dead = np.where(xs <= 4, 2 * math.log(10) * 10 ** (2 * (xs - 4)), 0)
    bell = np.exp(-((xs[:, None] - xs[None, :]) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))
    tail = (bell * dead).sum(axis=1) * (xs[1] - xs[0]) / (20 / (s * math.sqrt(2 * math.pi)))
    for k, what in enumerate(("joined", "a hydrogen atom handed over")):
        x0 = 0.7 + 6.6 * k
        f = graph(c, (3.3, 4.6), (0, 1.1), (x0, 1.2, x0 + 5.8, 4.8), tuple(math.log10(m) for m in marks), (), "mass of the chains in g/mol", "mass" if k == 0 else "", up=0.12, xl=tuple(f"{m:,}".replace(",", "{,}") if m > 9999 else str(m) for m in marks))
        words(c, x0 + 2.9, 5.55, what)
        ys = np.array([peak(x, 10000, 1) + (peak(x, 20000, 0.1) if k == 0 else 0) for x in xs]) + (tail if k else 0)
        c.path([f(x, y) for x, y in zip(xs, ys, strict=True) if 3.3 <= x <= 4.6], color=ONE, width=1.9)
        if k:
            c.path([f(x, 10 * y) for x, y in zip(xs, tail, strict=True) if 3.3 <= x <= 4.6], color=RADICAL, width=1.3, dash="dashed")
            lines(c, *f(3.6, 0.42), ("the dead, drawn", "ten times higher"), RADICAL)
        else:
            lines(c, *f(4.4, 0.42), ("two in", "one"), RADICAL)
