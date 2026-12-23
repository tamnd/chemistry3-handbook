"""A1, Chapter 9, fig:grv-seeds. The same 72 pairs of ions as twelve small crystals and as two large ones."""

import numpy as np
from _a1_09 import STRUT, W, page, salt

from chb.figlib import FULL, figure

H = 2.45


@figure("a1-09-seeds-or-growth", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two pictures with the same ions. (a) Twelve small crystals with six pairs of ions each. (b) Two large crystals with 36 pairs each.")
def seeds(c):
    page(c, FULL, H)
    a, s, rng = 0.235, W / 2, np.random.default_rng(3)
    for i in (0, 1):
        c.polygon([(i * s + 0.15, 1.0), ((i + 1) * s - 0.15, 1.0), ((i + 1) * s - 0.15, 5.55), (i * s + 0.15, 5.55)], fill="#EFF6FF", color="muted", width=0.8)
    got = [0, 0]
    for i in range(4):
        for j in range(3):
            n = salt(c, 0.6 + 1.56 * i + rng.uniform(-0.16, 0.16), 1.45 + 1.45 * j + rng.uniform(-0.2, 0.25), 4, 3, a, start=(i + j) % 2)
            got[0] += n["Cl"]
            assert n["Cl"] == n["Ag"] == 6
    for x, y in ((s + 0.75, 1.45), (s + 3.75, 3.35)):
        n = salt(c, x, y, 9, 8, a)
        got[1] += n["Cl"]
        assert n["Cl"] == n["Ag"]
    assert got == [72, 72]
    c.text((0.5 * s, 5.9), STRUT + "\\textbf{(a) a crowded solution}")
    c.text((1.5 * s, 5.9), STRUT + "\\textbf{(b) hardly too full}")
    c.text((0.5 * s, 0.45), STRUT + "twelve seeds, 6 pairs for each", color="mutedtext")
    c.text((1.5 * s, 0.45), STRUT + "two seeds, 36 pairs for each", color="mutedtext")
