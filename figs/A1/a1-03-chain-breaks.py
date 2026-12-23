"""A1, Chapter 3, fig:std-breaks. The same chain with one guess in it. Three results agree, and all of them lean on the guess."""

from _a1_03 import BASE, GREY, SALT, STRUT, WRONG, cross, page, tint
from _a1_ideas import box, link

from chb.figlib import FULL, figure


@figure("a1-03-chain-breaks", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="Three results on the left, 497, 498 and 497 milligrams, lean on one bottle of base. The link from the bottle to the phthalate is broken with a red "
            "cross. The phthalate, the certificate and the units on the right stand without a link to the left.")
def breaks(c):
    page(c, FULL, 1.75)
    c.rounded_rect(0.05, 0.75, 5.95, 3.95, 0.2, fill=tint(WRONG, 0.93), color=None)
    b = box(c, 4.75, 2.35, 2.0, 1.15, ("the base,", "``0.1''"), colour=BASE)
    for y, t in ((3.35, "497 mg"), (2.35, "498 mg"), (1.35, "497 mg")):
        link(c, box(c, 1.2, y, 1.7, 0.68, t, colour=GREY), b, width=1.3)
    s = box(c, 7.9, 2.35, 1.95, 1.15, ("the", "phthalate"), colour=SALT)
    p = box(c, 10.25, 2.35, 1.75, 1.15, ("its", "certificate"), colour=SALT)
    u = box(c, 12.45, 2.35, 1.6, 1.15, ("the", "units"), colour="#0F6868")
    link(c, s, p, width=1.5)
    link(c, p, u, width=1.5)
    c.segment((5.8, 2.35), (6.85, 2.35), color=WRONG, width=1.3, dash="dashed")
    cross(c, 6.32, 2.35, 0.24, width=2.4)
    c.text((6.35, 3.25), STRUT + "a guess", color=WRONG)
    c.text((3.0, 0.4), STRUT + "guesses, and they agree", color=WRONG)
    c.text((10.2, 0.4), STRUT + "in order, and nobody asked them", color="mutedtext")
