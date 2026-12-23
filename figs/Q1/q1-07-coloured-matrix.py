"""Q1, Chapter 7, fig:gue-coloured. The matrix of the box with a step for twelve blocks, before and after the turns."""

from _q1_07 import FULL, GREY, INK, SQUARE, math, np, page, solve, step_matrix, text, tint

from chb.figlib import figure

H = 3.05
N = 12
BEFORE = step_matrix(N)
LEVELS = solve(BEFORE)[0]
AFTER = np.diag(LEVELS)
assert round(LEVELS[0], 4) == 1.7659
shade = lambda v: min(1.0, max(0.0, (math.log10(v) + 2) / 4.2))     # from 0.01 to about 150


@figure("q1-07-coloured-matrix", size=(FULL, H), kind="graph",
        alt="Two tables with 12 rows and 12 columns. Left: a dark diagonal, and beside it a chess board of paler and empty squares. Right: only the diagonal is left. Its first square holds 1.7659. A strip shows the shades for "
            "0.01, 0.1, 1, 10 and 100.")
def coloured(c):
    page(c, FULL, H)
    s = 0.445
    for x0, m, name in ((0.5, BEFORE, "before"), (7.55, AFTER, "after the turns")):
        y0 = 1.65
        for i in range(N):
            for j in range(N):
                v = abs(m[i, j])
                p, q = x0 + j * s, y0 + (N - 1 - i) * s
                c.path([(p, q), (p + s, q), (p + s, q + s), (p, q + s)], closed=True, color="light", width=0.3, fill=tint(SQUARE, 0.95 - 0.9 * shade(v)) if v > 1e-9 else "white", layer=1)
        c.path([(x0, y0), (x0 + N * s, y0), (x0 + N * s, y0 + N * s), (x0, y0 + N * s)], closed=True, color=GREY, width=0.7)
        text(c, x0 + N * s / 2, y0 + N * s + 0.28, name, INK)
    text(c, 7.55 + 4 * s, 1.65 + 11.5 * s, "1.7659", INK, "right", gap=0)
    c.arrow((7.55 + 3.9 * s, 1.65 + 11.5 * s), (7.55 + 1.2 * s, 1.65 + 11.5 * s), color=INK, width=0.8)
    for k in range(60):
        v = 10 ** (-2 + k * 4 / 59)
        a = 3.6 + k * 0.105
        c.path([(a, 0.75), (a + 0.105, 0.75), (a + 0.105, 1.05), (a, 1.05)], closed=True, color=None, fill=tint(SQUARE, 0.95 - 0.9 * shade(v)), layer=1)
    for k, t in enumerate(("0.01", "0.1", "1", "10", "100")):
        text(c, 3.6 + k * 6.3 / 4, 0.4, t, INK)
