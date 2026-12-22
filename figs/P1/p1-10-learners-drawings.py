"""P1, Chapter 10, fig:lew-learners-drawings. Five drawings of nitric acid by learners, each with one fault."""

from _p1_10 import Dots, draw

from chb.figlib import FULL, figure

V, S = 0.866, 0.5
AT = [("O", 0, 0), ("N", 1, 0), ("O", 1 + V, S), ("O", 1 + V, -S), ("H", -V, S)]


def acid(right, low, n=0, order=((0, 1), (0, 4))):
    bonds = {(0, 1): 1, (0, 4): 1, (1, 2): right, (1, 3): low}
    return Dots(AT, bonds, [4, n, 8 - 2 * right, 8 - 2 * low, 0])


A, B, C, E = acid(2, 2), acid(1, 1, 2), acid(1, 1), acid(2, 1)
D = Dots([("H", 0, 0), ("O", V, -S), ("O", 2 * V, 0), ("N", 3 * V, -S), ("O", 4 * V, 0)], {(0, 1): 1, (1, 2): 1, (2, 3): 1, (3, 4): 2}, [0, 4, 4, 2, 4])
assert [x.electrons for x in (A, B, C, D, E)] == [24, 26, 24, 24, 24]
assert [x.full for x in (A, B, C, D, E)] == [False, True, False, True, True]
assert A.around(1) == 10 and C.around(1) == 6 and D.charges == [0] * 5 and E.charges == [0, 1, 0, -1, 0]


@figure("p1-10-learners-drawings", size=(FULL, 2.35), kind="structure",
        alt="Five dot drawings of nitric acid, marked A to E, all without charges. A has two double lines from N to O. B has only single "
            "lines and a lone pair on N. C has only single lines and no lone pair on N. D is a chain H, O, O, N, O with a double line at "
            "the end. E has one double and one single line from N to O.")
def learners(c):
    c.fixed = 1.0
    for name, d, x, y in (("A", A, 1.3, 2.9), ("B", B, 5.9, 2.9), ("C", C, 10.5, 2.9), ("D", D, 1.6, 0.35), ("E", E, 8.6, 0.0)):
        if d is D:
            ang = {1: [-45, -135], 2: [45, 135], 3: [-90], 4: [90, -30]}
        else:
            ang = {0: [-50, -130], 2: [120, 30, -60] if d.lone[2] == 6 else [90, -30], 3: [-120, -30, 60] if d.lone[3] == 6 else [-90, 30]}
            if d.lone[1]:
                ang[1] = [90]
        draw(c, d, (x, y), bond=0.95, signs=False, angles=ang)
        c.text((x - 1.15, y + (0.95 if d is not D else 0.6)), name, pos="center")
