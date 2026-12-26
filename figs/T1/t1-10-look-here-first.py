"""T1, Chapter 10, Section 1. A line round the water, one arrow in and one arrow out. The difference moves the level."""

from _t1_10 import FULL, IN, LINE, OUT, WATER, arrow, dotted_box, figure, page, stream, tank, tap, words

H = 2.25


@figure("t1-10-look-here-first", size=(FULL, H), kind="drawing",
        alt="A tub with water and a dotted line round it. Water runs in from a tap at the left with 12 litres in a minute and leaves at the right with 6 litres in a minute. Beside the level stands a double arrow and the words: 6 litres more in each minute.")
def way(c):
    page(c, FULL, H)
    tank(c, 4.6, 0.75, 8.8, 3.3, 1.6)
    stream(c, 5.4, 2.35, 4.05, 0.24)
    tap(c, 5.4, 4.05, 0.42)
    arrow(c, [(2.2, 3.75), (4.35, 3.75)], "mass")
    words(c, 2.05, 3.75, ["in", "12 L/min"], pos="left", colour=IN)
    arrow(c, [(8.8, 1.05), (11.2, 1.05)], "gone")
    words(c, 11.4, 1.05, ["out", "6 L/min"], pos="right", colour=OUT)
    c.path([(7.4, 2.0), (7.4, 2.95)], color=WATER, width=2.2, arrow="->")
    words(c, 11.6, 2.95, ["6 L more", "in each minute"], colour=WATER)
    c.segment((7.6, 2.6), (10.3, 2.9), color="muted", width=0.6)
    dotted_box(c, 4.2, 0.35, 9.2, 3.6)
    words(c, 6.7, 5.25, "the line of the account", colour=LINE)
    c.segment((7.4, 5.0), (7.9, 3.65), color=LINE, width=0.7)
