"""E1, Chapter 3, fig:tee-four-actors. Four actors from the sweet to the hole, and what breaks each step."""

from _e1 import page
from _e1_03 import ACID, CALCIUM, FILM, STRUT
from _e1_ideas import box, link

from chb.figlib import FULL, figure


@figure("e1-03-sugar-is-not-the-acid", size=(FULL, 1.75), kind="map",
        alt="A chain of four boxes: sugar, bacteria in the film, acid, mineral of the tooth. Under the first arrow stands: fewer times a day. Under the second: brush the "
            "film away. Under the third: saliva and fluoride.")
def chain(c):
    page(c, FULL, 1.75)
    names = ((1.35, "sugar", "food", "#B45309"), (4.95, "bacteria", "in the film", FILM), (8.55, "acid", "lactic acid", ACID), (12.1, "mineral", "of the tooth", CALCIUM))
    b = [box(c, x, 3.2, 2.0, 1.1, [n, s], colour, strong=True) for x, n, s, colour in names]
    for p, q, w in ((b[0], b[1], "feeds"), (b[1], b[2], "make"), (b[2], b[3], "takes")):
        link(c, p, q, w)
    for x, s, t in ((3.15, "fewer times", "a day"), (6.75, "brushing takes", "the film away"), (10.35, "saliva and", "fluoride")):
        c.segment((x - 0.16, 3.04), (x + 0.16, 3.36), color=ACID, width=1.4)
        c.path([(x, 2.85), (x, 1.75)], color="muted", width=0.7, dash="dotted")
        c.text((x, 1.45), STRUT + s)
        c.text((x, 1.03), STRUT + t)
    c.text((6.73, 0.3), STRUT + "what breaks the chain", color="mutedtext")
