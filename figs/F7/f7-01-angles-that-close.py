"""F7, Chapter 1, fig:kal-angles. 360 degrees divided by the angle of the hinge, and the angles where it is a whole number."""

from _f7 import MIRROR, page

from chb.figlib import WIDE, figure


@figure("f7-01-angles-that-close", size=(WIDE, 2.7), kind="graph",
        alt="A curve that falls from 12 at an angle of 30 degrees to 3 at 120 degrees. It meets the even numbers 12, 10, 8, 6 and 4 at 30, 36, 45, 60 and 90 degrees, with filled points, and the odd numbers 9, 7, 5 and 3 at 40, about 51, 72 and 120 degrees, with open points.")
def angles(c):
    page(c, WIDE, 2.7)
    X, Y = (lambda a: 1.2 + (a - 20) * 9.0 / 110), (lambda n: 0.95 + (n - 2) * 5.4 / 11)
    for n in range(3, 13):
        c.segment((X(20), Y(n)), (X(130), Y(n)), color="light", width=0.5)
        if n % 3 == 0:
            c.text((X(20), Y(n)), str(n), pos="left", tick=True)
    c.arrow((X(20), Y(2)), (X(132), Y(2)), width=0.8)
    c.arrow((X(20), Y(2)), (X(20), Y(13.1)), width=0.8)
    for a in (30, 45, 60, 72, 90, 120):
        c.segment((X(a), Y(2)), (X(a), Y(2) - 0.1), width=0.8)
        c.label((X(a), Y(2)), f"{a}^\\circ", pos="below", gap=4, tick=True)
    c.path([(X(a), Y(360 / a)) for a in range(28, 130)], color="muted", width=1.3)
    for n in range(3, 13):
        c.circle((X(360 / n), Y(n)), 0.1, fill=MIRROR if n % 2 == 0 else "white", color=MIRROR, width=1.4)
    c.text((X(74), Y(12.3)), r"360$^\circ$ divided by the angle", pos="center", color="mutedtext")
    c.circle((X(83), Y(10.6)), 0.1, fill=MIRROR, color=MIRROR, width=1.4)
    c.text((X(85), Y(10.6)), "closes for every thing", pos="right")
    c.circle((X(83), Y(9.4)), 0.1, fill="white", color=MIRROR, width=1.4)
    c.text((X(85), Y(9.4)), "only for two like halves", pos="right")
    c.text((X(105), Y(2) - 0.6), "angle", pos="center")
