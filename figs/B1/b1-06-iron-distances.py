"""B1, Chapter 6, fig:hbn-iron-distances. The four irons in both shapes, seen along the axis of the molecule (2DN2, 2DN1)."""

import math

from _b1 import page
from _b1_06 import ALPHA, BETA, words
from _b1_06_space import iron_gap, shape
from chb.figlib import FULL, figure

H = 2.75
K = 0.118                       # cm for 1 Å
LINES = (("A", "C"), ("B", "D"), ("A", "B"), ("C", "D"), ("A", "D"), ("B", "C"))


@figure("b1-06-iron-distances", size=(FULL, H), kind="molecule-3d",
        alt="Two drawings of four irons at the corners of a skew four-sided figure with its diagonals. Left, without oxygen: beta to beta 39.5 angstrom, alpha to alpha 34.1, inside the pairs 36.4 and 36.3, between them 24.3 and 24.2. Right, with oxygen: beta to beta 34.9, alpha to alpha 34.1, inside the pairs 34.8, between them 25.5.")
def f(c):
    page(c, FULL, H)
    for k, (which, name) in enumerate((("T", "without oxygen"), ("R", "with oxygen"))):
        h = shape(which)["haems"]
        x, y = 3.35 + 6.75 * k, 3.75
        mid = sum(h[ch][0] for ch in "ABCD") / 4
        at = {ch: (x + K * (h[ch][0] - mid)[0], y + K * (h[ch][0] - mid)[1]) for ch in "ABCD"}
        for a, b in LINES:
            strong = a + b == "BD"
            inside = a + b in ("AB", "CD")
            c.segment(at[a], at[b], color="#BE123C" if strong else ("muted" if a + b == "AC" else "ink"), width=2.0 if strong else 1.0, dash="solid" if inside or strong or a + b == "AC" else "dashed")
        for a, b in LINES:
            p, q = at[a], at[b]
            t = 0.3 if a + b == "BD" else (0.28 if a + b == "AC" else 0.5)
            c.text((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), f"{iron_gap(which, a, b):.1f}", color="#BE123C" if a + b == "BD" else "ink", halo=True)
        for ch in "ABCD":
            colour = ALPHA if ch in "AC" else BETA
            c.circle(at[ch], 0.27, fill=colour, color="white", width=0.8)
            c.label(at[ch], r"\alpha" if ch in "AC" else r"\beta", pos="center", color="white")
        words(c, (x, 0.35), name, "center", "ink")
    assert math.isclose(iron_gap("T", "B", "D"), 39.5, abs_tol=0.05)
