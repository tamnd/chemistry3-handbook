"""F3, Chapter 10, fig:odd-lab-same-size. An old and a new cent: one size, and a fifth fewer atoms in the new one."""

import math

from _f3_10 import FAR, READ, near, tint

from chb.figlib import WIDE, figure

OLD_ATOMS, NEW_ATOMS = 3.11 / 63.55 * 6.022e23, 2.50 / 65.38 * 6.022e23


@figure("f3-10-lab-same-size", size=(WIDE, 2.1), kind="particles",
        alt="Two coins of the same size, 3.11 grams and 2.50 grams. Beside each, a square of the same size with a part of its atoms, enlarged: the "
            "old one has nine rows of nine copper atoms, the new one eight rows of eight zinc atoms.")
def same_size(c):
    assert near(OLD_ATOMS / 1e22, 2.95, 2) and near(NEW_ATOMS / 1e22, 2.30, 2) and abs(NEW_ATOMS / OLD_ATOMS - 64 / 81) < 0.015
    for k, (words, metal, n, colour) in enumerate((("up to 1982: 3.11 g", "copper", 9, FAR), ("since then: 2.50 g", "zinc", 8, READ))):
        x = 6.0 * k
        c.polygon([(x + 0.85 * math.cos(a * math.pi / 40), 1.35 + 0.85 * math.sin(a * math.pi / 40)) for a in range(80)],
                  fill=tint(FAR, 0.45), color=FAR, width=0.9)
        c.label((x, 1.35), "1", pos="center")
        side, x0 = 2.7, x + 1.5
        c.polygon([(x0, 0), (x0 + side, 0), (x0 + side, side), (x0, side)], fill="#FFFFFF", color="muted", width=0.7)
        step = side / n
        for i in range(n):
            for j in range(n):
                c.point((x0 + step * (i + 0.5), step * (j + 0.5)), color=colour, r=2.7)
        c.text((x + 1.7, 3.15), words, pos="center", gap=0)
        c.text((x0 + side / 2, -0.4), metal, pos="center", color=colour, gap=0)
