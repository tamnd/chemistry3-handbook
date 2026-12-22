"""F1, Chapter 7, fig:req-slip-table. One simulated game of the paper slips, slip by slip, after 0 to 7 rounds."""

import random

from _f1_07 import A, B, C
from _f1_07_slips import game, in_b

from chb.figlib import FULL, figure, tint

RUN = game(random.Random(1905))
STEP, SIDE = 0.5, 0.4


@figure("f1-07-slip-table", size=(FULL, 3.55), kind="particles",
        alt="Eight squares with 64 small fields each, for the rounds 0 to 7. In the first all fields have the colour of A. From square to square more of them have the colour of B and then of C. "
            "The number in B is written below each square; it rises first and falls later.")
def slip_table(c):
    for n in range(8):
        x0, y0 = 5.3 * (n % 4), -6.2 * (n // 4)
        for i, p in enumerate(RUN[n]):
            x, y = x0 + STEP * (i % 8), y0 - STEP * (i // 8)
            c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y - SIDE), (x, y - SIDE)], fill=("white", B, tint(C, 0.6))[p], color=(A, B, C)[p], width=0.9)
        c.text((x0 + 1.95, y0 + 0.4), f"round {n}", pos="center", size="small")
        a, b = RUN[n].count(0), RUN[n].count(1)
        c.text((x0 + 1.95, y0 - 4.4), f"A {a}, B {b}, C {64 - a - b}", pos="center", size="small")
    for i, (name, fill, edge) in enumerate((("in A", "white", A), ("in B", B, B), ("in C", tint(C, 0.6), C))):
        x = 5.4 + 3.6 * i
        c.polygon([(x, -11.6), (x + SIDE, -11.6), (x + SIDE, -12.0), (x, -12.0)], fill=fill, color=edge, width=0.9)
        c.text((x + 0.65, -11.8), name, pos="right", gap=0, size="small")
    c.view(-0.2, 20.1, -12.3, 0.9)


if __name__ == "__main__":
    print(in_b(RUN))
