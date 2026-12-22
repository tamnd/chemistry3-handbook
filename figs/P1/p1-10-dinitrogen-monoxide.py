"""P1, Chapter 10, fig:lew-dinitrogen-monoxide. Three drawings of N2O, and the two measured lengths."""

from _p1_10 import Dots, draw

from chb.figlib import FULL, figure

A = [("N", 0, 0), ("N", 1, 0), ("O", 2, 0)]
THREE = [Dots(A, {(0, 1): a, (1, 2): 4 - a}, [8 - 2 * a, 0, 2 * a]) for a in (3, 2, 1)]
assert [d.charges for d in THREE] == [[0, 1, -1], [-1, 1, 0], [-2, 1, 1]]
for d in THREE:
    assert d.electrons == 16 and d.full


@figure("p1-10-dinitrogen-monoxide", size=(FULL, 1.1), panels=3, kind="structure",
        alt="Three drawings of dinitrogen monoxide, N N O in a row. First: a triple bond between the nitrogen atoms and a single bond "
            "to O, plus on the middle N and minus on O. Second: two double bonds, minus on the outer N and plus on the middle N. "
            "Third: a single and a triple bond, two minus on the outer N, plus on the middle N and on O.")
def n2o(*panels):
    ang = ({1: [90], 2: [90, 0, 270, 45]}, {0: [135, 225, 180], 1: [90]}, {0: [90, 180, 270, 135], 1: [90], 2: [0, 60]})
    for c, d, a, w in zip(panels, THREE, ang, ("minus on O", "minus on N", "large charges"), strict=True):
        c.caption = w
        c.view(-0.4, 2.7, -0.45, 0.55)
        draw(c, d, (0.2, 0), bond=0.95, angles=a)
