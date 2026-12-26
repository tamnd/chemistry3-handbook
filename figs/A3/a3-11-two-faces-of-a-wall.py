"""A3, Chapter 11: two faces of a wall."""

from _a3_11 import ANALYTE, BLANK, GLASS, WATER, WRONG, ion, page, ring, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-two-faces-of-a-wall", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="A wall between two liquids. On the left there are ten blue positive ions with ten open partners, on the right there is "
            "one of each. Close to the wall there are minus signs on the left face and plus signs on the right face. An arrow for "
            "the push of the crowd points to the right, an arrow for the push of the voltage points to the left, and both have the "
            "same length.")
def two_faces_of_a_wall(c):
    page(c, FULL, 2.6)
    c.polygon([(0.4, 1.0), (6.4, 1.0), (6.4, 5.0), (0.4, 5.0)], fill=WATER, color=None, layer=0)
    c.polygon([(7.1, 1.0), (13.1, 1.0), (13.1, 5.0), (7.1, 5.0)], fill=WATER, color=None, layer=0)
    c.polygon([(6.4, 0.8), (7.1, 0.8), (7.1, 5.2), (6.4, 5.2)], fill=tint(GLASS, 0.6), color=GLASS, width=1.2, layer=1)
    plus = ((0.9, 4.5), (2.1, 3.9), (3.4, 4.5), (4.6, 4.1), (1.2, 2.9), (2.7, 2.7), (4.2, 2.8), (0.9, 1.5), (3.2, 1.5), (4.9, 1.6))
    minus = ((1.5, 3.7), (2.8, 4.4), (4.0, 3.6), (5.2, 4.6), (1.9, 2.1), (3.5, 2.1), (5.1, 2.6), (1.7, 1.4), (4.1, 1.5), (2.0, 3.0))
    for p in plus:
        ion(c, *p, 0.19)
    for p in minus:
        ring(c, *p, 0.15, BLANK)
    ion(c, 10.4, 3.4, 0.19)
    ring(c, 11.6, 2.2, 0.15, BLANK)
    for y in (1.5, 2.5, 3.5, 4.5):
        c.segment((6.02, y), (6.24, y), color=WRONG, width=1.8)
        c.segment((7.26, y), (7.52, y), color=ANALYTE, width=1.8)
        c.segment((7.39, y - 0.13), (7.39, y + 0.13), color=ANALYTE, width=1.8)
    c.arrow((5.3, 5.75), (8.2, 5.75), color=ANALYTE, width=1.8)
    words(c, 5.1, 5.75, "push of the crowd", ANALYTE, "left")
    c.arrow((8.2, 6.2), (5.3, 6.2), color=WRONG, width=1.8)
    words(c, 8.4, 6.2, "push of the voltage", WRONG, "right")
    words(c, 3.4, 0.55, "ten ions")
    words(c, 10.1, 0.55, "one ion")
