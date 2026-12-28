"""E3, Chapter 9, fig:nos-cold. With a cold both ways to the patch are closed, and the tongue works on."""

from _e3_09 import (
    FULL,
    GREY,
    HOT,
    NERVE,
    SMELL,
    TASTE,
    ball,
    cross,
    figure,
    head,
    lines,
    page,
    way,
)


@figure("e3-09-cold-closes-the-second-door", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="The same head with a cold. The upper part of the nose is full. The arrow from outside ends at the nostril and the arrow from "
            "the mouth ends behind the palate. Both have a cross. No molecule is at the patch.")
def cold(c):
    page(c, FULL, 2.7)
    at = head(c, 4.1, 0.25, 1.05, cold=True)
    way(c, at, [(-1.1, 2.75), (-0.5, 2.72), (0.05, 2.88)], SMELL)
    way(c, at, [(1.7, 2.42), (2.4, 2.4), (2.85, 2.2), (3.1, 2.7), (3.08, 3.2)], HOT)
    cross(c, *at((0.42, 3.22)), 0.17)
    cross(c, *at((2.98, 3.6)), 0.17)
    for x, y in ((1.2, 2.42), (1.45, 2.52), (1.75, 2.47), (3.1, 1.6), (3.12, 2.1)):
        ball(c, *at((x, y)), 0.075)
    lines(c, 1.55, 4.3, ("the front door", "is closed"), SMELL)
    lines(c, 11.6, 3.0, ("the back door", "is closed too"), HOT)
    c.segment((10.2, 3.05), at((3.22, 3.5)), color=GREY, width=0.8)
    lines(c, 11.6, 5.35, ("nothing gets", "to the patch"), NERVE)
    c.segment((10.4, 5.3), at((2.25, 4.62)), color=GREY, width=0.8)
    lines(c, 1.55, 1.6, ("the tongue", "works on"), TASTE)
    c.segment((2.6, 1.65), at((1.0, 1.75)), color=GREY, width=0.8)
