"""S15, Chapter 1, fig:gra-problem-screws. The numbers for the problem with the box of screws."""

from _s15 import GREY, page, pocket_scale
from _s15_01b import screw

from chb.figlib import WIDE, figure, tint

EMPTY, FIVE, FULL_BOX = 40, 20, 640                # g
assert (FULL_BOX - EMPTY) / (FIVE / 5) == 150


@figure("s15-01-problem-screws", size=(WIDE, 1.75), kind="drawing",
        alt="Three scales. An empty box: 40 g. Five screws: 20 g. The full box: 640 g.")
def three(c):
    page(c, WIDE, 1.75)
    for x, words, name in ((1.8, "40 g", "empty box"), (5.4, "20 g", "five screws"), (9.0, "640 g", "full box")):
        top = pocket_scale(c, x, 0.8, words, 2.6)
        c.text((x, 0.4), name)
        if name == "five screws":
            for k in range(5):
                screw(c, x - 0.8 + 0.4 * k, top, 0.95, GREY)
            continue
        if name == "full box":
            for k in range(7):
                screw(c, x - 0.75 + 0.25 * k, top + 0.75, 0.95, GREY)
        c.path([(x - 0.95, top + 1.3), (x - 0.95, top), (x + 0.95, top), (x + 0.95, top + 1.3)], width=1.1, closed=False, fill=tint("#A16207", 0.8))
