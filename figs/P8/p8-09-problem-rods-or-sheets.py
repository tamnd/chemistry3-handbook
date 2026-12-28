"""P8, Chapter 9: distance against share for two jellies, on scales of factors."""

from _p8_09 import EDGE, FULL, HEAD, MARK, dot, figure, math, page, plot, says, words

SHARE = (0.60, 0.48, 0.30, 0.20)
M, N = (5.0, 5.6, 7.1, 8.7), (5.0, 6.3, 9.9, 15.1)
assert all(abs(d - 5.0 * math.sqrt(0.6 / f)) < 0.06 for f, d in zip(SHARE, M, strict=True))
assert all(abs(d - 3.0 / f) < 0.11 for f, d in zip(SHARE, N, strict=True))


@figure("p8-09-problem-rods-or-sheets", size=(0.95 * FULL, 2.9), kind="graph",
        alt="The distance in nanometres against the share of the volume, both with equal steps for equal factors. Jelly M as squares: 5.0 at 0.60, 5.6 at "
            "0.48, 7.1 at 0.30, 8.7 at 0.20. Jelly N as rings: 5.0, 6.3, 9.9 and 15.1 at the same shares. At 0.60 both lie at one place.")
def spacing(c):
    page(c, 0.95 * FULL, 2.9)
    at = plot(c, (1.3, 1.45, 12.3, 6.6), (0.17, 0.7), (4, 20), (0.2, 0.3, 0.4, 0.5, 0.6), (4, 5, 6, 8, 10, 15, 20), "share of the volume", "distance, nm", grid=True,
              logx=True, logy=True)
    for f, d in zip(SHARE, M, strict=True):
        x, y = at(f, d)
        r = 0.13 if f < 0.6 else 0.19
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, color=HEAD, width=1.6, layer=MARK)
    for f, d in zip(SHARE, N, strict=True):
        dot(c, at(f, d), "invented", EDGE, r=3.2)
    x, y = at(0.20, 8.7)
    words(c, x + 0.35, y - 0.05, "M, squares", pos="right", colour=HEAD)
    x, y = at(0.20, 15.1)
    words(c, x + 0.35, y + 0.05, "N, rings", pos="right", colour=EDGE)
    says(c, 12.7, 0.25, "invented points")
