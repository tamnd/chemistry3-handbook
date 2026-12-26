"""M1, Chapter 11, fig:tac-natta. Three steps of the work in Milan, from the Nobel lecture of Giulio Natta: a mixture, its two parts, and a repeat of 6.5 angstrom in the X-ray picture of one of them."""

import math

from _m1_11 import CRYSTAL, GREY, LOOSE, lines, page, panel, rows, walk, words
from chb.figlib import FULL, figure


@figure("m1-11-natta-1954", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Three panels. Left: a lump with straight and tangled lines mixed. Middle: tangled lines in one dish and straight ones in another dish. Right: rows of spots on a dark ground with a mark of 6.5 angstrom.")
def natta_1954(c):
    page(c, FULL, 2.9)
    for k, title in enumerate(("1. A mixture", "2. Two sorts", "3. An X-ray picture")):
        panel(c, 0.1 + 4.45 * k, 0.15, 4.4 + 4.45 * k, 6.5, k=0.97)
        words(c, 0.2 + 4.45 * k, 6.95, title, pos="right")
    for k, (x, y) in enumerate(((0.6, 3.0), (1.4, 5.3), (0.6, 4.4), (1.5, 3.9))):
        c.path(walk(14, (x, y), 0.2, 80, seed=5 + k, toward=0), color=LOOSE, width=1.2)
    for x, y in ((2.45, 4.6), (1.0, 3.55), (2.5, 2.9)):
        for j in range(4):
            c.segment((x, y + 0.13 * j), (x + 1.1, y + 0.13 * j + 0.25), color=CRYSTAL, width=1.3)
    lines(c, 2.25, 1.6, ("the first polymer", "of propylene"), colour=GREY)
    for y, colour, name in ((4.55, LOOSE, "without order"), (2.65, CRYSTAL, "crystals")):
        c.path([(4.95, y + 0.85), (5.1, y), (8.3, y), (8.45, y + 0.85)], color=GREY, width=1.3)
        words(c, 6.7, y - 0.35, name, colour=colour)
    for k in range(3):
        c.path([(5.5 + 0.9 * k + 0.12 * j, 4.85 + 0.17 * math.sin(1.7 * j + k) + 0.05 * (j % 3)) for j in range(8)], color=LOOSE, width=1.2)
    for k in range(2):
        for j in range(4):
            c.segment((5.4 + 1.55 * k, 2.8 + 0.14 * j), (6.7 + 1.55 * k, 2.8 + 0.14 * j), color=CRYSTAL, width=1.3)
    lines(c, 6.7, 1.45, ("taken apart, and each", "looked at for itself"), colour=GREY)
    c.rounded_rect(9.4, 2.35, 12.9, 5.95, 0.1, fill="#1F2937", color="#1F2937", width=0.8)
    for j in (-1, 0, 1):
        for x in ((-1.2, -0.75, 0.75, 1.2) if j == 0 else (-0.95, -0.4, 0.4, 0.95)):
            c.circle((11.15 + x, 4.15 + 1.15 * j), 0.12 if j == 0 else 0.1, fill="white", color="white", width=0.4)
        c.segment((9.55, 4.15 + 1.15 * j), (9.8, 4.15 + 1.15 * j), color="white", width=0.8)
    lines(c, 11.15, 1.6, ("the rows of spots tell:", "it repeats after 6.5 Å"), colour=GREY)
