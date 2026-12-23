"""A1, Chapter 10, fig:bee-blank. A cell with the solvent and a cell with the sample, and what each of them takes from the light."""

import math

from _a1_10 import ANALYTE, BLUE, EDGE, STRUT, W, beam, cell, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"
BLANK, SAMPLE = 0.88925, 0.50060                                          # the two lights of the example, dichromate at 235 nm
T = SAMPLE / BLANK
assert f"{100 * T:.1f}" == "56.3" and f"{-math.log10(T):.4f}" == "0.2495"
HIGH, WALL = 1.25, math.sqrt(BLANK)


@figure("a1-10-cuvette-and-blank", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Two rows. Above, light goes through a cell with everything except the dye, and 88.9 percent come out. Below, light goes through the same cell with the sample, and 50.1 "
            "percent come out. At the right, the quotient of the two is 56.3 percent, and it belongs to the dye.")
def blank(c):
    page(c, FULL, 2.8)
    for y, light, colour, words, name in ((5.25, BLANK, "#E3EEFB", r"88.9\,\%", "blank"), (2.0, SAMPLE, seen(BLUE, 16), r"50.1\,\%", "sample")):
        c.text((0.1, y + 1.2), STRUT + name, pos="right", color="mutedtext")
        beam(c, 0.5, 3.6, y, HIGH)
        cell(c, 3.6, y - 1.1, 1.6, 2.4, colour, 0.9)
        for x in (3.6, 5.1):
            c.polygon([(x, y - 1.1), (x + 0.1, y - 1.1), (x + 0.1, y + 1.3), (x, y + 1.3)], fill="#C6D3DF", color=EDGE, width=0.5)
        beam(c, 3.7, 5.1, y, HIGH * WALL, HIGH * light / WALL)
        beam(c, 5.2, 8.3, y, HIGH * light)
        c.text((1.9, y), STRUT + r"100\,\%")
        c.text((6.9, y), STRUT + words)
        c.arrow((3.45, y + 0.75), (2.85, y + 1.2), color="#A9790A", width=0.9)
    c.text((4.4, 3.72), STRUT + "wall, water, wall", color="mutedtext")
    c.text((4.4, 0.45), STRUT + "wall, water, dye, wall", color="mutedtext")
    c.path([(8.5, 5.25), (8.95, 5.25), (8.95, 2.0), (8.5, 2.0)], color="muted", width=1.0)
    c.arrow((8.95, 3.63), (9.55, 3.63), color="muted", width=1.0)
    c.text((11.4, 4.3), STRUT + r"$\dfrac{50.1}{88.9} = 56.3\,\%$", color=ANALYTE)
    c.text((11.4, 3.2), STRUT + "belongs to the dye", color=ANALYTE)
