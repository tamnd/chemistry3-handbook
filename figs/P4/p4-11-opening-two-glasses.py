"""P4, Chapter 11, fig:hel-opening. The same peroxide in two labelled cups, with yeast in the right one."""

from _p4_11 import FORMED, FULL, cup, lines, page, way

from chb.figlib import figure


@figure("p4-11-opening-two-glasses", size=(FULL, 2.35), kind="apparatus",
        alt="Two wide open cups stand side by side on a table, and each has a label with the words peroxide 3 %. In the left cup the liquid is "
            "clear and still. In the right cup white foam stands high over the liquid, and an arrow shows that oxygen goes out.")
def cups(c):
    page(c, FULL, 2.35)
    c.segment((0.3, 0.75), (13.16, 0.75), width=1.2)
    cup(c, 3.9, 0.75, 3.6, 3.6, 0.2, 0, "peroxide 3\\,\\%", label_y=0.42)
    cup(c, 9.6, 0.75, 3.6, 3.6, 0.18, 0.62, "peroxide 3\\,\\%", seed=3, label_y=0.42)
    c.text((3.9, 0.32), "nothing in it", pos="center")
    c.text((9.6, 0.32), "a pinch of yeast in it", pos="center")
    for x in (9.0, 10.2):
        way(c, (x, 4.45), (x, 5.25), color=FORMED, width=1.3)
    lines(c, 11.75, 4.8, "oxygen", "goes out", pos="right", color=FORMED)
    lines(c, 0.25, 4.8, "still, today", "and tomorrow", pos="right", color="muted")
