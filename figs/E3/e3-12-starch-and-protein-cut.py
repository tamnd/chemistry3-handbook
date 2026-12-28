"""E3, Chapter 12, fig:mbc-cut. What the enzymes of the mould cut, and what is left."""

from _e3_12 import (
    BACK,
    FULL,
    PROTEIN,
    SOY,
    SUGAR,
    WATER,
    arrow,
    ball,
    drop,
    figure,
    hexagon,
    page,
    scissors,
    words,
)


@figure("e3-12-starch-and-protein-cut", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two rows. Above, a chain of eight hexagons is starch. An enzyme cuts it, and at the right single hexagons lie apart. "
            "Below, a chain of nine balls is a protein. Another enzyme cuts it, and at the right single balls lie apart. One of "
            "them is marked as glutamic acid.")
def starch_and_protein_cut(c):
    page(c, FULL, 2.5)
    words(c, 2.9, 5.95, "starch", color=SUGAR)
    for k in range(8):
        if k:
            c.segment((0.5 + 0.68 * (k - 1), 4.9), (0.5 + 0.68 * k, 4.9), color=SUGAR, width=1.4, layer=BACK)
        hexagon(c, 0.5 + 0.68 * k, 4.9, 0.26)
    scissors(c, 3.24, 5.37, 0.24, 270)
    words(c, 2.9, 4.2, "the cutter: amylase", color="mutedtext")
    words(c, 2.9, 2.75, "protein", color=PROTEIN)
    pts = [(0.45 + 0.6 * k, 1.75 + 0.18 * (-1) ** k) for k in range(9)]
    c.path(pts, color=PROTEIN, width=1.4, layer=BACK)
    for k, (x, y) in enumerate(pts):
        ball(c, x, y, SOY if k == 5 else PROTEIN, 0.2)
    scissors(c, 2.55, 2.28, 0.24, 270)
    words(c, 2.9, 0.95, "the cutter: protease", color="mutedtext")
    for y in (4.9, 1.75):
        arrow(c, (5.9, y), (7.5, y))
        drop(c, 6.35, y + 0.3, 0.12)
        drop(c, 6.9, y + 0.3, 0.12)
    for x, y in ((8.4, 5.3), (9.2, 4.75), (10.0, 5.35), (10.8, 4.75), (11.6, 5.3), (12.4, 4.8), (8.5, 4.4), (12.95, 5.45)):
        hexagon(c, x, y, 0.26)
    words(c, 10.7, 4.05, "single sugars", color=SUGAR)
    for k, (x, y) in enumerate(((8.3, 2.1), (9.0, 1.5), (9.6, 2.2), (10.3, 1.55), (11.0, 2.1), (11.7, 1.5), (12.3, 2.15), (12.9, 1.6), (8.3, 1.3))):
        ball(c, x, y, SOY if k == 4 else PROTEIN, 0.2)
    words(c, 11.0, 2.75, "glutamic acid", color=SOY)
    words(c, 10.7, 0.85, "single amino acids", color=PROTEIN)
    words(c, 6.62, 0.45, "each cut takes one water", color=WATER)
