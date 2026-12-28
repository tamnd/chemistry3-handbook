"""B3, Chapter 3, fig:pkg-check-tail. Four invented tails with five, two, no and three plus charges next to a DNA."""

import math

from _b3 import PROTEIN, page, tint
from _b3_01 import helix, panel, words
from _b3_03 import PLUS
from chb.figlib import FULL, figure

TAILS = {"A": "+o+oo+o+o+", "B": "oo+oooo+oo", "C": "oooooooooo", "D": "+ooo+ooo+o"}


@figure("b3-03-check-tail-without-plus", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four panels. In each a tail of ten units hangs from a bead beside a double-stranded DNA with minus signs. Tail A has five plus charges, B has two, C has none and D has three.")
def tails(c):
    page(c, FULL, 2.5)
    for k, (name, units) in enumerate(TAILS.items()):
        x0, y0 = 0.1 + 6.7 * (k % 2), 3.4 - 3.0 * (k // 2)
        panel(c, x0, y0, x0 + 6.55, y0 + 2.85)
        words(c, x0 + 0.35, y0 + 2.45, rf"\textbf{{{name}}}")
        helix(c, x0 + 1.0, y0 + 2.05, 5.2, turns=3.0)
        for j in range(9):
            words(c, x0 + 1.3 + 0.575 * j, y0 + 1.52, "−", colour="#B45309")
        pts = [(x0 + 1.55 + 0.5 * j, y0 + 0.92 + 0.1 * math.sin(1.9 * j)) for j in range(10)]
        c.path([(x0 + 0.95, y0 + 0.6), *pts], color=PROTEIN, width=1.4)
        c.circle((x0 + 0.55, y0 + 0.62), 0.42, fill=tint(PROTEIN, 0.72), color=PROTEIN, width=1.0)
        for p, u in zip(pts, units, strict=True):
            c.circle(p, 0.19, fill=PLUS if u == "+" else "white", color=PROTEIN, width=0.9)
            if u == "+":
                c.segment((p[0] - 0.1, p[1]), (p[0] + 0.1, p[1]), color="white", width=1.3)
                c.segment((p[0], p[1] - 0.1), (p[0], p[1] + 0.1), color="white", width=1.3)
