"""T3, Chapter 2, fig:hzx-error-any-amount. Counted harm at high doses and three ways to draw the line at low doses."""

from _t3 import BACK, GONE, GREY, MASS, WRONG, page, says, words
from _t3_02 import graph, rect
from chb.figlib import FULL, figure


@figure("t3-02-error-any-amount", size=(FULL, 3.0), kind="graph",
        alt="A graph with the dose to the right and the harm upwards. On the right half four filled points climb. The left half is "
            "a grey field with the words nobody has counted here. From the lowest point three broken lines go on to the left. One "
            "is straight to zero, one bends down and is close to zero early, and one ends at a small step on the axis.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.0, 1.3, 11.2, 6.2), (0, 10), (0, 10), (), (), "dose", "harm")
    rect(c, *f(0, 0), *f(4.9, 10), None, GREY, 0.85, 0, layer=BACK)
    P = [(5, 4), (6.3, 5.0), (7.8, 6.3), (9.2, 7.4)]
    for x, y in P:
        f.point(x, y, color=WRONG, r=3.6)
    f.curve(([5, 9.2], [4, 7.4]), color=WRONG, width=1.2)
    f.curve(([0, 5], [0, 4]), color=GONE, width=1.4, dash="dashed")
    f.curve(lambda x: 4 * (x / 5) ** 3, 0, 5, color=MASS, width=1.4, dash="dashed")
    f.curve(([0, 2.6, 5], [0.06, 0.06, 4]), color="ink", width=1.4, dash="dotted")
    words(c, *f(2.4, 9.0), "nobody has counted here")
    words(c, *f(7.6, 9.0), "counted cases", colour=WRONG)
    words(c, *f(2.15, 3.3), "a straight line", pos="left", colour=GONE)
    c.arrow(f(1.35, 2.85), f(1.75, 1.6), color=GONE, width=0.8)
    words(c, *f(5.4, 2.4), "a curve", pos="right", colour=MASS)
    c.arrow(f(5.35, 2.4), f(4.3, 2.45), color=MASS, width=0.8)
    words(c, *f(5.4, 1.1), "a step: nothing below it", pos="right")
    c.arrow(f(5.35, 1.05), f(2.9, 0.35), color="ink", width=0.8)
    says(c, 13.2, 0.4, "invented")
