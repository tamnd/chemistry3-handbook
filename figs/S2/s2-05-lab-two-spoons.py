"""S2, Chapter 5, fig:stm-lab-two-spoons. The sheet of the lab: the two spoons, at the start and after the count to twenty."""

from _s2 import CM, INK, Art, box, oval, page, tube

from chb.figlib import FULL, figure

COLOURS = "real"


def empty(a):
    """The outline of a spoon that lies, 4 units long, to draw on."""
    a.shape(tube([(1.3, 0), (3.3, 0)], 0.24, 0.34), "#FFFFFF", INK, 1.5)
    a.shape(oval((0.65, 0), 0.85, 0.62), "#FFFFFF", INK, 1.5)


@figure("s2-05-lab-two-spoons", size=(FULL, 2.7), kind="drawing",
        alt="A sheet with four empty spoons to draw on. The two columns have the words cold and not cold. The two rows have the words now and after twenty.")
def lab_two_spoons(c):
    page(c, FULL, 2.7)
    a, w, h = Art(c), CM * FULL, CM * 2.7
    a.shape(box(0.05, 0.05, w - 0.05, h - 0.05, 0.2), "#FFFFFF", "#5B6472", 1.4)
    for x in (3.2, 8.3):
        a.stroke([(x, 0.3), (x, h - 0.3)], "#A9BBD6", 1.4, soft=False)
    for y in (2.75, 5.35):
        a.stroke([(0.3, y), (w - 0.3, y)], "#A9BBD6", 1.4, soft=False)
    a.word((5.75, 6.0), "cold")
    a.word((10.8, 6.0), "not cold")
    a.word((1.65, 4.05), "now")
    a.word((1.65, 1.55), "after 20")
    for x in (3.75, 8.85):
        for y in (4.05, 1.55):
            empty(Art(c, (x, y), 1.15))
