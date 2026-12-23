"""Q1, Chapter 12, fig:huc-problem-graphene-edge. Triangles of one, three and six hexagons."""

from _q1_12 import CARBON, FULL, H, atoms, lines, math, page, ring, solve, sticks

from chb.figlib import figure

ATOMS = {1: (6, 0), 2: (13, 1), 3: (22, 2)}


def triangle(m):
    """Atoms and bonds of a triangle of hexagons with m of them on each side."""
    pts, bonds = [], set()
    for r in range(m):
        for k in range(m - r):
            ids = []
            for a in range(6):
                q = ((2 * k + r) * H + math.cos(math.radians(90 + 60 * a)), 1.5 * r + math.sin(math.radians(90 + 60 * a)))
                j = next((i for i, p in enumerate(pts) if math.dist(p, q) < 1e-6), None)
                if j is None:
                    pts.append(q)
                    j = len(pts) - 1
                ids.append(j)
            bonds |= {tuple(sorted((ids[a], ids[b]))) for a, b in ring(6)}
    return pts, sorted(bonds)


@figure("q1-12-problem-graphene-edge", size=(FULL, 2.6), kind="structure",
        alt="Three frames of hexagons in the shape of triangles: one hexagon with 6 atoms, three hexagons with 13 atoms and six hexagons with 22 atoms. Each atom is a dot.")
def edges(c):
    page(c, FULL, 2.6)
    s = 0.78
    for m, (n, zeros) in ATOMS.items():
        pts, bonds = triangle(m)
        x = solve(n, bonds)[0]
        assert len(pts) == n and int((abs(x) < 1e-9).sum()) == zeros
        x0, y0 = (1.75, 5.65, 10.7)[m - 1] - s * (m - 1) * H, 2.1
        p = [(x0 + s * a, y0 + s * b) for a, b in pts]
        sticks(c, p, bonds, width=1.6)
        atoms(c, p, 0.1, CARBON)
        lines(c, (1.75, 5.65, 10.7)[m - 1], 0.7, f"{n} atoms")
