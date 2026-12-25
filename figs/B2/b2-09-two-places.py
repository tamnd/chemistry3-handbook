"""B2, Chapter 9: two places."""

from _b2_09 import GREY, INK, NITROGEN, OXYGEN, SECOND, page, phosphate, step, tint, words
from _b2_ideas import box, link
from chb.figlib import FULL, figure


@figure("b2-09-two-places", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="A mitochondrion on the left with steps 1 and 2 inside. Glutamate sets ammonium free, ammonium goes into carbamoyl "
            "phosphate, and ornithine becomes citrulline. Citrulline goes out through a gate in the inner membrane and ornithine "
            "comes in through it. Outside are steps 3, 4 and 5, over argininosuccinate and arginine back to ornithine, and urea "
            "leaves.")
def two_places(c):
    page(c, FULL, 2.85)
    c.rounded_rect(0.2, 0.3, 6.7, 6.6, 0.5, color=SECOND, width=1.6, fill=tint(SECOND, 0.95))
    words(c, 1.75, 6.85, "in the mitochondrion", SECOND)
    words(c, 10.0, 6.85, "outside, in the cell", GREY)
    a = box(c, 1.55, 5.7, 2.2, 0.7, "glutamate")
    b = box(c, 5.1, 5.7, 2.6, 0.7, "free ammonium", OXYGEN)
    d = box(c, 4.4, 3.95, 3.5, 0.7, "carbamoyl phosphate", NITROGEN)
    e = box(c, 4.9, 2.4, 1.9, 0.7, "citrulline", NITROGEN)
    f = box(c, 4.9, 0.95, 1.9, 0.7, "ornithine")
    link(c, a, b)
    link(c, b, d)
    link(c, d, e)
    c.path([(3.92, 0.95), (3.2, 0.95), (3.2, 2.4)], color="ink", width=0.9)
    c.arrow((3.2, 2.4), (3.9, 2.4), color="ink", width=0.9)
    step(c, 5.45, 4.75, 1)
    step(c, 3.2, 1.7, 2)
    g1 = box(c, 9.1, 2.4, 1.9, 0.7, "citrulline", NITROGEN)
    g2 = box(c, 9.1, 0.95, 1.9, 0.7, "ornithine")
    link(c, e, g1)
    link(c, g2, f)
    for y in (2.4, 0.95):
        for s in (-0.2, 0.2):
            c.segment((6.5, y + s), (6.9, y + s), color=INK, width=2.2)
    h = box(c, 9.1, 5.2, 3.2, 0.7, "argininosuccinate", SECOND)
    i = box(c, 12.2, 3.7, 1.8, 0.7, "arginine", SECOND)
    link(c, g1, h)
    link(c, h, i)
    c.path([(12.2, 3.3), (12.2, 0.95)], color="ink", width=0.9)
    c.arrow((12.2, 0.95), (10.1, 0.95), color="ink", width=0.9)
    step(c, 9.1, 3.75, 3)
    step(c, 11.3, 4.45, 4)
    step(c, 12.2, 2.1, 5)
    c.arrow((12.2, 0.95), (12.2, 0.55), color=NITROGEN, width=1.4)
    words(c, 12.2, 0.3, "urea", NITROGEN)
