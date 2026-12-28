"""T3, Chapter 5, fig:cbr-look-here. A reagent has a straight arrow, and a catalyst has a round one."""

from _t3 import GONE, MASS, ROUND, arrow, box, page, words
from _t3_05 import ring

from chb.figlib import figure


@figure("t3-05-look-here-first", size=(5.3, 2.4), kind="story",
     alt="Two equations as pictures. In the first a reagent comes in by a straight arrow beside the starting material and leaves as something else, with a bar at the end. In the second oxygen goes in and water goes out, and above the arrow a violet circle with a double head shows a catalyst that comes back.")
def look(c):
    page(c, 5.3, 2.4)
    for x, t in ((3.4, "used up"), (10.1, "comes back")):
        words(c, x, 5.7, t)
        a = box(c, x - 2.3, 2.9, 1.5, 0.9, "start", MASS)
        b = box(c, x + 2.3, 2.9, 1.5, 0.9, "product", MASS)
        arrow(c, [(x - 1.5, 2.9), (x + 1.5, 2.9)], width=1.6)
    c.segment((6.75, 0.4), (6.75, 5.7), color="light", width=0.8)
    x = 3.4
    arrow(c, [(x - 1.3, 4.5), (x - 1.3, 3.6), (x - 0.4, 2.95)], colour=GONE)
    words(c, x - 1.3, 4.75, "reagent", colour=GONE)
    arrow(c, [(x + 0.3, 2.85), (x + 1.1, 2.1), (x + 1.1, 1.3)], "gone")
    words(c, x + 1.1, 0.9, "something else", colour=GONE)
    x = 10.1
    ring(c, x, 3.85, 0.75, 250, -70, arrow="->")
    words(c, x, 3.85, "metal", colour=ROUND)
    arrow(c, [(x - 1.3, 1.2), (x - 1.3, 2.0), (x - 0.5, 2.8)])
    words(c, x - 1.3, 0.9, "a light carrier")
    arrow(c, [(x + 0.4, 2.8), (x + 1.2, 2.0), (x + 1.2, 1.3)], "gone")
    words(c, x + 1.3, 0.9, "water", colour=GONE)
