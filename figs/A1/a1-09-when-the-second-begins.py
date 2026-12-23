"""A1, Chapter 9, fig:grv-second-begins. Iodide falls first; the first silver chloride comes when the iodide is gone."""

import math

import numpy as np
from _a1_09 import AG, CL, GUEST, STRUT, W, ball, box, page, salt

from chb.figlib import FULL, figure

H = 2.7
IODIDE, CHLORIDE = 15, 12


@figure("a1-09-when-the-second-begins", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two pictures of the same water. First: a crystal of silver iodide with 12 pairs, 3 iodide ions and 12 chloride ions in the water. Then: the crystal has 15 pairs, no iodide ion is in the water, and next to it "
            "stands a tiny crystal of silver chloride with 2 pairs; 10 chloride ions swim.")
def second(c):
    page(c, FULL, H)
    s, a, rng = W / 2, 0.33, np.random.default_rng(11)
    for i in (0, 1):
        box(c, i * s + 0.15, 1.45, (i + 1) * s - 0.15, 6.0, fill="#EFF6FF")
        x0, y0 = i * s + 0.75, 2.0
        got = salt(c, x0, y0, 6, 4 + i, a, anion="I")
        assert got["I"] == got["Ag"] == 12 + 3 * i
        if i:
            small = salt(c, i * s + 4.4, 2.2, 2, 2, a)
            assert small["Cl"] == small["Ag"] == 2
        free = [("I", IODIDE - got["I"]), ("Cl", CHLORIDE - (2 if i else 0))]
        placed = []
        for kind, n in free:
            for _ in range(n):
                for _ in range(5000):
                    x, y = rng.uniform(i * s + 0.45, (i + 1) * s - 0.45), rng.uniform(1.7, 5.75)
                    if (x > x0 + 6 * a + 0.1 or y > y0 + (4 + i) * a + 0.1) and (not i or not (i * s + 3.95 < x < i * s + 5.15 and y < 3.0)) and all(math.hypot(x - p, y - q) > 0.5 for p, q in placed):
                        placed.append((x, y))
                        ball(c, x, y, kind, a)
                        break
        assert len(placed) == sum(n for _, n in free)
    c.text((0.5 * s, 6.45), STRUT + "\\textbf{iodide still falls}")
    c.text((1.5 * s, 6.45), STRUT + "\\textbf{the first silver chloride}")
    c.text((0.5 * s, 1.05), STRUT + "3 iodide ions in the water", color="mutedtext")
    c.text((1.5 * s, 1.05), STRUT + "no iodide ion in the water", color="mutedtext")
    for x, kind, t, colour in ((2.6, "I", "iodide", GUEST), (5.9, "Cl", "chloride", CL), (9.5, "Ag", "silver", AG)):
        ball(c, x, 0.35, kind, a)
        c.text((x + 0.3, 0.35), STRUT + t, pos="right", color=colour)
