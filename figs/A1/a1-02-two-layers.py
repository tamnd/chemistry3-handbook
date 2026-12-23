"""A1, Chapter 2, fig:sep-two-layers. A dye between water and oil: each fresh portion of oil takes three quarters of what the water holds."""

import numpy as np
from _a1 import INDICATOR
from _a1_02 import STRUT, W, box, go, lines, page

from chb.figlib import FULL, figure

H = 2.6
N, F = 64, 1 / 4
STEPS = [N, N // 4, N // 16, N // 64]
assert STEPS == [64, 16, 4, 1] and round(100 * F ** 3, 1) == 1.6
OIL = "#F6E7A8"


def spots(c, n, x0, y0, x1, y1, seed):
    rng, out = np.random.default_rng(seed), []
    d = min(0.2, 0.85 * ((x1 - x0) * (y1 - y0) / max(n, 1)) ** 0.5)
    while len(out) < n:
        x, y = rng.uniform(x0 + 0.1, x1 - 0.1), rng.uniform(y0 + 0.1, y1 - 0.1)
        if all((x - a) ** 2 + (y - b) ** 2 > d * d for a, b in out):
            out.append((x, y))
            c.circle((x, y), 0.065, n=14, fill=INDICATOR, color=None)


@figure("a1-02-two-layers", size=(FULL, H), aspect="auto", kind="particles",
        alt="Four tubes. In the first one there is only water with 64 dots of a dye. In the others a layer of fresh oil floats on the water and holds most of the dots: 48, then 12, then 3. "
            "In the water 16, 4 and 1 dots are left.")
def layers(c):
    page(c, FULL, H)
    s = W / 4
    for i, n in enumerate(STEPS):
        x = (i + 0.5) * s
        a, b, lo, mid, top = x - 0.95, x + 0.95, 1.35, 3.35, 5.3
        box(c, a, lo, b, mid, fill="#DCEBFA", color=None)
        spots(c, n, a, lo, b, mid, 20 + i)
        if i:
            box(c, a, mid, b, top, fill=OIL, color=None)
            c.segment((a, mid), (b, mid), color="#9A7B2E", width=1.0)
            spots(c, STEPS[i - 1] - n, a, mid, b, top, 30 + i)
            c.text((x, 5.95), STRUT + ("first", "second", "third")[i - 1] + " portion of oil", color="mutedtext")
            go(c, (x - s + 1.1, 3.35), (x - 1.1, 3.35), width=1.2)
        c.path([(a, top + 0.25), (a, lo), (b, lo), (b, top + 0.25)], color="#4B5563", width=1.4)
        lines(c, x, 0.65, ("water keeps", f"\\textbf{{{n} of 64}}"), color=INDICATOR)
