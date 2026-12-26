"""B1, Chapter 8, fig:mmk-speed-limit. Six enzymes, K_M to the right and k_cat upwards, with the ceiling at 10^9 L/(mol s)."""

import math

from _b1 import PROTEIN, page
from _b1_08 import dot, say
from chb.figlib import FULL, figure

ROWS = (("chymotrypsin", 1.5e-2, 0.14, "right"), ("pepsin", 3.0e-4, 0.50, "left"), ("loads tRNA", 9.0e-4, 7.6, "left"), ("ribonuclease", 7.9e-3, 7.9e2, "right"),
        ("carbonic anhydrase", 2.6e-2, 4.0e5, "above"), ("fumarase", 5.0e-6, 8.0e2, "right"))                   # mol/L, 1/s: wikipediamichaelismenten2026
X, Y = (-7, 0), (-2, 7)
CEILING = 9


@figure("b1-08-speed-limit", size=(FULL, 3.4), kind="graph",
        alt="A graph with powers of ten on both axes. Six dots: chymotrypsin below right, pepsin and an enzyme that loads tRNA in the lower middle, ribonuclease higher, carbonic anhydrase at the top right and fumarase "
            "far to the left. The corner above left is shaded, and fumarase is the dot nearest to it.")
def draw(c):
    page(c, FULL, 3.4)
    x0, y0, w, h = 1.35, 1.35, 11.4, 6.5

    def at(a, b):
        return x0 + w * (a - X[0]) / (X[1] - X[0]), y0 + h * (b - Y[0]) / (Y[1] - Y[0])
    c.polygon([at(-7, 2), at(-2, 7), at(-7, 7)], fill="#E5E7EB", color=None)
    for e in range(X[0], X[1] + 1):
        if e > X[0]:
            c.segment(at(e, Y[0]), at(e, Y[1]), color="light", width=0.6)
        c.text(at(e, Y[0]), {0: "1", 1: "10"}.get(e) or rf"$10^{{{e}}}$", pos="below", gap=4)
    for e in range(Y[0], Y[1] + 1):
        if e > Y[0]:
            c.segment(at(X[0], e), at(X[1], e), color="light", width=0.6)
        c.text(at(X[0], e), {0: "1", 1: "10"}.get(e) or rf"$10^{{{e}}}$", pos="left", gap=4)
    c.path([(x0, y0 + h), (x0, y0), (x0 + w, y0)], width=1.0)
    for e, a, b in ((9, -7, -2), (6, -7, 0), (3, -5, 0)):
        c.segment(at(a, a + e), at(b, b + e), color="ink" if e == 9 else "muted", width=1.6 if e == 9 else 0.9, dash="solid" if e == 9 else "dashed")
    say(c, at(-6.85, 6.35), r"above $10^9$ L/(mol s): more acts than meetings", "right", gap=0)
    say(c, at(-5.75, -0.25), r"$10^6$ L/(mol s)", colour="mutedtext", gap=2)
    say(c, at(-4.12, -1.5), r"$10^3$ L/(mol s)", colour="mutedtext", gap=2)
    for name, km, kcat, side in ROWS:
        assert kcat / km < 10 ** CEILING
        p = at(math.log10(km), math.log10(kcat))
        dot(c, p, PROTEIN, 0.13)
        say(c, p, name, side, gap=6)
    c.text((x0 + w / 2, 0.45), r"\strut $K_\mathrm{M}$ in mol/L", color="mutedtext")
    c.text((x0, y0 + h + 0.35), r"\strut $k_\mathrm{cat}$ in 1/s", pos="right", color="mutedtext", gap=0)
