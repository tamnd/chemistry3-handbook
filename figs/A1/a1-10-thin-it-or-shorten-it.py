"""A1, Chapter 10, fig:bee-thin-or-short. A sample that is too dark is thinned, or it goes into a narrow cell."""

from _a1_10 import ANALYTE, STRUT, TEA, W, cell, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"
DARK = 2.3
assert abs(DARK / 5 - 0.46) < 1e-12
MM = DARK / TEA[1]                                                       # so many millimetres of strong tea are as dark


@figure("a1-10-thin-it-or-shorten-it", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="At the left a dark cell with an absorbance of 2.3. Above, one square of the sample and four of water give a pale cell of 1 cm with 0.46. Below, the same dark sample "
            "stands in a cell of 2 mm, and the absorbance is 0.46 as well.")
def ways(c):
    page(c, FULL, 2.9)
    dark, pale = seen(TEA, MM), seen(TEA, MM / 5)
    cell(c, 0.6, 2.5, 1.5, 2.6, dark)
    c.text((1.35, 2.1), STRUT + "1 cm")
    c.text((1.35, 5.5), STRUT + "2.3", color=ANALYTE)
    c.text((1.35, 1.45), STRUT + "too dark", color="mutedtext")
    c.arrow((2.5, 4.3), (4.3, 5.3), color="muted", width=1.1)
    c.arrow((2.5, 3.2), (4.3, 2.1), color="muted", width=1.1)
    for k in range(5):
        x = 4.75 + 0.62 * k
        c.polygon([(x, 5.0), (x + 0.55, 5.0), (x + 0.55, 5.8), (x, 5.8)], fill="#E3EEFB" if k else dark, color="#5B6472", width=0.8)
    c.text((5.02, 6.2), STRUT + "1 part")
    c.text((6.85, 6.2), STRUT + "4 parts of water")
    c.arrow((8.1, 5.4), (9.1, 5.4), color="muted", width=1.1)
    cell(c, 9.5, 4.1, 1.5, 2.6, pale)
    c.text((10.25, 3.7), STRUT + "1 cm")
    c.text((6.2, 1.6), STRUT + "nothing added", color="mutedtext")
    c.arrow((7.6, 1.9), (9.1, 1.9), color="muted", width=1.1)
    cell(c, 10.1, 0.75, 0.3, 2.6, dark)
    c.text((10.25, 0.35), STRUT + "2 mm")
    for y in (5.4, 1.9):
        c.text((11.6, y), STRUT + r"$A$ = 0.46", pos="right", color=ANALYTE)
