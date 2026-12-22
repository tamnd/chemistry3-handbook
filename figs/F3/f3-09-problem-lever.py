"""F3, Chapter 9, fig:fit-problem-lever. Five points on a line, and the last one after a mistake of 10."""

from _f3_09 import LINE, READ, REST, dots, fit, frame, near, straight

from chb.figlib import WIDE, figure

X = [1, 2, 3, 4, 5]
OLD = [10 + 4 * x for x in X]
NEW = OLD[:4] + [OLD[4] + 10]
F = fit(X, NEW)
assert near(F.at(5) - OLD[4], 6, 9) and [round(d, 9) for d in F.d] == [2, 0, -2, -4, 4]
MID = fit(X, [y + (10 if x == 3 else 0) for x, y in zip(X, OLD, strict=True)])
assert near(MID.d[2], 8, 9)


@figure("f3-09-problem-lever", size=(WIDE, 2.6), kind="graph",
        alt="Five points on a rising line at x from 1 to 5. An arrow of the length 10 leads from the last point straight up to a new point.")
def lever(c):
    f = frame(c, (0, 6), (0, 48), (0, 0, 7.4, 5.0), x="x", y="y", xticks=(1, 2, 3, 4, 5), yticks=(0, 10, 20, 30, 40))
    straight(f, 10, 4, 0, 5.9)
    dots(f, X[:4], OLD[:4], r=2.6)
    f.point(5, OLD[4], color=READ, r=2.8, hollow=True)
    c.arrow(f(5, OLD[4] + 1.2), f(5, NEW[4] - 1.2), color=REST, width=1.2)
    f.point(5, NEW[4], color=READ, r=2.6)
    c.text(f(5, 35), "10", pos="right", gap=4, color=REST)
    assert LINE
