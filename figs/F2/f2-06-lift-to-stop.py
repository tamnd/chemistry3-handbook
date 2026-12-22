"""F2, Chapter 6, fig:bat-lift-to-stop. A flask in a clamp over a plate on a lifting table, during the work and after the table has gone down."""

from _f2_06 import HOT, OIL, dish, heater_plate, hung, jack, rack

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-lift-to-stop", size=(FULL * 0.92, 3.2), panels=2, kind="drawing",
        alt="Two drawings of one apparatus. On the left a lifting table holds the plate and the bath up around the flask, which hangs in a clamp on a stand. On the "
            "right the table is down. The flask has not moved, and there is a hand's width of air between it and the bath.")
def lift(a, b):
    for c, up in ((a, 6.2), (b, 1.6)):
        c.view(-10.5, 9.5, -1.0, 23)
        jack(c, 1.0, 0, up, w=10)
        heater_plate(c, 1.0, up + 2.6, w=11, h=2.6, on=c is a)
        dish(c, 1.0, up + 2.6, r=4.9, h=4.6, level=3.5, line=OIL)
        hung(c, (1.0, 9.7), 100, 45, neck=5.0)
        rack(c, -7.6, 0, 21.5, holds=[(0.0, 17.2)], foot=(-1.6, 10.5))
    b.arrow((8.2, 13.0), (8.2, 8.6), color=HOT, width=1.8)
    a.caption, b.caption = "work", "stop"
