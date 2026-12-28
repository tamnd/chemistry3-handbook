"""T3, Chapter 7, fig:cgr-two-circles-of-carbon. The fast circle and the slow circle of carbon, with their times."""

from _t3 import GREY, arrow, box, page, words
from _t3_07 import OLD, YOUNG

from chb.figlib import FULL, figure


@figure("t3-07-two-circles-of-carbon", size=(FULL, 3.5), kind="drawing",
        alt="The air is a bar at the top. On the left carbon goes down into plants and comes back in 1 to 100 years: the fast "
            "circle. On the right a small part sinks into mud, turns to coal, oil and gas in the rock, and comes back in many "
            "millions of years: the slow circle. A dashed arrow from the rock to the air is the short cut of drills and mines.")
def views(c):
    page(c, FULL, 3.5)
    box(c, 6.7, 8.15, 12.4, 0.8, "carbon dioxide in the air", GREY)
    pl = box(c, 2.3, 4.6, 2.6, 0.9, "plants", YOUNG, True)
    mud = box(c, 6.6, 3.0, 1.9, 0.9, "mud", GREY)
    rock = box(c, 10.6, 1.4, 3.4, 0.9, "coal, oil, gas", OLD, True)
    arrow(c, [(1.7, 7.7), (1.7, 5.1)], colour=YOUNG, width=1.8)
    arrow(c, [(2.9, 5.1), (2.9, 7.7)], colour=YOUNG, width=1.8)
    words(c, 3.1, 6.6, ["the fast circle:", "1 to 100 years"], pos="right", colour=YOUNG)
    arrow(c, [(3.0, 4.1), (3.0, 3.0), (5.6, 3.0)], colour=GREY)
    words(c, 4.3, 2.65, "a small part")
    arrow(c, [(6.6, 2.5), (6.6, 1.4), (8.85, 1.4)], colour=GREY)
    words(c, 6.4, 0.95, "millions of years")
    arrow(c, [(9.4, 1.9), (9.4, 7.7)], colour=OLD, dash="dashed", width=1.8)
    words(c, 9.2, 4.9, ["the short cut:", "drills and mines"], pos="left")
    arrow(c, [(11.6, 1.9), (11.6, 7.7)], colour=OLD, width=0.8)
    words(c, 11.4, 6.2, ["the slow", "circle:", "millions", "of years"], pos="left")
