"""F3, Chapter 9, fig:fit-move-to-the-middle. The same line with its axes at zero and at the mean point."""

from _f3_09 import HAND, HAND_X, HAND_Y, LINE, READ, dots, frame, near, straight

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

XS = [x - HAND.xm for x in HAND_X]
assert near(sum(XS), 0, 9) and [round(v, 1) for v in XS] == [-49.8, -35.8, -8.8, 19.2, 75.2]


@figure("f3-09-move-to-the-middle", size=(FULL, 2.5), panels=2, cols=2, kind="graph",
        alt="Five points and a dashed line, two times. Left the axes meet at zero, and the line meets the vertical axis below "
            "zero, far from the points. Right the vertical axis stands at 91.8 milligrams, in the middle of the points, "
            "and the line meets it at the height 125.2 seconds. The horizontal axis there counts from minus 60 to 80.")
def move_to_the_middle(left, right):
    f = frame(left, (0, 180), (-30, 260), (0, 0, 5.6, 4.6), x="x", y="y", xticks=(40, 80, 120, 160),
              yticks=(100, 200), xat=0)
    straight(f, HAND.a, HAND.b, 0, 178, dash="dashed")
    dots(f, HAND_X, HAND_Y)
    f.point(0, HAND.a, color=LINE, r=2.4)
    left.label(f(0, HAND.a), "A", pos="right", color=LINE, gap=5)

    g = ph.Frame(right, (-91.8, 88.2), (-30, 260), box=(0, 0, 5.6, 4.6))
    g.axes("X", "y", xticks=(-80, -40, 40, 80), yticks=(100, 200), yticklabels=("", ""), xat=0, yat=0)
    straight(g, HAND.ym, HAND.b, -91.8, 86.2, dash="dashed")
    dots(g, XS, HAND_Y)
    g.point(0, HAND.ym, color=LINE, r=2.4)
    right.label(g(0, HAND.ym), "C", pos="above left", color=LINE, gap=3)
    assert READ != LINE
