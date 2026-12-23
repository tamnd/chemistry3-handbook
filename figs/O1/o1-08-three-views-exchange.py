"""O1, Chapter 8, fig:sub-three-views. 2-Iodooctane and the iodide ion in three views, one iodine drawn dark."""

import numpy as np
from _o1_08 import CENTRE, IN, OUT, arrow, ball, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LEFT = {"C8H17I": 1, "I-": 1}


def molecule(c, x, y, iodine, back=False):
    """A molecule as a chain of eight balls with iodine on the second one."""
    s = -1 if back else 1
    pts = np.array([(x + s * 0.52 * (k - 1), y + (0.2 if k % 2 else -0.2)) for k in range(8)])
    c.path(pts, color="muted", width=1.2)
    c.segment(pts[1], pts[1] + [0, 0.95], color="muted", width=1.2)
    for k, p in enumerate(pts):
        c.circle(p, 0.26, fill=tint(CENTRE, 0.2) if k == 1 else "#9CA3AF", color="ink", width=0.5)
    ball(c, pts[1] + [0, 0.95], 0.46, iodine)
    return pts[1]


@figure("o1-08-three-views-exchange", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of the exchange. What you see: a clear liquid in a tube. What the particles do: three chains of eight carbon atoms with a "
            "ball of iodine on the second one, and three separate iodide ions. One ion is dark and moves to a molecule from below, and the "
            "brown iodine of this molecule is about to go up. What the symbols say: R-I and a marked iodide ion give R with the marked "
            "iodine and an iodide ion.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    ch.conserved(LEFT, {"C8H17I": 1, "I-": 1})
    ch.glass.test_tube(see, (5, 1.2), liquid=0, r=1.15, length=8.0)
    see.polygon([(3.95, 5.4), (6.05, 5.4), (6.05, 2.35)] + [(5 + 1.05 * np.cos(t), 2.35 + 1.05 * np.sin(t)) for t in np.linspace(0, -np.pi, 30)],
                fill=tint("#E9C46A", 0.75), color=None)
    see.segment((3.9, 5.4), (6.1, 5.4), color="muted", width=0.8)
    molecule(do, 1.2, 7.9, OUT)
    p = molecule(do, 3.6, 4.5, OUT)
    molecule(do, 5.2, 0.9, OUT)
    ball(do, (1.4, 2.0), 0.46, OUT)
    ball(do, (8.9, 7.0), 0.46, OUT)
    ball(do, p + [0.0, -2.2], 0.46, "ink")
    arrow(do, p + [0.0, -1.65], p + [0.0, -0.45], IN, 1.3)
    arrow(do, p + [0.6, 0.95], p + [1.9, 1.55], OUT, 1.3)
    symbols.label((5, 7.9), r"\mathrm{R{-}I}\;+\;\mathbf{I}^-", pos="center")
    symbols.path([(5, 6.7), (5, 4.7)], width=0.9, arrow="->")
    symbols.label((5, 3.5), r"\mathrm{R}{-}\mathbf{I}\;+\;\mathrm{I^-}", pos="center")
    symbols.text((5, 1.7), "R is the chain")
