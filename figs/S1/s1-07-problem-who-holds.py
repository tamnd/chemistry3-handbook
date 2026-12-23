"""S1, Chapter 7, fig:stk-problem-who-holds. Problem: who holds the magnet?"""

from _s1 import Art, ground, hand, page, person, shadow, teddy
from _s1_07 import magnet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-problem-who-holds", size=(FULL, 2.7), kind="story",
        alt="Teddy sits on the left. The grandfather stands in the middle with the big grey magnet in his hands. Mai stands on the right and points at it.")
def problem_who_holds(c):
    page(c, FULL, 2.7)
    ground(c, 0, 0, 13.46, 6.86, floor=1.4)
    for x, w in ((2.6, 1.7), (6.8, 1.2), (10.9, 0.9)):
        shadow(Art(c, (x, 0.7)), w)
    teddy(c, (2.6, 0.7), 0.62, left=(-1.5, 1.6), right=(1.5, 1.6))
    g = person(c, "grandfather", (6.8, 0.65), 0.62, left=(-0.75, 2.6), right=(0.75, 2.6), look=(0.8, -0.3))
    magnet(g.sub((0, 2.6), 0.78))
    hand(g, "grandfather", (-0.72, 2.55))
    hand(g, "grandfather", (0.75, 2.55))
    person(c, "mai", (10.9, 0.65), 0.62, left=(-1.9, 3.6), right=(1.0, 2.0), look=(-1, 0))
