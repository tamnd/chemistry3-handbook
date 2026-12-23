"""A1, Chapter 9, fig:grv-silver-step. The flask at 0, 12.5, 25 and 30 mL: the solid grows evenly, the chloride in the water runs out."""

import math

import numpy as np
from _a1_09 import ANALYTE, STRUT, TITRANT, W, glass, ion, page, salt, silver_curve

from chb.figlib import FULL, figure

H = 3.0
IONS, V0, C0, CAG = 20, 50.0, 0.0500, 0.1000
MOMENTS = (0.0, 12.5, 25.0, 30.0)
ROWS = []
for ml in MOMENTS:
    solid = min(ml * CAG, V0 * C0) * 143.32
    left, over = max(0, round(IONS * (1 - ml / 25))), max(0, round(IONS * (ml / 25 - 1)))
    pcl = -math.log10(C0) if ml == 0 else 9.745 - silver_curve(ml, V0, CAG, {"Cl": C0})
    ROWS.append((ml, left, IONS - left, over, round(solid), pcl))
assert [r[1:4] for r in ROWS] == [(20, 0, 0), (10, 10, 0), (0, 20, 0), (0, 20, 4)]
assert [r[4] for r in ROWS] == [0, 179, 358, 358] and [round(r[5], 2) for r in ROWS] == [1.30, 1.70, 4.87, 7.54]


@figure("a1-09-silver-step", size=(FULL, H), aspect="auto", kind="particles",
        alt="Four glasses. At 0 mL: 20 chloride ions in the water, no solid. At 12.5 mL: 10 chloride ions in the water, 10 pairs in the solid. At 25.0 mL: 20 pairs in the solid, no free ion drawn. At 30.0 mL: the "
            "solid is the same, and 4 silver ions swim. Under the glasses: solid 0, 179, 358, 358 milligrams, and pCl 1.30, 1.70, 4.87, 7.54.")
def moments(c):
    page(c, FULL, H)
    s, rng, a = (W - 1.3) / 4, np.random.default_rng(5), 0.3
    for i, (ml, left, pairs, over, solid, pcl) in enumerate(ROWS):
        x = 1.3 + (i + 0.5) * s
        level = 0.55 * (V0 + ml) / V0
        top = glass(c, x, 1.95, 2.7, 4.2, level)
        n = {0: 0, 10: 5, 20: 5}[pairs]
        if pairs:
            rows = 2 * pairs // n
            got = salt(c, x - 2 * a if rows == 4 else x - 3.5 * a, 2.17, *((5, 4) if rows == 4 else (8, 5)), a)
            assert got["Cl"] == got["Ag"] == pairs
            wide, high = (0.85, 1.45) if rows == 4 else (1.3, 1.75)
        placed = []
        for _ in range(40000 if left + over else 0):
            u, v = rng.uniform(x - 1.15, x + 1.15), rng.uniform(2.15, top - 0.2)
            if (not pairs or abs(u - x) > wide or v > 1.95 + high) and all(math.hypot(u - p, v - q) > 0.4 for p, q in placed):
                placed.append((u, v))
                ion(c, u, v, "-" if left else "+", ANALYTE if left else TITRANT, 0.14 if left else 0.11)
            if len(placed) >= left + over:
                break
        assert len(placed) == left + over
        c.text((x, 7.2), STRUT + f"\\textbf{{{ml:.1f} mL}}")
        c.text((x, 6.72), STRUT + (f"{left} left" if left else f"{over} of silver too much" if over else "0 left"), color="mutedtext")
        c.text((x, 1.3), STRUT + f"{solid} mg")
        c.text((x, 0.65), STRUT + f"{pcl:.2f}")
    c.text((0.1, 1.3), STRUT + "solid", pos="right", color="mutedtext")
    c.text((0.1, 0.65), STRUT + "pCl", pos="right", color="mutedtext")
