"""F3, Chapter 9, fig:fit-problem-rogue-out. The third set of Anscombe with its rogue left out."""

from _f3_09 import ANSCOMBE, FOUR, READ, dots, fit, frame, near, straight

from chb.figlib import WIDE, figure

PAIRS = sorted((x, y) for x, y in zip(*ANSCOMBE[2], strict=True) if x != 13)
X, Y = [p[0] for p in PAIRS], [p[1] for p in PAIRS]
F = fit(X, Y)
assert F.n == 10 and sum(X) == 86 and near(sum(Y), 69.76, 9) and near(F.sxx, 92.4, 9) and near(F.sxy, 31.914, 9)
assert near(F.b, 0.3454, 4) and near(F.a, 4.006, 3) and near(F.u, 0.0031, 4) and near(F.at(13), 8.496, 3)
assert (12.74 - F.at(13)) / F.u > 1000


@figure("f3-09-problem-rogue-out", size=(WIDE, 2.5), kind="graph",
        alt="Ten points lie on a straight line from 5.4 at x = 4 to 8.8 at x = 14. A ring far above them at x = 13 marks the point that was "
            "left out. A dashed line, steeper than the row of points, is the best line of all eleven.")
def rogue_out(c):
    f = frame(c, (2, 16), (4, 14), (0, 0, 8.4, 4.8), x="x", y="y", xticks=(4, 6, 8, 10, 12, 14), yticks=(4, 6, 8, 10, 12, 14), xat=4, yat=2)
    straight(f, FOUR[2].a, FOUR[2].b, 2.5, 15.5, dash="dashed")
    dots(f, X, Y, r=2.5)
    f.point(13, 12.74, color=READ, r=3.4, hollow=True)
