"""M3, Chapter 9, fig:lum-square. Four small squares have together the resistance of one."""

from _m3_09 import BACK, ELECTRON, FILL, GLASS, METAL, page, ray, rect, words

from chb.figlib import FULL, figure

H = 2.35
COLOURS = "real"


def sheet(c, x, y, s, n, word):
    """A square of n times n small squares of the size s, with a metal strip on both sides and a current from left to right."""
    w = n * s
    for i in range(n):
        for j in range(n):
            rect(c, x + i * s, y + j * s, x + (i + 1) * s, y + (j + 1) * s, colour="#5B8FA3", width=0.9, fill=GLASS, layer=BACK)
            words(c, x + (i + 0.5) * s, y + (j + 0.5) * s, word)
    for u in (x - 0.16, x + w):
        rect(c, u, y, u + 0.16, y + w, colour=METAL, width=0.8, fill="#B8860B", layer=FILL)
    ray(c, [(x - 1.0, y + w / 2), (x - 0.2, y + w / 2)], colour=ELECTRON, width=2.0)
    ray(c, [(x + w + 0.2, y + w / 2), (x + w + 1.0, y + w / 2)], colour=ELECTRON, width=2.0)


@figure("m3-09-square-of-a-film", size=(FULL, H), kind="drawing",
        alt="Left one small square of a film between two metal strips, with a resistance of 74 ohms. Right a square with twice the edge, made of four such squares, two in a row and two rows side by side. A row has "
            "148 ohms, and two rows beside each other have 74 ohms again.")
def square(c):
    page(c, FULL, H)
    sheet(c, 1.4, 2.3, 1.55, 1, "74 Ω")
    sheet(c, 6.1, 1.55, 1.55, 2, "74 Ω")
    words(c, 2.18, 0.45, "one square: 74 Ω")
    words(c, 7.65, 0.45, "four squares: 74 Ω again")
    words(c, 10.45, 4.5, ["in a row: 148 Ω;", "two rows side by", "side: half of it"], pos="right", gap=0, colour="mutedtext")
    words(c, 0.4, 4.9, "current", pos="right", gap=0, colour=ELECTRON)
