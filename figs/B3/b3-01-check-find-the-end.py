"""B3, Chapter 1, fig:tfp-check-end. The first twelve letters of the text for insulin as two strands; two of the four marks of the ends are missing."""

from _b3 import WRONG, page, tint
from _b3_01 import words
from _b3_numbers import text
from _b3_strand import APART, PITCH, duplex
from chb.figlib import FULL, figure


@figure("b3-01-check-find-the-end", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Two strands of twelve pairs. The upper one reads A, T, G, G, C, C, C, T, G, T, G, G and begins with a mark 5 prime at the left. The lower one ends with 3 prime at the left. At the right ends the letters a above and b below stand for the missing marks.")
def check_find_the_end(c):
    page(c, FULL, 1.6)
    letters, y, x = text()[:12], 1.1, 2.75
    if letters != "ATGGCCCTGTGG":
        raise ValueError("the letters are not those of the answer")
    xs = duplex(c, x, y, letters, ends=False)
    words(c, x - PITCH / 2 - 0.2, y + APART, r"$5^\prime$", "left")
    words(c, x - 0.35, y, r"$3^\prime$", "left")
    for name, v, u in (("a", y + APART, xs[-1] + 0.65), ("b", y, xs[-1] + PITCH / 2 + 0.5)):
        c.circle((u, v), 0.25, fill=tint(WRONG, 0.85), color=WRONG, width=1.0)
        words(c, u, v, name)
