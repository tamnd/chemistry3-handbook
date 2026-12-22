"""F3, Chapter 9, fig:fit-problem-two-methods. Two simulated calibrations with r squared 0.999 and 0.98."""

import math

from _f3_09 import dots, fit, frame, near, straight

from chb.figlib import FULL, figure

SHAPE = [1, -2, 0, 2, -1]                                     # adds to zero, and so does its product with the places


def method(top, b, r2):
    xs = [top * k / 4 for k in range(5)]
    s = b * b * sum((x - top / 2) ** 2 for x in xs)
    k = math.sqrt((1 - r2) / r2 * s / 10)
    return fit(xs, [round(b * x + k * v + 0.02 * b * top, 9) for x, v in zip(xs, SHAPE, strict=True)])


ONE, TWO = method(20, 0.050, 0.999), method(2, 1.20, 0.98)
assert near(ONE.u, 0.0144, 4) and near(TWO.u, 0.156, 3) and near(ONE.r2, 0.999, 6) and near(TWO.r2, 0.98, 6)
assert near(ONE.u / ONE.b, 0.29, 2) and near(TWO.u / TWO.b, 0.13, 2)


def doubt(f, x):
    return f.u / f.b * math.sqrt(1 + 1 / f.n + (x - f.xm) ** 2 / f.sxx)


assert near(doubt(ONE, 1), 0.36, 2) and near(doubt(TWO, 1), 0.14, 2) and near(doubt(ONE, 15), 0.33, 2) and near(10 * doubt(TWO, 1.5), 1.5, 1)


@figure("f3-09-problem-two-methods", size=(FULL, 2.4), panels=2, cols=2, kind="graph",
        alt="Two calibration graphs with five standards each. Method 1, from 0 to 20 milligrams per litre: the points lie on the line. Method 2, from 0 "
            "to 2 milligrams per litre: the points miss the line by a little on both sides.")
def two_methods(c, d):
    f = frame(c, (0, 21), (0, 1.15), (0, 0, 5.8, 3.8), x="x", y="y", xunit="mg/L", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.5, 1.0))
    straight(f, ONE.a, ONE.b, 0, 20.6)
    dots(f, ONE.x, ONE.y)
    c.caption = "method 1"
    g = frame(d, (0, 2.1), (0, 2.8), (0, 0, 5.8, 3.8), x="x", y="y", xunit="mg/L", xticks=(0, 0.5, 1.0, 1.5, 2.0), yticks=(0, 1, 2))
    straight(g, TWO.a, TWO.b, 0, 2.06)
    dots(g, TWO.x, TWO.y)
    d.caption = "method 2"
