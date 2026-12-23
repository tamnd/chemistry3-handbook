"""F3, Chapter 9, fig:fit-third-point-disagrees. A line through two points leaves nothing over; the third point is the first that can disagree."""

from _f3_09 import LINE, REST, dots, drops, fit, straight

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

X, Y = [2, 8], [3, 6]                       # made up
X3, Y3 = [2, 8, 5], [3, 6, 7]               # the same two points and a third one
TWO, THREE = (lambda b: (3 - 2 * b, b))((6 - 3) / (8 - 2)), fit(X3, Y3)
assert all(abs(y - TWO[0] - TWO[1] * x) < 1e-12 for x, y in zip(X, Y, strict=True))
assert min(abs(d) for d in THREE.d) > 0.8 and abs(sum(THREE.d)) < 1e-12


@figure("f3-09-third-point-disagrees", size=(WIDE, 2.0), aspect="auto", kind="graph",
        alt="Two small graphs. On the left a line goes exactly through two points. On the right a third point lies above, the best line of all three runs "
            "between the points, and an upright stroke leads from each point to the line.")
def third_point_disagrees(c):
    c.view(0, 306, 0, 144)
    for left, words, xs, ys, (a, b) in ((8, "(a) two points", X, Y, TWO), (164, "(b) three points", X3, Y3, (THREE.a, THREE.b))):
        f = ph.Frame(c, (0, 10), (0, 9), box=(left, 20, left + 134, 122))
        f.axes("", "", xticks=[], yticks=[], over=(0, 0), grid=False)
        straight(f, a, b, 0.4, 9.6)
        if len(xs) == 3:
            drops(f, xs, ys, a, b, width=1.6)
        dots(f, xs, ys, r=3.0)
        c.text((left, 135), words, pos="right", gap=0)
        c.text((left + 134, 10), "$x$", pos="left", gap=0)
        c.text((left + 6, 114), "$y$", pos="right", gap=0)
        c.text(f(9.7, 1.0), "no residual" if len(xs) == 2 else "three residuals", pos="left", gap=0, color=REST)
    c.text(f(9.7, 3.9), "best line", pos="left", gap=0, color=LINE)
