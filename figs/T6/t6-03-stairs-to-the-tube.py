"""T6, Chapter 3, fig:sel-stairs-to-the-tube. The map of the inverse rate with one, three and ten rectangles for 90 percent (the still picture of a moving one)."""

from _t6 import REAL, TANK, TUBE, block, curve, page, plot, says, under, words
from _t6_03 import rowneeds, same
from _vessels import tube

from chb.figlib import FULL, figure


@figure("t6-03-stairs-to-the-tube", size=(FULL, 3.2), kind="graph",
        alt="Three graphs of c zero over r against the conversion up to 0.9. The first has one rectangle and needs 9.0 chances. The "
            "second has three rectangles like a stair and needs 3.5. The third has ten and needs 2.6. The area under the curve is "
            "2.3.")
def views(c):
    page(c, FULL, 3.2)
    X = 0.9
    f = lambda x: 1 / (1 - x)
    for x0, n in zip((0.95, 5.35, 9.75), (1, 3, 10)):
        at = plot(c, (x0, 1.35, x0 + 3.2, 6.6), (0, 1), (0, 10), (0, 0.5, 0.9), (0, 5, 10), "", "")
        a = 0.0
        each = rowneeds(n, X) / n
        total = 0.0
        for _ in range(n):
            b = 1 - (1 - a) / (1 + each)
            block(c, at, a, b, f(b), TANK, share=0.8, width=0.9 if n > 3 else 1.4)
            total += (b - a) * f(b)
            a = b
        same(total, rowneeds(n, X), 6)
        under(c, at, f, 0, X, TUBE, share=0.55)
        curve(c, at, f, 0, X, colour=REAL, width=2.0)
        words(c, x0 + 1.55, 7.35, [f"{n} tank" + ("s" if n > 1 else ""), f"{total:.1f} chances"], colour=TANK)
    words(c, 6.95, 0.6, "conversion", colour="mutedtext")
    words(c, 0.1, 7.75, r"$c_0/r$", pos="right", gap=0, colour="mutedtext")
    words(c, 3.0, 0.2, "orange: the tube, 2.3 chances", colour=TUBE)
    says(c, 13.2, 0.2, "computed, first order")
