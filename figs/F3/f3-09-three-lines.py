"""F3, Chapter 9, fig:fit-three-lines. Three lines through the same five points, with the distances that they leave."""

from _f3_09 import ENDS_A, ENDS_B, HAND, HAND_X, HAND_Y, REST, dots, drops, frame, near, square_sum, straight

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LINES = [("two points exactly", ENDS_A, ENDS_B), ("through zero", 0.0, 1.4), ("a third line", HAND.a, HAND.b)]
SUMS = [square_sum(HAND_X, HAND_Y, a, b) for _, a, b in LINES]
assert near(SUMS[0], 475, 0) and near(SUMS[1], 297, 0) and near(SUMS[2], 223, 0)


@figure("f3-09-three-lines", size=(FULL, 3.1), panels=3, cols=3, kind="graph",
        alt="The same five points three times, each time with another rising line, and below each graph the distances of the "
            "points from the line, enlarged. (a) The line meets the first and the last point; the distances are 0, 6, 15, "
            "15 and 0, all upwards. (b) The line starts at zero; the first two and the last point lie below it, the first "
            "by 13. (c) The line runs between the points, and no distance is more than 8.")
def three_lines(*cs):
    for c, (name, a, b), s in zip(cs, LINES, SUMS, strict=True):
        f = frame(c, (0, 180), (0, 260), (0, 0, 4.0, 3.6), x="x", y="y", xticks=(0, 80, 160), yticks=(0, 100, 200))
        straight(f, a, b, max(0, -a / b), 178)
        dots(f, HAND_X, HAND_Y, r=2.0)
        g = ph.Frame(c, (0, 180), (-20, 20), box=(0, -3.1, 4.0, -1.0))
        g.axes("", "", yticks=(-20, -10, 0, 10, 20), xticks=(), xat=0)
        drops(g, HAND_X, [y - a - b * x for x, y in zip(HAND_X, HAND_Y, strict=True)], 0, 0, width=2.2)
        c.text((2.0, -3.3), f"sum of squares {s:.0f}", pos="below", gap=0, color=REST)
        c.caption = name
