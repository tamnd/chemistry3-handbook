"""T3, Chapter 2, fig:hzx-summary-three-boxes. Thing, way, person, and the chapters that work on each."""

from _t3 import MASS, box, link, page, words
from chb.figlib import FULL, figure


@figure("t3-02-summary-three-boxes", size=(FULL, 2.8), kind="drawing",
        alt="Three boxes with two arrows between them: thing, way, person. Under the thing stand less of it, Chapters 3 and 5, "
            "another solvent, Chapter 4, less harmful, Chapter 9. Under the way stands it falls apart before it arrives, Chapter 8."
            " Under the person stands who may know and decide, Chapter 12. The box of the thing has a thick edge.")
def views(c):
    page(c, FULL, 2.8)
    a = box(c, 2.4, 5.8, 3.2, 1.3, ["thing"], colour=MASS, strong=True)
    b = box(c, 6.9, 5.8, 2.6, 1.1, ["way"])
    d = box(c, 11.3, 5.8, 2.6, 1.1, ["person"])
    link(c, a, b, width=1.5)
    link(c, b, d, width=1.5)
    c.rounded_rect(0.68, 5.03, 4.12, 6.57, 0.18, color=MASS, width=1.2)
    for x, y, t in ((2.4, 3.9, ["less of it:", "Chapters 3 and 5"]), (2.4, 2.5, ["another solvent:", "Chapter 4"]), (2.4, 1.1, ["less harmful:", "Chapter 9"]),
                    (6.9, 3.7, ["it falls apart", "before it arrives:", "Chapter 8"]), (11.3, 3.7, ["who knows,", "who decides:", "Chapter 12"])):
        words(c, x, y, t)
