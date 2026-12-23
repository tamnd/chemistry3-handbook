"""S2, Chapter 3, fig:bck-lab-shapes-match. Three boxes on the left and three blocks of ice on the right, in another order."""

from _s2 import CM, WALL, Art, box, ground, page
from _s2_03 import ice, pot
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-lab-shapes-match", size=(FULL, 3.0), kind="drawing",
        alt="On the left stand three empty clear boxes, one over the other: a round one, a long one, and a thin high one. On the right lie three blocks of ice in "
            "another order: a long one, a thin high one, and a round one. The space between them is free for lines.")
def lab_shapes_match(c):
    page(c, FULL, 3.0)
    h = CM * 3.0 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, wall="#FFFFFF")
    a = Art(c)
    for x0, x1 in ((0.35, 4.35), (9.1, 13.1)):
        a.shape(box(x0, 0.35, x1, h - 0.3, 0.25), WALL, "#C9B99C", 1.2)
    for x, order, draw in ((2.35, ("cup", "box", "bowl"), 0), (11.05, ("bowl", "cup", "box"), 1)):
        y = 0.7
        for kind in order:
            s = 1.05
            (ice if draw else pot)(Art(c, (x, y), s), kind, **({} if draw else {"what": None}))
            y += {"cup": 2.95, "box": 1.65, "bowl": 1.85}[kind]
    for y in (1.75, 4.1, 6.1):
        a.dot((4.75, y), 0.12)
        a.dot((8.7, y), 0.12)
