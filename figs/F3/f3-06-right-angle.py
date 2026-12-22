"""F3, Chapter 6, fig:prp-right-angle. Two doubts as two sides: separate, shared, and shared with opposite signs. Moving: right-angle."""

from _f3_06 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure

A, B = 4, 3
assert (A * A + B * B) ** 0.5 == 5


@figure("f3-06-right-angle", size=(FULL, 2.0), panels=3, cols=3, kind="graph",
        alt="Three pictures of a side of 4 and a side of 3 that starts at its end. With a square corner the distance from start to end is 5. In one "
            "straight line it is 7. Folded back it is 1.")
def right_angle(cs):
    square, line, fold = cs
    for c in cs:
        c.segment((0, -1.2), (0, -1.2), width=0.1)
    square.arrow((1.5, 0), (5.5, 0), color=READ, width=2.0)
    square.arrow((5.5, 0), (5.5, 3), color=MEAN, width=2.0)
    square.arrow((1.5, 0), (5.42, 2.94), color=SPREAD, width=2.0)
    square.path([(5.1, 0), (5.1, 0.4), (5.5, 0.4)], width=0.7)
    square.text((3.5, -0.5), "4 g", color=READ)
    square.text((5.75, 1.5), "3 g", pos="right", gap=0, color=MEAN)
    square.text((3.1, 1.95), "5 g", color=SPREAD)
    square.caption = "separate causes"
    line.arrow((0.2, 1.4), (4.2, 1.4), color=READ, width=2.0)
    line.arrow((4.2, 1.4), (7.2, 1.4), color=MEAN, width=2.0)
    line.arrow((0.2, 0.7), (7.2, 0.7), color=SPREAD, width=2.0)
    line.text((2.2, 1.9), "4 g", color=READ)
    line.text((5.7, 1.9), "3 g", color=MEAN)
    line.text((3.7, 0.15), "7 g", color=SPREAD)
    line.caption = "one cause, same way"
    fold.arrow((1.7, 1.4), (5.7, 1.4), color=READ, width=2.0)
    fold.arrow((5.7, 0.95), (2.7, 0.95), color=MEAN, width=2.0)
    fold.arrow((1.7, 0.4), (2.7, 0.4), color=SPREAD, width=2.0)
    fold.text((3.7, 1.9), "4 g", color=READ)
    fold.text((6.0, 0.95), "3 g", pos="right", gap=0, color=MEAN)
    fold.text((3.0, 0.35), "1 g", pos="right", gap=0, color=SPREAD)
    fold.caption = "one cause, against"
