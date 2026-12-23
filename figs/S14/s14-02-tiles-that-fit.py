"""S14, Chapter 2, fig:giv-tiles-that-fit. Aluminium with three teeth, oxide with two gaps."""

from _s14_02 import MARK, STRUT, page, tile

from chb.figlib import FULL, figure

U, T, H = 0.92, 0.36, 0.95


@figure("s14-02-tiles-that-fit", size=(FULL, 1.45), kind="drawing",
        alt="Left: one aluminium tile with three teeth over one oxide tile with two gaps, and one tooth is left over. Right: two aluminium tiles with six teeth fit into three oxide tiles with six gaps.")
def tiles_that_fit(c):
    page(c, FULL, 1.45)
    y = 1.95
    for x, m, n in ((0.9, 1, 1), (6.6, 2, 3)):
        for k in range(m):
            tile(c, x + 3 * U * k, y, True, 3, u=U, high=H, tooth=T, name="Al^{3+}")
        for k in range(n):
            tile(c, x + 2 * U * k, y - H - 0.03, False, 2, u=U, high=H, tooth=T, name="O^{2-}")
    c.circle((0.9 + 2.5 * U, y - T / 2), 0.36, color="#B45309", width=1.4)
    c.text((0.9 + 1.5 * U, 0.4), STRUT + "one tooth is left over", color=MARK)
    c.text((6.6 + 3 * U, 0.4), STRUT + "six teeth in six gaps", color=MARK)
