"""P1, Chapter 9, fig:bon-what-is-salt-votes. Four drawings of solid salt for a vote. One of them is right."""

import numpy as np
from _p1_09 import MARK, anion, cation

from chb.figlib import FULL, figure
from chb.figlib import elements as el


@figure("p1-09-what-is-salt-votes", size=(FULL, 1.95), panels=4, kind="particles",
        alt="Four drawings. (a) Pairs of one sodium ion and one chloride ion with wide gaps between the pairs. (b) Rows in "
            "which sodium ions and chloride ions take turns, with no gaps. (c) Rows of atoms without a charge, Na and Cl "
            "in turn. (d) Ions in no order, with arrows of motion.")
def what_is_salt_votes(*panels):
    for c in panels:
        c.view(-0.65, 4.45, -0.65, 4.45)
        c.polygon([(-0.62, -0.62), (4.42, -0.62), (4.42, 4.42), (-0.62, 4.42)], fill="white", color="muted", width=0.6)
    a, b, n, d = panels
    for x, y, turn in ((0.55, 0.3, 0), (2.9, 0.35, 0), (0.1, 1.75, 0), (2.5, 1.9, 0), (0.6, 3.35, 0), (3.0, 3.5, 0)):
        cation(a, x - 0.1, y, r=0.32, show="none")
        anion(a, x + 0.7, y, r=0.46, show="none")
        a.label((x - 0.1, y), "+", pos="center", size="scriptsize")
        a.label((x + 0.7, y), "-", pos="center", size="scriptsize")
    for c in (b, n):
        for x in range(5):
            for y in range(5):
                p = (0.95 * x, 0.95 * y)
                first = (x + y) % 2
                if c is b:
                    (cation if first else anion)(c, *p, r=0.35 if first else 0.5, show="none")
                    c.label(p, "+" if first else "-", pos="center", size="scriptsize")
                else:
                    el.atom(c, p, "Na" if first else "Cl", r=0.5 if first else 0.34, show="symbol", size="tiny")
    rng, put = np.random.default_rng(5), []
    while len(put) < 14:
        p = rng.uniform(0, 3.85, 2)
        if all(np.hypot(*(p - q)) > 1.02 for q in put):
            put.append(p)
    for i, p in enumerate(put):
        t = rng.uniform(0, 2 * np.pi)
        r = 0.32 if i % 2 else 0.44
        v = np.array((np.cos(t), np.sin(t)))
        if not np.all(np.abs(p + v * 0.85 - 1.9) < 2.4):
            v = -v
        d.arrow(p + v * r, p + v * (r + 0.42), color=MARK, width=0.9)
        (cation if i % 2 else anion)(d, *p, r=r, show="none")
        d.label(p, "+" if i % 2 else "-", pos="center", size="scriptsize")
