"""Q1, Chapter 6, fig:spi-near-pairs. How often two electrons without charge are nearer than a tenth of the box."""

from _q1_06 import GREY, INK, NEAR, SQUARE, bar, page, plane, text, tint

from chb.figlib import FILL, figure

W, H = 4.6, 2.35
assert round((NEAR[1][0] + NEAR[2][0]) / 2, 3) == round(NEAR[0][0], 3)


@figure("q1-06-near-pairs", size=(W, H), kind="graph",
        alt="Left the square of the two electrons with a narrow band along the diagonal. Right three bars: 0.200 for the product with names, 0.384 for the plus kind and 0.016 for the minus kind.")
def near(c):
    page(c, W, H)
    x, y, s = 0.85, 1.0, 3.7
    at = plane(c, x, y, s, None)
    band = [(0, 0), (0.1, 0), (1, 0.9), (1, 1), (0.9, 1), (0, 0.1)]
    c.path([at(p) for p in band], closed=True, color=None, fill=tint(SQUARE, 0.6), layer=FILL)
    text(c, *at((0.36, 0.86)), "nearer than", INK)
    text(c, *at((0.36, 0.75)), "a tenth", INK)
    c.segment(at((0.42, 0.69)), at((0.51, 0.53)), color=INK, width=0.6)
    x0, y0, k = 6.6, 1.0, 9.6
    c.segment((x0 - 0.75, y0), (x0 + 4.35, y0), color=INK, width=0.8)
    for i, (n, w, col, d) in enumerate(zip(NEAR, ("with names", "plus kind", "minus kind"), (GREY, SQUARE, SQUARE), ("dotted", "dashed", "solid"))):
        bar(c, x0 + 1.8 * i, y0, 1.0, k * n[0], col, 0.6, d)
        text(c, x0 + 1.8 * i, y0 + k * n[0], f"{n[0]:.3f}", INK, "above", gap=3)
        text(c, x0 + 1.8 * i, y0, w, INK, "below", gap=4)
