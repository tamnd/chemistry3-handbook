"""P4, Chapter 10, fig:whl-branch. An invented step in which one carrier becomes two."""

from _p4_10 import BACK, GREY, WIDE, ball, page, way

from chb.figlib import figure


@figure("p4-10-one-becomes-two", size=(WIDE, 1.75), kind="mechanism",
        alt="An invented carrier X flies to a molecule A. Behind them two carriers X fly apart, one up and one down.")
def branch(c):
    page(c, WIDE, 1.75)
    y = 2.3
    ball(c, 0.8, y, "X", BACK, 0.42, dot=True)
    way(c, (1.5, y), (2.6, y), color=BACK, width=1.3)
    ball(c, 3.4, y, "A", GREY, 0.55)
    c.text((0.8, y - 1.0), "one carrier", pos="center", color=BACK)
    way(c, (4.6, y), (5.9, y), color="ink", width=1.3)
    for s in (1, -1):
        ball(c, 7.0, y + s * 0.85, "X", BACK, 0.42, dot=True)
        way(c, (7.65, y + s * 1.05), (8.6, y + s * 1.5), color=BACK, width=1.3)
    c.text((7.9, y), "two carriers", pos="right", gap=0, color=BACK)
    c.text((10.7, 0.3), "invented", pos="left", gap=0, color="muted")
