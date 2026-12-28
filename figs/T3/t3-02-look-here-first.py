"""T3, Chapter 2, fig:hzx-look-here-first. Thing, way, person, and one arrow that is cut."""

from _t3 import GREY, RIGHT, WRONG, box, cross, link, page, words
from chb.figlib import FULL, figure


@figure("t3-02-look-here-first", size=(FULL, 2.1), kind="drawing",
        alt="Two rows of three boxes: thing, way, person. In the upper row two arrows join the boxes, and the person is reached. In"
            " the lower row a red cross lies on the arrow between way and person, and the words say that nothing arrives.")
def views(c):
    page(c, FULL, 2.1)
    for y, cut in ((4.0, False), (1.5, True)):
        a = box(c, 1.9, y, 2.4, 1.1, ["thing"], strong=True)
        b = box(c, 6.0, y, 2.4, 1.1, ["way"], strong=True)
        d = box(c, 10.1, y, 2.4, 1.1, ["person"], strong=True)
        link(c, a, b, width=1.4)
        link(c, b, d, width=1.4)
        if cut:
            cross(c, 8.05, y, 0.28, width=2.2)
        words(c, 11.55, y, ["nothing", "arrives"] if cut else ["it", "arrives"], pos="right", colour=RIGHT if cut else WRONG)
    words(c, 1.9, 2.75, "what it can do", colour=GREY)
    words(c, 6.0, 2.75, "how it travels", colour=GREY)
    words(c, 10.1, 2.75, "who, and how long", colour=GREY)
