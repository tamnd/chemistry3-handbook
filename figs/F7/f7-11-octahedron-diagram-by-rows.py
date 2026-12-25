"""F7, Chapter 11, fig:oct-diagram. The levels of a metal with six ligands. Lines go only between equal rows, and the heights are a sketch."""

from _f7_11 import GREEN, MIRROR, TURN, VIOLET, page, shelf, small_row, tie

from chb.figlib import FULL, figure

INK = {"A1g": GREEN, "T1u": VIOLET, "Eg": MIRROR, "T2g": TURN}
MANY = {"A1g": 1, "T1u": 3, "Eg": 2, "T2g": 3}
METAL = (("A1g", 5.95, "s"), ("T1u", 7.0, "p"))
SIDE = (("T1u", 2.15), ("Eg", 2.5), ("A1g", 1.8))
LOW = {"A1g": 0.5, "T1u": 1.12, "Eg": 1.72}
HIGH = {"T2g": 4.35, "Eg": 5.3, "A1g": 7.25, "T1u": 7.95}


@figure("f7-11-octahedron-diagram-by-rows", size=(FULL, 3.55), kind="drawing",
        alt="Three columns of levels. At the left the metal with five d orbitals, three of the row t2g and two of eg, then a1g for s and three t1u for p. At the right the six combinations of the ligands, a1g, t1u and eg, at a low height. In the middle six low levels a1g, t1u and eg with twelve electrons, then three levels t2g at the height of the metal, then two levels eg, and a1g and t1u on top. Lines join equal rows. No line goes from t2g to the ligands.")
def diagram(c):
    page(c, FULL, 3.55)
    for x, word in ((2.4, "metal"), (6.7, "complex"), (11.3, "six ligands")):
        c.text((x, 8.65), word)
    w = {1: 0.6, 2: 1.3, 3: 2.0}
    left = {}
    for r, y, word in METAL:
        n = MANY[r]
        shelf(c, 3.4 - w[n], y, w[n], many=n, color=INK[r])
        c.label((3.4 - w[n] - 0.12, y), small_row(r), pos="left", gap=0, size="small", color=INK[r])
        left[r] = (3.45, y)
        if word:
            c.label((0.4, y), rf"\mathrm{{{word}}}", pos="center", size="small")
    for r, a, n, wide in (("T2g", 1.05, 3, 1.35), ("Eg", 2.55, 2, 0.85)):
        shelf(c, a, 4.35, wide, many=n, gap=0.09, color=INK[r])
        c.label((a + wide / 2, 4.0 if r == "T2g" else 4.7), small_row(r), pos="center", size="small", color=INK[r])
        left[r] = (3.45, 4.35)
    c.label((0.4, 4.35), r"\mathrm{d}", pos="center", size="small")
    right = {}
    for r, y in SIDE:
        n = MANY[r]
        shelf(c, 10.2, y, w[n], many=n, color=INK[r])
        c.label((10.2 + w[n] + 0.12, y), small_row(r), pos="right", gap=0, size="small", color=INK[r])
        right[r] = (10.15, y)
    for where, full in ((LOW, True), (HIGH, False)):
        for r, y in where.items():
            n = MANY[r]
            a = 6.7 - w[n] / 2
            shelf(c, a, y, w[n], many=n, electrons=2 * n if full else 0, color=INK[r])
            c.label((8.1, y), small_row(r), pos="center", size="small", color=INK[r])
            tie(c, left[r], (a - 0.05, y), color=INK[r], width=0.8)
            if r in right:
                tie(c, (8.4, y), right[r], color=INK[r], width=0.8)
