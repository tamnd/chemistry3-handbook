"""B3, Chapter 14, fig:cpr-problem-lists. The lists of three cells with the names of their pieces, invented."""

from _b3 import page
from _b3_01 import words
from _b3_14 import INKS, blocks
from chb.figlib import FULL, figure

LISTS = (("X", "g f c b a"), ("Y", "h c b a"), ("Z", "k e d a"))
COLOUR = dict(zip("abcdefghk", (*INKS, "#CA8A04", "#475569", "#A21CAF"), strict=True))


@figure("b3-14-problem-three-lists", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="Three rows of grey repeats with named pieces between them. The right ends are lined up. Cell X from left to right: g, f, c, b, a. Cell Y: h, c, b, a. Cell Z: k, e, d, a.")
def three_lists(c):
    page(c, FULL, 1.7)
    wide, piece, end = 0.75, 1.25, 12.6
    for j, (name, text) in enumerate(LISTS):
        p = text.split()
        y, x = 3.35 - 1.2 * j, end - len(p) * (wide + piece) - wide
        words(c, 0.75, y, f"cell {name}")
        for m, a in zip(blocks(c, x, y, [COLOUR[a] for a in p], wide, piece, 0.55, ends=0.25), p, strict=True):
            words(c, m, y, a)
    words(c, 12.85, 0.3, "oldest end", "left")
