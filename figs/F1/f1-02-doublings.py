"""F1, Chapter 2, fig:lgs-doublings. Thirty doublings as jumps on the ruler of powers of ten."""

from _f1_02 import GREEN, RED, ROUNDS, arc, comma, lg, ruler

from chb.figlib import FULL, figure

UNIT = 2.1


@figure("f1-02-doublings", size=(FULL, 1.55), kind="graph",
        alt="A ruler from ten to the 0 to ten to the 9 with thirty equal jumps above it. After 10 jumps the place is a little past ten to "
            "the 3, at 1,024. After 20 jumps it is at 1,048,576. After 30 jumps it is a little past ten to the 9, at 1,073,741,824.")
def doublings(c):
    at = ruler(c, 0, 0, UNIT, 0, 9, color=GREEN)
    for n in range(30):
        arc(c, at(2 ** n), at(2 ** (n + 1)), 0.35, 0.6, color=RED, width=0.8, arrow="")
    for n in (10, 20, 30):
        x = at(2 ** n)
        assert abs(x - UNIT * n * lg(2)) < 1e-9
        c.segment((x, 0), (x, 1.7), color=RED, width=1.0)
        c.text((x, 2.7), f"{n} rounds", pos="center" if n < 30 else "left", gap=0 if n < 30 else -22, color=RED)
        c.label((x, 2.05), comma(2 ** n), pos="center" if n < 30 else "left", gap=0 if n < 30 else -22)
    assert 29 < ROUNDS < 30
