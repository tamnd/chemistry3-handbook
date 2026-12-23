"""F3, Chapter 6, fig:prp-problem-pieces. The pieces of five inputs, for the problem exr:prp-read-the-pieces. Made up."""

from math import sqrt

from _f3_06 import MEAN, READ

from chb.figlib import WIDE, figure, tint

PIECES = (("A", 0.12), ("B", -0.35), ("C", 0.0), ("D", 0.04), ("E", -0.02))
assert f"{sqrt(sum(p * p for _, p in PIECES)):.2f}" == "0.37"
assert f"{sqrt(sum(p * p for n, p in PIECES if n != 'B') + 0.175 ** 2):.2f}" == "0.22"
WIDTH = 16.0


@figure("f3-06-problem-pieces", size=(WIDE, 2.1), kind="graph",
        alt="Five bars that start at a line in the middle. Input A goes to plus 0.12, input B to minus 0.35, input C has no bar and 0.00, input D goes to "
            "plus 0.04 and input E to minus 0.02.")
def problem_pieces(c):
    for i, (name, p) in enumerate(PIECES):
        y = -0.95 * i
        c.text((-7.6, y), "input " + name, pos="right", gap=0)
        colour = MEAN if p < 0 else READ
        if p:
            c.polygon([(0, y - 0.3), (WIDTH * p, y - 0.3), (WIDTH * p, y + 0.3), (0, y + 0.3)], color=colour, width=0.9, fill=tint(colour, 0.6))
        c.text((3.0, y), f"{p:+.2f}".replace("-", "−") if p else "0.00", pos="right", gap=0, color=colour if p else "ink")
    c.segment((0, 0.6), (0, -4.4), width=1.1)
    c.text((0, 1.0), "14.20", color="ink")
    c.segment((-7.7, 0), (-7.7, -0.1), color="white", width=0.1)
