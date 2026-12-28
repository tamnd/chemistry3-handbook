"""T2, Chapter 12, fig:mbr-unmixing-backwards. Two gases mix by themselves, and to unmix them takes at least the work that the mixing could have given."""

from _t2 import HEAT, MARK, STILL, WATER, page, words
from _t2_01 import rect
from _t2_12 import SALT, scatter

from chb.figlib import FULL, figure


@figure("t2-12-unmixing-backwards", size=(FULL, 2.7), kind="particles",
        alt="On the left a box with a wall, blue particles on one side and red ones on the other. On the right the same box without "
            "the wall and all particles mixed. The upper arrow to the right says that it happens by itself. The lower arrow back "
            "says that work from outside is needed.")
def views(c):
    page(c, FULL, 2.7)
    rect(c, 0.5, 1.6, 4.7, 5.2, width=1.2)
    c.segment((2.6, 1.6), (2.6, 5.2), color=STILL, width=2.0)
    rect(c, 8.8, 1.6, 13.0, 5.2, width=1.2)
    for i, p in enumerate(scatter(3, 0.75, 1.85, 2.35, 4.95, 16, 0.42)):
        c.circle(p, 0.13, fill=WATER, color=WATER, layer=MARK)
    for i, p in enumerate(scatter(4, 2.85, 1.85, 4.45, 4.95, 16, 0.42)):
        c.circle(p, 0.13, fill=SALT, color=SALT, layer=MARK)
    for i, p in enumerate(scatter(9, 9.05, 1.85, 12.75, 4.95, 32, 0.45)):
        ink = WATER if i % 2 else SALT
        c.circle(p, 0.13, fill=ink, color=ink, layer=MARK)
    c.arrow((5.0, 4.3), (8.5, 4.3), color="ink", width=1.4)
    words(c, 6.75, 5.0, "by itself")
    c.text((6.75, 4.62), r"\strut $G$ falls by 1.7 kJ", color="mutedtext")
    c.arrow((8.5, 2.6), (5.0, 2.6), color=HEAT, width=1.4)
    words(c, 6.75, 2.2, "with work from outside,", colour=HEAT)
    words(c, 6.75, 1.8, "at least 1.7 kJ", colour=HEAT)
    words(c, 2.6, 5.75, "each gas in its half")
    words(c, 10.9, 5.75, "mixed")
    words(c, 6.75, 0.8, "one mole in all, at 25 °C", colour="mutedtext")
