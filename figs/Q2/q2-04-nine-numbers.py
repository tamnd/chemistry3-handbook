"""Q2, Chapter 4, fig:min-nine-numbers. The slopes of the bad water molecule as numbers and as arrows."""
from _q2_04 import FULL, card, figure, lines, num, page, table, tint, walk, water


@figure("q2-04-nine-numbers", size=(FULL, 2.35), kind="drawing",
        alt="Left, a table with the slopes of the energy of water in x, y and z. Oxygen: minus 0.1383, minus 0.1383, 0. First hydrogen: 0.1292, 0.0091, 0. Second hydrogen: 0.0091, 0.1292, 0. "
            "Right, the molecule with an angle of 90 degrees. The arrow of the oxygen atom goes to the upper right, and those of the hydrogen atoms go back to the oxygen atom.")
def drawing(c):
    page(c, FULL, 2.35)
    w = walk("water-bent")[0]
    g = w["g"]
    assert [round(float(v), 4) for v in g[0]] == [-0.1383, -0.1383, 0] and [round(float(v), 4) for v in g[1]] == [0.1292, 0.0091, 0]
    card(c, 0.2, 0.9, 7.3, 5.2, color="ink", fill=tint("#D97706", 0.92))
    body = [["atom", "$x$", "$y$", "$z$"]] + [[s, *(num(v, 4).replace("−0.0000", "0.0000") for v in q)] for s, q in zip(("O", "H1", "H2"), g, strict=True)]
    table(c, 0.35, 4.95, (1.3, 1.85, 1.85, 1.75), body, h=0.94)
    lines(c, 3.75, 0.45, "slopes in $E_\\mathrm{h}$/bohr", color="muted")
    q = water(c, (10.2, 3.0), w["xyz"], scale=0.0235, forces=-g, k=7.5)
    lines(c, *(q[1] + (0.45, 0.45)), "H1", color="muted")
    lines(c, *(q[2] + (-0.62, 0.0)), "H2", color="muted")
    lines(c, *(q[0] + (-0.65, 0.0)), "O", color="muted")
    lines(c, 10.2, 0.45, "forces: the arrows go downhill", color="muted")
