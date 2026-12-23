"""Q1, Chapter 12, fig:huc-check-matrix. One table and three molecules; the middle atom of the branch has the number 3."""

from _q1_12 import H, atoms, card, matrix, page, sticks, table

from chb.figlib import figure

MOLECULES = {
    "A": ([(-1.5 * H, -0.25), (-0.5 * H, 0.25), (0.5 * H, -0.25), (1.5 * H, 0.25)], [(0, 1), (1, 2), (2, 3)]),
    "B": ([(0, 0.95), (-H, -0.55), (0, -0.05), (H, -0.55)], [(0, 2), (1, 2), (2, 3)]),
    "C": ([(-1.0, 0.5), (-1.0, -0.5), (-0.13, 0), (0.87, 0)], [(0, 1), (0, 2), (1, 2), (2, 3)]),
}


@figure("q1-12-check-matrix", size=(5.0, 1.75), kind="drawing",
        alt="Left, a table with four rows and four columns. The third row is 1, 1, 0, 1; in the other rows only the third place is 1. Right, three molecules without "
            "numbers: A, a chain of four atoms; B, one atom with three around it; C, a ring of three with one more atom.")
def check(c):
    page(c, 5.0, 1.75)
    a = matrix(4, MOLECULES["B"][1])
    assert [list(map(int, r)) for r in a] == [[0, 0, 1, 0], [0, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]
    assert all((matrix(4, b).sum(axis=0) != 0).all() and sorted(matrix(4, b).sum(axis=0)) != sorted(a.sum(axis=0)) for k, (_, b) in MOLECULES.items() if k != "B")
    table(c, 0.75, 3.55, a, cell=0.66)
    for i, (name, (xy, bonds)) in enumerate(MOLECULES.items()):
        x = 5.35 + 2.95 * i
        card(c, x - 1.38, 0.35, x + 1.38, 4.1, color="light")
        p = [(x + 0.88 * u, 1.75 + 0.88 * v) for u, v in xy]
        sticks(c, p, bonds, width=1.8)
        atoms(c, p, 0.12)
        c.text((x, 3.65), name, size="large")
