"""F7, Chapter 11, fig:oct-four-ninths. The strengths for four and for six ligands on one ruler."""

from _f7_11 import FOUR, SIX, MIRROR, TURN, balls, cube, edges, page, paint, shelf, small_row, sticks, strength

from chb.figlib import FULL, figure


@figure("f7-11-four-ninths", size=(FULL, 3.0), kind="drawing",
        alt="A ruler for the strength from 0 to 3. For six ligands three orbitals t2g stand at 0 and two orbitals eg at 3. For four ligands in a tetrahedron two orbitals e stand at 0 and three orbitals t2 at four thirds. The two gaps are 3 and four thirds.")
def ruler(c):
    page(c, FULL, 3.0)
    low, unit = 0.9, 1.9

    def y(s):
        return low + unit * s

    c.segment((1.1, y(0)), (1.1, y(3.15)), width=1.0)
    for s in range(4):
        c.segment((1.0, y(s)), (1.1, y(s)), width=1.0)
        c.text((0.7, y(s)), str(s), size="small")
        c.segment((1.1, y(s)), (13.2, y(s)), color="#E2E8F0", width=0.7)
    c.text((1.25, 7.25), "strength", size="small", pos="right", gap=0)
    six, four = strength("z2", SIX), strength("xy", FOUR)
    for x, big, small, lines, gap in ((4.0, "Eg", "T2g", (2, 3), six), (9.4, "T2", "E", (3, 2), four)):
        for r, n, s in ((big, lines[0], gap), (small, lines[1], 0)):
            color = MIRROR if r[0] == "E" else TURN
            shelf(c, x + (0 if n == 3 else 0.35), y(s), 2.1 if n == 3 else 1.4, many=n, gap=0.14, color=color, width=2.6)
            c.label((x + 2.25, y(s) + 0.28), small_row(r), pos="right", gap=0, size="small", color=color)
        c.arrow((x + 1.05, y(0) + 0.08), (x + 1.05, y(gap) - 0.08), width=1.2, both=True)
        c.label((x + 1.25, y(gap / 2)), "3" if gap > 2 else r"\tfrac43", pos="right", gap=0)
    paint(edges(c, (28, 20, 0.62, (2.5, 3.9))) + sticks(c, (28, 20, 0.62, (2.5, 3.9))) + balls(c, (28, 20, 0.62, (2.5, 3.9)), r=0.17))
    v = (28, 20, 0.85, (8.1, 4.4))
    paint(cube(c, v, 0.577, color="#CBD5E1") + sticks(c, v, FOUR) + balls(c, v, FOUR, r=0.13))
