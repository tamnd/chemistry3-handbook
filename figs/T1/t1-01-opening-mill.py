"""T1, Chapter 1. The photograph that opens the volume: a sugar mill behind a field."""

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("t1-01-opening-mill", size=(FULL, 3.6), kind="photograph",
        alt="A sugar mill behind a green field, under a blue sky. A tall round chimney stands in the middle, with halls of grey sheet metal, pipes, tanks and yellow machines with long arms beside it.")
def way(c):
    photo.show(c, photo.read("photos/sugar-mill-alma"), width=13.4)
