"""S15, Chapter 1, fig:gra-three-cubes. Water, aluminium and gold, 1 cubic centimetre each, on scales. Densities: Robie and others (1995)."""

from _s15 import GREY, MARK, STRUT, WATER, page, pocket_scale
from _s15_01b import cube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s15-01-three-cubes", size=(FULL, 1.6), kind="drawing",
        alt="Three cubes of the same size, each on its own scale. Water in a thin box: 1.00 g. Aluminium: 2.70 g. Gold: 19.3 g. An arrow at the first cube says 1 cm for its edge.")
def cubes(c):
    page(c, FULL, 1.6)
    for x, words, name, colour in ((2.4, "1.00 g", "water", WATER), (6.75, "2.70 g", "aluminium", "#8A9099"), (11.1, "19.3 g", "gold", "#D4A017")):
        top = pocket_scale(c, x, 0.8, words, 2.7)
        cube(c, x - 0.58, top, 1.0, colour)
        if name == "water":
            c.path([(x - 0.63, top + 0.97), (x - 0.63, top), (x + 0.47, top), (x + 0.47, top + 0.97)], color=GREY, width=1.3)
            c.arrow((x - 0.95, top + 0.5), (x - 0.95, top + 1.0), color=MARK, width=0.8)
            c.arrow((x - 0.95, top + 0.5), (x - 0.95, top), color=MARK, width=0.8)
            c.text((x - 1.05, top + 0.5), "1 cm", pos="left", color=MARK)
        c.text((x, 0.4), STRUT + name)
