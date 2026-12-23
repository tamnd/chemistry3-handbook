"""Q1, Chapter 12, fig:huc-rings-three-to-eight. The levels of the rings with 3 to 8 atoms, one electron for each atom."""

from _q1_12 import FULL, levels, lines, math, np, num, page, ring, solve

from chb.figlib import figure


@figure("q1-12-rings-three-to-eight", size=(FULL, 3.0), kind="energy-profile",
        alt="Six columns of levels for the rings with 3 to 8 atoms. In each the lowest level stands by itself at alpha plus 2 beta. Above it come pairs of equal "
            "levels: at minus 1 for three atoms, at 0 for four, at 0.618 and minus 1.618 for five, at 1 and minus 1 for six, at 1.247, minus 0.445 and minus "
            "1.802 for seven, at 1.414, 0 and minus 1.414 for eight. Rings of 4, 6 and 8 have one level at minus 2.")
def rings(c):
    page(c, FULL, 3.0)
    y0, s = 4.35, 1.45
    for v, name in ((2, r"\alpha + 2\beta"), (0, r"\alpha"), (-2, r"\alpha - 2\beta")):
        c.segment((1.7, y0 - s * v), (13.3, y0 - s * v), color="muted", width=0.6, dash="dashed")
        c.label((1.65, y0 - s * v), name, pos="left", gap=3)
    for n in range(3, 9):
        x, _ = solve(n, ring(n))
        assert np.allclose(sorted(x), sorted(2 * math.cos(2 * math.pi * j / n) for j in range(n)))
        a = 2.5 + 1.92 * (n - 3)
        levels(c, a, y0, s, x, n, w=0.46, gap=0.1, h=0.4, names=lambda v: num(v) if abs(abs(v) - 2) > 1e-6 and abs(v) > 1e-6 else "")
        c.label((a, 0.85), str(n), pos="center")
    lines(c, 7.3, 0.35, "number of atoms in the ring")
