"""T1, Chapter 10, Section 1. The tower as a box: a meter at each arrow, and the difference that stood on no screen."""

from _t1_10 import FULL, GREY, IN, LINE, OUT, PALE, WATER, arrow, dotted_box, figure, page, panel, rect, words

H = 2.7


@figure("t1-10-tower-in-the-account", size=(FULL, H), kind="drawing",
        alt="A high narrow tower with a dotted line round it. An arrow goes in at the left with a meter that shows 132.5 cubic metres an hour. The way out at the foot has a meter that shows 27, and beside it stands that the truth is zero. Beside the tower stands a frame with two sums. With the closed valve 132.5 minus 0 is 132.5 cubic metres more in each hour. With the wrong meter 132.5 minus 27 is still 105.5. Under them: no screen showed the difference.")
def way(c):
    page(c, FULL, H)
    rect(c, 5.2, 0.7, 6.1, 4.2, colour=None, fill=PALE)
    c.segment((5.2, 4.2), (6.1, 4.2), color=WATER, width=1.1)
    rect(c, 5.2, 0.7, 6.1, 6.2, width=1.3)
    c.path([(5.65, 4.35), (5.65, 5.3)], color=WATER, width=2.2, arrow="->")
    dotted_box(c, 4.75, 0.3, 6.55, 6.55)
    arrow(c, [(1.1, 2.6), (5.15, 2.6)], "mass")
    arrow(c, [(6.1, 1.0), (8.1, 1.0)], "gone")
    c.circle((2.6, 2.6), 0.4, width=1.2, fill="white", color=IN)
    words(c, 2.6, 2.6, "F", colour=IN)
    words(c, 2.6, 3.7, ["in", "132.5 m³/h"], colour=IN)
    c.circle((7.2, 1.0), 0.4, width=1.2, fill="white", color=OUT)
    words(c, 7.2, 1.0, "F", colour=OUT)
    words(c, 8.3, 1.0, "the meter: 27 m³/h, the truth: 0", pos="right", colour=OUT)
    panel(c, 7.3, 2.5, 13.2, 6.2)
    words(c, 10.25, 5.65, "more in each hour, m³", colour=WATER)
    words(c, 7.6, 4.95, "closed valve", pos="right")
    words(c, 12.9, 4.95, "132.5 − 0 = 132.5", pos="left")
    words(c, 7.6, 4.2, "wrong meter", pos="right")
    words(c, 12.9, 4.2, "132.5 − 27 = 105.5", pos="left")
    words(c, 10.25, 3.1, "No screen showed the difference.", colour=GREY)
    words(c, 2.3, 5.9, "the line of the account", colour=LINE)
    c.segment((4.05, 5.75), (4.7, 5.4), color=LINE, width=0.7)
