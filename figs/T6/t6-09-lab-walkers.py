"""T6, Chapter 9, the paper lab. A pore as a track of cells, and what the die says."""

# names
from _t6 import A, BACK, GREY, mol, page, rect, says, tint, words
from _t6_09 import CLAY

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-09-lab-walkers", size=(FULL, H), kind="drawing",
        alt="A track with four cells in a row. The left end is open, with an arrow in and an arrow out, and the right end is a thick wall. A violet walker stands in the first cell. Tally marks for a reaction stand under the cells. Below: 1 it reacts, 2 or 3 one cell back, 4 or 5 one cell deeper, 6 it stays.")
def way(c):
    page(c, FULL, H)
    x0, y0, s = 2.9, 3.75, 1.9
    for i in range(4):
        rect(c, x0 + s * i, y0, x0 + s * (i + 1), y0 + 1.7, width=1.2, fill="#ffffff" if i % 2 else tint(CLAY, 0.88))
        words(c, x0 + s * (i + 0.5), y0 + 2.05, f"cell {i + 1}")
    c.segment((x0 + 4 * s, y0 - 0.1), (x0 + 4 * s, y0 + 1.8), width=6.0, color=CLAY)
    words(c, x0 + 4 * s + 0.2, y0 + 0.85, ["closed", "end"], pos="right")
    mol(c, x0 + s / 2, y0 + 0.85, "A", 0.28)
    c.arrow((1.75, y0 + 1.15), (x0 - 0.1, y0 + 1.15), color=A, width=1.8)
    c.arrow((x0 - 0.1, y0 + 0.55), (1.75, y0 + 0.55), color=A, width=1.8)
    words(c, 1.6, y0 + 1.15, "in", pos="left")
    words(c, 1.6, y0 + 0.55, "out", pos="left")
    for k, (n, t) in enumerate((("1", "it reacts"), ("2, 3", "one cell back"), ("4, 5", "one cell deeper"), ("6", "it stays"))):
        x = 0.4 + 3.3 * k
        c.rounded_rect(x, 1.35, x + 2.95, 2.85, 0.15, color=GREY, width=0.9, fill=tint(GREY, 0.94), layer=BACK)
        words(c, x + 1.47, 2.4, n)
        words(c, x + 1.47, 1.8, t)
    says(c, 13.35, 0.55, "our rules")
