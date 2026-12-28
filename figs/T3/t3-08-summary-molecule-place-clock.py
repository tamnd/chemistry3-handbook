"""T3, Chapter 8, fig:dgr-summary-molecule-place-clock. Three things on three soils: a soap, a bag and a pipe, each with its molecule, its place and its clock."""

from _t3 import FILL, GREY, RIGHT, WATER, page, tint, words
from _t3_08 import clock, tail

from chb.figlib import FULL, figure


@figure("t3-08-summary-molecule-place-clock", size=(FULL, 3.2), kind="drawing",
        alt="A table with three rows and three columns named the molecule, the place and the clock. Soap: a straight tail, a river "
            "with air, gone in days. Bag: a chain with weak places, a heap of hot compost and not a cold field, gone in months. "
            "Pipe: a chain without a weak place, a street, must last 80 years.")
def views(c):
    page(c, FULL, 3.2)
    X = (3.7, 7.9, 11.6)
    for x, t, ink in zip(X, ("the molecule", "the place", "the clock"), (RIGHT, WATER, GREY)):
        words(c, x, 7.6, t, colour=ink)
    c.segment((0.4, 7.1), (13.1, 7.1), color="light", width=0.9)
    for k, (name, place, time, part) in enumerate((("a soap", "a river with air", "days", 0.1), ("a bag", "hot compost, no field", "months", 0.4), ("a pipe", "under a street", "80 years", 0.97))):
        y = 6.05 - 2.05 * k
        words(c, 0.4, y, name, pos="right")
        pts = tail(c, 2.2, y, 11, step=0.3, rise=0.1, width=1.5)
        if k == 0:
            c.circle(pts[-1], 0.2, fill=tint(RIGHT, 0.5), color=RIGHT, layer=FILL)
        if k == 1:
            for i in (2, 5, 8):
                c.circle(pts[i], 0.2, fill=tint(RIGHT, 0.5), color=RIGHT, layer=FILL)
        words(c, X[1], y, place)
        clock(c, 10.8, y, 0.55, part)
        words(c, 11.6, y, time, pos="right")
        if k < 2:
            c.segment((0.4, y - 1.02), (13.1, y - 1.02), color="light", width=0.9)
    c.circle((2.3, 0.45), 0.17, fill=tint(RIGHT, 0.5), color=RIGHT)
    words(c, 2.65, 0.45, "a place where life can begin", pos="right", colour=RIGHT)
