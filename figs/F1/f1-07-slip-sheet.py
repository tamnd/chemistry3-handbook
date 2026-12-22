"""F1, Chapter 7, fig:req-slip-sheet. The sheet with 64 fields, one slip, and the range for the test of the slips."""

import math

from _f1_07 import A, B, C

from chb.figlib import FULL, figure, tint

MEAN, SPREAD = 192 / 2, math.sqrt(192 / 4)
assert MEAN == 96 and round(16 / SPREAD, 1) == 2.3 and round(math.erf(16.5 / SPREAD / math.sqrt(2)), 2) == 0.98


@figure("f1-07-slip-sheet", size=(FULL, 2.7), kind="drawing",
        alt="Left: a sheet of paper with seven folds in each direction, so 64 fields, each with a dot. Middle: one torn slip with its dot up and one with its dot down. "
            "Right: a scale for the sum of three test throws from 60 to 132. The part from 80 to 112 is marked as fair enough, with 96 in the middle.")
def slip_sheet(c):
    w, h = 0.62, 0.84
    c.polygon([(0, 0), (8 * w, 0), (8 * w, 8 * h), (0, 8 * h)], fill="white", color="ink", width=1.3)
    for i in range(1, 8):
        c.segment((i * w, 0), (i * w, 8 * h), color="muted", width=0.7, dash="dashed")
        c.segment((0, i * h), (8 * w, i * h), color="muted", width=0.7, dash="dashed")
    for i in range(8):
        for j in range(8):
            c.circle(((i + 0.5) * w, (j + 0.5) * h), 0.1, fill=A, color=A, width=0.3)
    c.arrow((5.4, 3.4), (6.7, 3.4), width=1.3)
    for y, up, words in ((4.0, True, "dot up"), (1.4, False, "dot down")):
        c.polygon([(7.2, y), (8.3, y), (8.3, y + 1.45), (7.2, y + 1.45)], fill="white", color="ink", width=1.1)
        if up:
            c.circle((7.75, y + 0.72), 0.18, fill=A, color=A, width=0.3)
        c.text((7.75, y - 0.12), words, pos="below", gap=0, size="small")
    x0, s = 10.4, 9.0 / 72
    at = lambda n: x0 + (n - 60) * s
    c.polygon([(at(80), 2.6), (at(112), 2.6), (at(112), 3.5), (at(80), 3.5)], fill=tint(C, 0.7), color=C, width=1.0)
    c.segment((at(60), 2.6), (at(132), 2.6), width=1.1)
    for n in (60, 80, 96, 112, 132):
        c.segment((at(n), 2.6), (at(n), 2.4), width=0.8)
        c.text((at(n), 2.3), str(n), pos="below", gap=0, size="small")
    c.text((at(96), 3.05), "fair enough", pos="center", size="small", color=C)
    for a, words in ((70, "again"), (122, "again")):
        c.text((at(a), 3.05), words, pos="center", size="small", color=B)
    c.text((at(96), 4.3), "dots in three throws, added", pos="center")
    c.view(-0.2, 19.9, -0.2, 6.9)
