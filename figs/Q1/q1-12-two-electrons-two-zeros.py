"""Q1, Chapter 12, fig:huc-two-electrons-two-zeros. The two functions at alpha of trimethylenemethane and of the square."""

from _q1_12 import BACK, FULL, STRUT, TMM, TMM_XY, corners, levels, lobes, matrix, np, num, page, put, ring, solve, sticks

from chb.figlib import figure

ROWS = (
    ("three around one", TMM, TMM_XY, 1.05, [(0, 2, -1, -1), (0, 0, 1, -1)], 2),
    ("the square", ring(4), corners(4, 0.75, start=135), 1.05, [(1, 0, -1, 0), (0, 1, 0, -1)], 0),
)


@figure("q1-12-two-electrons-two-zeros", size=(FULL, 3.2), kind="orbital",
        alt="Two rows. In each, the levels with two electrons below and one electron in each of two levels at alpha, and then the two functions at alpha. Above, a branch of four atoms: the first "
            "function has discs at all three outer atoms, the second at two of them. Below, a square: the first function has discs at two opposite corners, the second at the other two.")
def zeros(c):
    page(c, FULL, 3.2)
    for (name, bonds, xy, s, functions, shared), y in zip(ROWS, (6.1, 2.05), strict=True):
        a = matrix(4, bonds)
        f = np.array(functions, float)
        f /= np.linalg.norm(f, axis=1)[:, None]
        assert np.allclose(a @ f.T, 0) and abs(f[0] @ f[1]) < 1e-12 and int((np.abs(f[0] * f[1]) > 1e-9).sum()) == shared
        x = solve(4, bonds)[0]
        c.text((0.3, y + 1.6), STRUT + name, pos="right", gap=0)
        c.segment((0.9, y), (4.3, y), color="muted", width=0.7, dash="dashed", layer=BACK)
        c.label((0.85, y), r"\alpha", pos="left", gap=3)
        levels(c, 2.4, y, 0.62, x, 4, w=0.75, gap=0.18, h=0.42, names=num)
        for k, x0 in enumerate((6.55, 10.6)):
            p = put(xy, (x0, y + (-0.1 if shared else 0)), s)
            sticks(c, p, bonds, width=1.3, color="muted", layer=BACK)
            lobes(c, p, f[k], scale=0.62)
    c.segment((0.3, 4.12), (13.2, 4.12), color="light", width=0.8, layer=BACK)
    for y, words in ((6.1, "two atoms in common"), (2.05, "no atom in common")):
        c.text((8.58, y - 1.55), STRUT + words, size="footnotesize")
