"""B1, Chapter 8, fig:mmk-seats. Twelve enzymes at three amounts of substrate, and the three points on the curve."""

import numpy as np
from _b1 import PROTEIN, page
from _b1_08 import dot, enzyme, grid, guest, law, line, pane, say, scatter
from chb.figlib import FULL, figure

CASES = ((1 / 3, r"$\frac{1}{3}\,K_\mathrm{M}$", 3, 1), (1, r"$K_\mathrm{M}$", 6, 3), (5, r"$5\,K_\mathrm{M}$", 10, 15))
R, W, H, GAP = 0.36, 4.1, 3.15, 0.4


@figure("b1-08-seats-and-queue", size=(FULL, 2.75), kind="particles",
        alt="Three boxes with the same twelve round enzymes, each with one pocket. At a third of K M few sugars swim and 3 pockets are full, at K M 6 are full, at five times K M the box is crowded and "
            "10 are full. Below each box a small curve with a dot at a quarter, a half and five sixths of the height.")
def draw(c):
    page(c, FULL, 2.75)
    rng = np.random.default_rng(12)
    for k, (s, name, full, free) in enumerate(CASES):
        assert abs(12 * law(s) - full) < 1e-9 and free == round(3 * s)
        x, y = 0.16 + k * (W + GAP), 3.6
        pane(c, x, y, W, H)
        spots = grid(12, x + 0.05, y + 0.05, x + W - 0.05, y + H - 0.05, 4, 5, 0.09)
        taken = set(rng.permutation(12)[:full])
        for i, (a, b) in enumerate(spots):
            enzyme(c, a, b, R, float(rng.uniform(0, 360)), "S" if i in taken else None, k=0.45 if i in taken else 0.82)
        for a, b in scatter(free, x + 0.2, y + 0.2, x + W - 0.2, y + H - 0.2, 0.32, 7 + k, [(a, b, R + 0.17) for a, b in spots]):
            guest(c, a, b, R, "S", float(rng.uniform(0, 360)))
        x0, y0, w, h = x + 0.35, 0.85, W - 0.9, 1.75
        c.path([(x0, y0 + h + 0.15), (x0, y0), (x0 + w, y0)], width=1.0)

        def at(p, q, x0=x0, y0=y0, w=w, h=h):
            return x0 + w * p / 6, y0 + h * q
        line(c, at, law, 0, 6, PROTEIN, 1.8, power=1.5)
        c.segment(at(s, 0), at(s, law(s)), color="muted", width=0.8, dash="dashed")
        dot(c, at(s, law(s)), "ink", 0.11)
        say(c, at(s, 0), name, "below")
        say(c, (x + W / 2, y), f"{full} of 12 full", "below", gap=5)
