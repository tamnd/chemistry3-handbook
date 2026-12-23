"""A1, Chapter 10, fig:bee-which-test. Two questions that tell the three causes of a bent line apart."""

from _a1_10 import ANALYTE, BLUE, STRUT, TITRANT, W, WRONG, cell, page, seen
from _a1_ideas import box, link

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a1-10-which-bend-test", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A tree with two questions. First: does twice the depth read the same as twice the concentration? If not, the dye has two forms. If yes: does a narrower slit make the line "
            "straighter? If yes, the band was too broad. If not, it is stray light.")
def test(c):
    page(c, FULL, 3.5)
    cell(c, 0.55, 6.5, 1.6, 1.5, seen(BLUE, 10))
    c.text((2.45, 7.25), STRUT + "or", color="mutedtext")
    cell(c, 2.75, 6.5, 0.8, 1.5, seen(BLUE, 10, 2.0))
    c.text((1.35, 6.15), STRUT + "2 cm", color="mutedtext")
    c.text((3.15, 6.15), STRUT + "twice the dye", pos="right", color="mutedtext")
    a = box(c, 8.0, 7.2, 5.2, 1.35, ["twice the depth, twice the", "dye: the same reading?"], ANALYTE, True)
    b = box(c, 4.9, 4.0, 4.5, 1.35, ["a narrower slit: does", "the line get straighter?"], ANALYTE, True)
    two = box(c, 11.1, 4.0, 3.4, 1.35, ["the dye", "has two forms"], WRONG)
    broad = box(c, 2.4, 0.95, 3.9, 1.35, ["the band", "is too broad"], TITRANT)
    light = box(c, 7.6, 0.95, 3.9, 1.35, ["there is", "stray light"], WRONG)
    link(c, a, b, "yes", side=-1)
    link(c, a, two, "no", side=1)
    link(c, b, broad, "yes", side=-1)
    link(c, b, light, "no", side=1)
