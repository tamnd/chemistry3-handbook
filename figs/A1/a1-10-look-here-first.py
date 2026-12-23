"""A1, Chapter 10, fig:bee-look-here. The strip of the volume with one field lit, and one thin slice inside it."""

from _a1 import strip
from _a1_10 import STRUT, TEA, W, beam, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a1-10-look-here-first", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="The strip with the seven verbs of an analysis, and measure is lit. Below it a broad beam of light goes into a thin slice of a brown liquid, and a "
            "narrower beam comes out.")
def look(c):
    page(c, FULL, 1.85)
    at = strip(c, 0.1, W - 0.35, 4.05, lit=("measure",), h=0.8)
    x = at["measure"]
    c.segment((x - 0.75, 3.6), (4.6, 2.65), color="light", width=0.8)
    c.segment((x + 0.75, 3.6), (9.9, 2.65), color="light", width=0.8)
    beam(c, 4.6, 7.0, 1.6, 1.5)
    beam(c, 7.5, 9.9, 1.6, 0.75)
    c.polygon([(7.0, 0.65), (7.5, 0.65), (7.5, 2.55), (7.0, 2.55)], fill=seen(TEA, 40), color="#5B6472", width=0.9)
    c.text((5.8, 1.6), STRUT + "light goes in")
    c.text((8.75, 1.6), STRUT + "less light")
    c.text((7.25, 0.28), STRUT + "one slice")
