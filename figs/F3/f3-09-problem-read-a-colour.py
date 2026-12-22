"""F3, Chapter 9, fig:fit-problem-read-a-colour. Five made-up standards of a dye and the signal of an unknown."""

import math

from _f3_09 import READ, dots, fit, frame, near

from chb.figlib import WIDE, figure

X, Y = [0, 2, 4, 6, 8], [0.003, 0.119, 0.246, 0.360, 0.482]
F = fit(X, Y)
Y0 = (0.301 + 0.305 + 0.299) / 3
X0 = (Y0 - F.a) / F.b


def doubt(m, n):
    return F.u / F.b * math.sqrt(1 / m + 1 / n + (X0 - 4) ** 2 / 40)


assert near(F.b, 0.05995, 9) and near(F.a, 0.0022, 9) and near(F.u, 0.0032, 4) and near(X0, 5.00, 2) and near(Y0, 0.3017, 4)
assert [round(1000 * d, 1) for d in F.d] == [0.8, -3.1, 4.0, -1.9, 0.2]
assert near(doubt(3, 5), 0.039, 3) and near(doubt(3, 7), 0.037, 3) and near(doubt(6, 5), 0.033, 3)


@figure("f3-09-problem-read-a-colour", size=(WIDE, 2.5), kind="graph",
        alt="Five points rise evenly from a signal of 0.003 at 0 milligrams per litre to 0.482 at 8. A dashed level line at 0.302 marks the unknown.")
def read_a_colour(c):
    f = frame(c, (0, 9), (0, 0.55), (0, 0, 8.4, 4.8), x="x", y="y", xunit="mg/L", xticks=(0, 2, 4, 6, 8), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5))
    c.segment(f(0, Y0), f(9, Y0), color=READ, width=1.0, dash="dashed")
    dots(f, X, Y, r=2.6)
    c.text(f(1.4, Y0), "unknown", pos="above", gap=2, color=READ)
