"""Q1, Chapter 12, fig:huc-why-azulene-is-blue. The squares of the two border functions of naphthalene and of azulene."""

from _q1_12 import AZUL, AZUL_XY, FULL, NAPH, NAPH_XY, POTENTIAL, SQUARE, atoms, lines, np, page, put, solve, squares, sticks

from chb.figlib import figure


@figure("q1-12-why-azulene-is-blue", size=(FULL, 3.3), kind="orbital",
        alt="Four maps of discs, whose areas grow with the square of the function. Left, naphthalene: the filled function below and the empty one above have the same discs, large at "
            "C1, C4, C5 and C8. Right, azulene: the filled function has its large discs at C1 and C3 in the ring of five, the empty one at C4, C6 and C8 in the ring of "
            "seven.")
def border(c):
    page(c, FULL, 3.3)
    for bonds, xy, x0, s, name, meet, gap in ((NAPH, NAPH_XY, 4.5, 1.0, "naphthalene", 0.30, 1.236), (AZUL, AZUL_XY, 10.4, 1.08, "azulene", 0.05, 0.878)):
        x, f = solve(10, bonds)
        h, low = f[:, 4] ** 2, f[:, 5] ** 2
        assert round(x[4] - x[5], 3) in (gap, round(gap - 0.001, 3)) and round(2 * float(h @ low), 2) == meet
        if bonds is NAPH:
            assert np.allclose(h, low)
        mid = np.mean(xy, axis=0)
        for y, v, colour in ((6.25, low, POTENTIAL), (2.95, h, SQUARE)):
            pts = put([(a - mid[0], b - mid[1]) for a, b in xy], (x0, y), s)
            sticks(c, pts, bonds, width=1.2)
            squares(c, pts, v, scale=0.92, color=colour)
            atoms(c, pts, 0.05)
        c.arrow((x0 + (2.35 if bonds is NAPH else 2.45), 3.1), (x0 + (2.35 if bonds is NAPH else 2.45), 6.1), color="muted")
        lines(c, x0, 0.8, name)
    lines(c, 0.25, 6.45, "empty", "function", pos="right", color=POTENTIAL)
    lines(c, 0.25, 3.15, "filled", "function", pos="right", color=SQUARE)
