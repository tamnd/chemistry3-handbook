"""Q1, Chapter 12, fig:huc-problem-fullerene. The ball with 60 corners, seen from one side, with its two kinds of bonds."""

from itertools import product

from _q1_12 import BACK, GREY, MAIN, POTENTIAL, STRUT, math, np, page, solve

from chb.figlib import figure


def ball():
    """The corners of the truncated icosahedron, edge 2, and its 90 edges."""
    g = (1 + math.sqrt(5)) / 2
    pts = set()
    for base in ((0, 1, 3 * g), (1, 2 + g, 2 * g), (g, 2, 2 * g + 1)):
        for signs in product((1, -1), repeat=3):
            p = [a * b for a, b in zip(base, signs, strict=True)]
            for k in range(3):
                pts.add(tuple(round(v, 9) + 0.0 for v in (p[k], p[(k + 1) % 3], p[(k + 2) % 3])))
    pts = np.array(sorted(pts))
    d = np.linalg.norm(pts[:, None] - pts[None], axis=2)
    return pts, [(i, j) for i in range(len(pts)) for j in range(i) if abs(d[i, j] - 2) < 1e-6]


@figure("q1-12-problem-fullerene", size=(4.8, 2.75), kind="molecule-3d",
        alt="The ball of 60 carbon atoms with its front half in strong lines and its back half in pale ones. Thirty bonds between two hexagons are dark green and thicker; the sixty bonds at the "
            "pentagons are grey.")
def fullerene(c):
    page(c, 4.8, 2.75)
    pts, bonds = ball()
    assert len(pts) == 60 and len(bonds) == 90
    x = solve(60, bonds)[0]
    assert np.allclose(x[[0, 1, 4, 9, 12, 16, 25, 30, 33]], (3, 2.757, 2.303, 1.820, 1.562, 1, 0.618, -0.139, -0.382), atol=0.001)
    near = [{j for b in bonds for j in b if i in b and j != i} for i in range(60)]

    def five(i, j):
        """True if the bond lies in a ring of five: a path of four steps from i to j without this bond."""
        for a, b in product(near[i] - {j}, near[j] - {i}):
            if near[a] & near[b] - {i, j}:
                return True
        return False

    kinds = [five(i, j) for i, j in bonds]
    assert sum(kinds) == 60
    t, u = math.radians(24), math.radians(17)
    turn = np.array([[1, 0, 0], [0, math.cos(u), -math.sin(u)], [0, math.sin(u), math.cos(u)]]) @ np.array([[math.cos(t), 0, math.sin(t)], [0, 1, 0], [-math.sin(t), 0, math.cos(t)]])
    q = pts @ turn.T
    s, at = 0.6, np.array([4.0, 3.5])
    for (i, j), pent in zip(bonds, kinds, strict=True):
        front = q[i, 2] + q[j, 2] > 0
        a, b = (at + s * q[k, :2] * (1 + 0.012 * q[k, 2]) for k in (i, j))
        colour = GREY if pent else POTENTIAL
        c.segment(tuple(a), tuple(b), color=colour if front else "light", width=(1.5 if pent else 2.6) if front else 0.8, layer=MAIN if front else BACK)
    c.segment((8.3, 4.6), (9.0, 4.6), color=POTENTIAL, width=2.6)
    c.text((9.1, 4.6), STRUT + "two hexagons", pos="right", gap=0, size="footnotesize")
    c.segment((8.3, 3.9), (9.0, 3.9), color=GREY, width=1.5)
    c.text((9.1, 3.9), STRUT + "a pentagon", pos="right", gap=0, size="footnotesize")
