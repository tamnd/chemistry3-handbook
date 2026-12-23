"""P3, Chapter 7, fig:pot-sugar-dissolves. A crystal of sugar in water, at the start and when the water is full."""

from _p3 import page
from _p3_07 import GIBBS, MATTER, SUGAR, cup, fluid, shelf, tint, words

from chb.figlib import FULL, MARK, figure
from chb.figlib import particles as pt

COLOURS = "real"
# crystal rows, molecules in the water, arrows out and in, level of the solution under the crystal
CASES = ((24, 4, 4, 1, -1.0, "at the start"), (16, 12, 3, 3, 0.0, "at the end: full"))
assert len({a + b for a, b, *_ in CASES}) == 1                # no molecule is lost


@figure("p3-07-sugar-dissolves", size=(FULL, 2.9), kind="particles",
        alt="Two glasses with a sugar crystal at the bottom, and the levels of the chemical potential beside each. At the start "
            "the crystal has 24 molecules and the water 4, four arrows leave the crystal and one comes back, and the level of "
            "the solution is lower. At the end 16 and 12, three arrows leave and three come back, and the levels are equal.")
def sugar(c):
    page(c, FULL, 2.9)
    r = 0.17
    for k, (solid, free, out, back, low, name) in enumerate(CASES):
        x = 0.35 + 6.85 * k
        fluid(c, x, 0.85, x + 3.6, 5.9)
        cup(c, x, 0.85, x + 3.6, 6.7)
        for i in range(solid):
            row, col = divmod(i, 8)
            p = (x + 1.8 + (col - 3.5) * 2 * r, 0.85 + r + row * 2 * r)
            c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)],
                      fill=tint(SUGAR, 0.35), color=SUGAR, width=0.6, layer=MARK)
        for p in pt.scatter([[(r * 1.3, 0.0, 0.0)]] * free, (x + 0.15, 3.35, x + 3.45, 5.75), seed=11 + k, gap=0.12):
            c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)],
                      fill=tint(SUGAR, 0.35), color=SUGAR, width=0.6, layer=MARK)
        top = 0.85 + (solid // 8) * 2 * r
        for j in range(out + back):
            xx = x + 1.8 + (j - (out + back - 1) / 2) * 0.42
            a, b = (top + 0.12, top + 0.85), (top + 0.85, top + 0.12)
            y0, y1 = a if j < out else b
            c.arrow((xx, y0), (xx, y1), color=MATTER, width=1.3)
        words(c, (x + 1.8, 0.4), name)
        z = 4.4
        shelf(c, x + 3.95, x + 4.95, z, "crystal", side="above")
        shelf(c, x + 5.15, x + 6.15, z + low, "water", side="below")
        c.arrow((x + 3.85, 2.2), (x + 3.85, 5.6), color=GIBBS, width=0.8)
        c.text((x + 3.85, 5.6), "$\\mu$ of sugar", pos="above right", color=GIBBS, gap=1)
