"""T3, Chapter 2, fig:hzx-name-the-job. Five substances, their jobs and what else could do each job."""

from _t3 import BACK, GONE, GREY, MASS, page, words
from _t3_02 import rect
from chb.figlib import FULL, figure


@figure("t3-02-name-the-job", size=(FULL, 3.3), kind="drawing",
        alt="A table with three columns: the substance, its job, what else could do it. The solvent in a paint lets the paint flow "
            "and then leaves: water. The coating of a pan keeps the egg from sticking: a little fat. The bright dye on a cable says"
            " which wire is the earth: a shape. The preserver in a cream keeps it good for two years: a smaller pack. The foam in a"
            " shampoo shows where the hand has been: nothing. The last three need no new substance and stand in a grey field.")
def views(c):
    page(c, FULL, 3.3)
    R = [("solvent in a paint", "lets it flow, then leaves", "water", 0), ("coating of a pan", "keeps the egg from sticking", "a little fat", 0), ("bright dye on a cable", "says: this one is the earth", "a shape to feel", 1),
         ("preserver in a cream", "keeps it good for two years", "a smaller pack", 1), ("foam in a shampoo", "shows where the hand was", "nothing", 1)]
    for x, t in ((0.5, "the substance"), (4.5, "its job"), (9.9, "what else?")):
        words(c, x, 7.75, t, pos="right", colour=GREY)
    c.segment((0.4, 7.35), (13.1, 7.35), color="ink", width=1.2)
    for i, (a, b, d, none) in enumerate(R):
        y = 6.7 - 1.3 * i
        if none:
            rect(c, 9.7, y - 0.5, 13.1, y + 0.5, None, MASS, 0.75, 0, layer=BACK)
        words(c, 0.5, y, a, pos="right", colour=GONE)
        words(c, 4.5, y, b, pos="right")
        words(c, 9.9, y, d, pos="right", colour=MASS if none else "ink")
        if i < 4:
            c.segment((0.4, y - 0.65), (13.1, y - 0.65), color="light", width=0.8)
