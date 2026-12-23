"""P3, Chapter 10, fig:mix-problem-strange-pair. Two mixtures and three boxes of molecules for a problem."""

import math

from _p3 import page
from _p3_10 import FIRST, SECOND, ball, pl

from chb.figlib import FULL, figure

H = 3.55
PA, PB = 300, 200


def total(w):
    return lambda x: PA * x * math.exp(w * (1 - x) ** 2) + PB * (1 - x) * math.exp(w * x ** 2)


@figure("p3-10-problem-strange-pair", size=(FULL, H), kind="graph",
        alt="Above, total pressure against composition for two mixtures. The curve of M hangs below the straight line of Raoult and the curve "
            "of N arches above it. Below, three boxes with the same pattern of brown and blue molecules. In box 1 the bars between alike "
            "molecules are thick and the others thin. In box 2 the bars between unlike molecules are thick. In box 3 all bars are "
            "alike.")
def strange_pair(c):
    page(c, FULL, H)
    for k, (name, w) in enumerate((("M", -1.0), ("N", 1.0))):
        x0 = 1.2 + 6.6 * k
        f = pl.Frame(c, (0, 1), (0, 400), box=(x0, 4.9, x0 + 4.9, 8.2))
        f.axes("x", "p", "", "mmHg", xticks=(0, 0.5, 1), yticks=(0, 100, 200, 300, 400), over=0.2)
        c.segment(f(0, PB), f(1, PA), color="muted", width=0.9, dash="dashed")
        f.curve(total(w), color="ink")
        c.text(f(0.5, 60), name)
    grid = ((0, 1, 1, 0), (1, 0, 1, 1), (0, 0, 1, 0))
    for k in range(3):
        x0 = 0.75 + 4.2 * k
        c.rounded_rect(x0, 0.75, x0 + 3.6, 3.75, 0.08, color="ink", width=0.7)
        at = {(i, j): (x0 + 0.45 + 0.9 * i, 1.2 + 1.05 * j) for i in range(4) for j in range(3)}
        for (i, j), p in at.items():
            for q in ((i + 1, j), (i, j + 1)):
                if q in at:
                    like = grid[j][i] == grid[q[1]][q[0]]
                    thick = like if k == 0 else not like if k == 1 else None
                    c.segment(p, at[q], color="ink", width=1.8 if thick is None else 3.2 if thick else 0.6)
        for (i, j), p in at.items():
            c.circle(p, 0.24, fill="white", color="white", width=0.5)
            ball(c, p, FIRST if grid[j][i] else SECOND, 0.23)
        c.text((x0 + 1.8, 0.32), str(k + 1))
