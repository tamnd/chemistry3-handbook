"""F3, Chapter 9, fig:fit-total-and-rest. The five points against the level of their mean, and against their best line."""

from _f3_09 import HAND, HAND_X, HAND_Y, READ, REST, LINE, dots, drops, frame, near, straight

from chb.figlib import FULL, figure

assert near(HAND.total, 20775, 0) and near(HAND.rest, 223, 0) and near(HAND.sxx * HAND.b ** 2 + HAND.rest, HAND.total, 6)


@figure("f3-09-total-and-rest", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="The five points of the clock twice. Left, a level line at their mean 125.2 and long vertical distances to the points; the "
            "sum of their squares is 20,775. Right, the best line and very short distances; the sum is 223.")
def total_and_rest(left, right):
    for c, a, b, words, name in ((left, HAND.ym, 0, "sum of squares 20,775", "without a slope"),
                                 (right, HAND.a, HAND.b, "sum of squares 223", "with the best line")):
        f = frame(c, (0, 185), (0, 260), (0, 0, 5.8, 4.3), x="x", y="y", xticks=(0, 40, 80, 120, 160), yticks=(0, 50, 100, 150, 200, 250), grid=False)
        straight(f, a, b, 8, 183, color=LINE)
        drops(f, HAND_X, HAND_Y, a, b, color=REST, width=1.6)
        dots(f, HAND_X, HAND_Y, color=READ)
        c.text(f(10, 236), words, pos="right", color=REST, gap=0)
        c.caption = name
