"""F7, Chapter 5, fig:mtx-three-views. A glass of water, one molecule with its axis and mirrors, and the four moves as numbers."""

from _f7 import MIRROR, TURN, page
from _f7_05 import DARK, WATER, WATER_TEX, colour, mark, matrix, square, tint, water

from chb.figlib import FULL, figure


@figure("f7-05-three-views-water-matrices", size=(FULL, 2.6), kind="three-views",
        alt="Three views of water. What you see: a glass of water. What the particles do: one molecule with an upright blue axis through the oxygen atom and an orange broken frame round it for the mirror in its plane. What the symbols say: four squares of nine numbers with the names E, C 2, sigma x z and sigma y z.")
def views(c):
    page(c, FULL, 2.6)
    for x, words in ((1.9, "what you see"), (6.0, "what the particles do"), (10.9, "what the symbols say")):
        c.text((x, 6.2), words)
    c.path([(0.95, 4.6), (1.2, 1.2), (2.6, 1.2), (2.85, 4.6)], color=DARK, width=1.4)
    c.path([(1.03, 3.6), (1.2, 1.2), (2.6, 1.2), (2.77, 3.6)], closed=True, color=None, fill=tint("#38BDF8", 0.72))
    c.segment((1.03, 3.6), (2.77, 3.6), color="#0284C7", width=1.0)
    at = (6.0, 3.1)
    square(c, (4.6, 1.75), (7.4, 4.45), color=MIRROR, fill=tint(MIRROR, 0.9), width=1.0, dash="dashed")
    c.segment((6.0, 1.2), (6.0, 5.0), color=TURN, width=1.3)
    mark(c, (6.0, 5.2), 2)
    water(c, at, 1.15, 0.3)
    for k, (name, m) in enumerate(WATER.items()):
        x, y = 9.6 + 2.6 * (k % 2), 4.3 - 2.75 * (k // 2)
        matrix(c, (x, y), m, cell=(0.56, 0.45), size="small")
        c.label((x, y + 1.0), WATER_TEX[name], pos="center", color=colour(name), size="small")
