"""P7, Chapter 1, fig:mob-conductance-scale. Six liquids on powers of ten."""

import math

from _p7 import STRUT, page
from _p7_01 import acid

from chb.figlib import FULL, MARK, figure

BEST = max(m * 1000 * v * 1e-4 for m, v in acid())
assert round(BEST) == 84
LIQUIDS = (("the purest water", 5.5e-6, None, 1), ("drinking water", 0.02, 0.08, -1), ("vinegar", 0.148, None, 1), ("vinegar with salt", 1.4, None, 2),
           ("sea water", 5.0, None, 1), ("the best acid", BEST, None, 2))
assert BEST / 5.5e-6 > 1e7


@figure("p7-01-conductance-scale", size=(FULL, 2.1), kind="graph",
        alt="A line with powers of ten from a millionth to a hundred siemens per metre. The purest water is at 5.5 millionths, "
            "drinking water between 0.02 and 0.08, vinegar at 0.15, vinegar with salt at 1.4, sea water at 5 and the best "
            "hydrochloric acid at 84.")
def scale(c):
    page(c, FULL, 2.1)
    y, x0, k = 2.75, 0.6, 1.5

    def at(v):
        return x0 + k * (math.log10(v) + 6)

    c.arrow((x0 - 0.3, y), (at(100) + 0.6, y), width=1.0)
    for p in range(-6, 3):
        c.tick((at(10.0**p), y), (0, 1), length=6)
        words = {-6: "0.000001", -5: "", -4: "0.0001", -3: "", -2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}[p]
        if words:
            c.text((at(10.0**p), y - 0.15), STRUT + words, pos="below", gap=0, size="footnotesize")
    c.text((at(1.0e-2), 0.45), STRUT + "conductivity in S/m, each step is a factor of ten")
    for name, v, w, side in LIQUIDS:
        a = at(v)
        if w:
            c.segment((a, y), (at(w), y), color="accent", width=4.5)
            a = (a + at(w)) / 2
        else:
            c.circle((a, y), 0.11, color="accent", width=0.5, fill="accent", layer=MARK)
        end = y + 0.75 if side > 0 else y - 0.95
        end += 0.75 if side == 2 else 0
        c.segment((a, y + (0.18 if side > 0 else -0.18)), (a, end), color="muted", width=0.6)
        place = {"the best acid": a + 0.35, "sea water": a + 0.15, "vinegar with salt": a - 0.1, "the purest water": a + 0.6}.get(name, a)
        c.text((place, end), STRUT + name, pos="above" if side > 0 else "below", gap=1)
