"""E3, Chapter 9, fig:nos-two-doors. The two ways of the air to the patch of nerve cells."""

from _e3_09 import FULL, GREY, HOT, NERVE, SMELL, ball, figure, head, lines, page, way


@figure("e3-09-two-doors-to-the-nose", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A head cut from the side. One arrow goes from outside through the nostril to a patch at the roof of the nose. A second arrow "
            "goes from the food in the mouth to the throat, up behind the palate and to the same patch.")
def doors(c):
    page(c, FULL, 2.7)
    at = head(c, 4.1, 0.25, 1.05)
    way(c, at, [(-1.1, 2.75), (-0.2, 2.75), (0.35, 3.0), (0.75, 3.6), (1.15, 4.2), (1.6, 4.5)], SMELL)
    way(c, at, [(1.7, 2.42), (2.4, 2.4), (2.85, 2.2), (3.08, 2.75), (2.95, 3.6), (2.5, 4.15), (1.95, 4.48)], HOT)
    for x, y in ((1.2, 2.42), (1.45, 2.52), (1.75, 2.47)):
        ball(c, *at((x, y)), 0.075)
    for x, y in ((-1.2, 3.1), (-0.8, 2.5), (-0.5, 3.05)):
        ball(c, *at((x, y)), 0.075)
    lines(c, 1.55, 4.3, ("the front door:", "you breathe in"), SMELL)
    lines(c, 11.6, 3.0, ("the back door:", "you breathe out"), HOT)
    c.segment((10.1, 2.95), at((3.1, 2.75)), color=GREY, width=0.8)
    lines(c, 11.6, 5.35, ("patch with", "nerve cells"), NERVE)
    c.segment((10.4, 5.3), at((2.25, 4.62)), color=GREY, width=0.8)
    lines(c, 1.55, 1.6, ("food in", "the mouth"))
    c.segment((2.5, 1.65), at((1.1, 2.38)), color=GREY, width=0.8)
