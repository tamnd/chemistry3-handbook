"""F2, Chapter 12, fig:nbk-check-gaps. A page with five gaps for the check question."""

from _f2_12 import hand, page

from chb.figlib import figure

SPOON, COUNT = 4.1, 24
assert round(SPOON * COUNT, 1) == 98.4
LINES = ["Wed 6 May 2026", "Aim: how much sugar does a glass of water take up?", "15:05  tap water into a small glass, weighed it", "15:10  sugar in with the spoon, stirred until it was gone,",
         "then the next spoon, and so on", "15:50  after 24 spoons some sugar stayed on the floor", "one spoon of sugar: 4.1", "so the glass took 98.4 g"]


@figure("f2-12-check-find-the-gaps", size=(4.25, 4.2 / 2.54), kind="drawing", alt="A page by hand with eight lines. " + ". ".join(LINES) + ".")
def find_the_gaps(c):
    c.view(0, 10.8, 0, 4.2)
    line = page(c, 0.05, 0.1, 10.7, 4.15, step=0.47)
    for i, s in enumerate(LINES):
        hand(c, 0.35, line(i), s)
