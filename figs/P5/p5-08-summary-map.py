"""P5, Chapter 8, fig:fcp-summary-map. From slow nuclei to a row of bands, and from the row to a bond and to a hill."""

from _p5_08 import FULL, JUMP, RIGHT, SHAKE, TURN, figure, page, say
from _p5_ideas import box, link

H = 3.1


@figure("p5-08-summary-map", size=(FULL, H), kind="drawing",
        alt="Six boxes with arrows. Slow nuclei: the arrow goes straight up. This leads to the overlap of two clouds, and squared it gives a row of bands. From the row, a sum of steps leads to the bond. From the row, neighbours lead to a smooth hill. The hill and the slope of the wall lead to the change of the bond.")
def draw(c):
    page(c, FULL, H)
    a = box(c, 1.75, 6.6, 3.1, 1.1, ["the nuclei", "are slow"], SHAKE)
    b = box(c, 6.7, 6.6, 3.1, 1.1, ["two clouds", "overlap"], TURN)
    d = box(c, 11.6, 6.6, 3.1, 1.1, ["a row", "of bands"], JUMP, strong=True)
    e = box(c, 11.6, 3.9, 3.1, 1.1, ["one smooth", "hill"], JUMP)
    g = box(c, 11.6, 1.2, 3.1, 1.1, ["the change", "of the bond"], RIGHT, strong=True)
    h = box(c, 3.2, 1.2, 3.1, 1.1, ["the energy", "of the bond"], RIGHT, strong=True)
    link(c, a, b, "straight up")
    link(c, b, d, "squared")
    link(c, d, e)
    say(c, 11.75, 5.45, "neighbours", color="mutedtext")
    say(c, 11.75, 5.05, "push", color="mutedtext")
    link(c, e, g, "the slope of the wall", side=-1)
    link(c, d, h, "a sum of steps to the end", side=-1, at=0.6)
