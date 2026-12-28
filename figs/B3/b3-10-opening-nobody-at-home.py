"""B3, Chapter 10, fig:swi-opening. A cell between grape sugar and milk sugar, and the question who knows."""

from _b3 import GREY, page
from _b3_01 import cell, words
from _b3_10 import dna, grape, milk
from chb.figlib import FULL, figure


@figure("b3-10-opening-nobody-at-home", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A long cell in the middle. On its left are single rings, the grape sugar, and on its right pairs of rings, the milk sugar. In the cell are a thread of DNA, some small dots and a large question mark.")
def opening(c):
    page(c, FULL, 2.2)
    cell(c, 6.75, 3.0, 5.4, 2.6)
    dna(c, 4.9, 2.45, 3.7)
    for k in range(26):
        x, y = 4.75 + 4.0 * ((k * 0.618) % 1), 2.05 + 1.9 * ((k * 0.414 + 0.13) % 1)
        if abs(x - 6.75) > 0.55 and abs(y - 2.45) > 0.28:
            c.circle((x, y), 0.07, fill="#CBD5E1", color=GREY, width=0.5)
    c.text((6.75, 3.35), r"\Huge ?", color="ink")
    for x, y in ((0.7, 3.7), (1.6, 2.5), (2.5, 3.9), (0.9, 1.7), (2.7, 1.9), (1.8, 3.2)):
        grape(c, x, y, 0.24)
    for x, y in ((10.6, 3.8), (12.2, 3.1), (11.0, 2.3), (12.7, 4.1), (12.4, 1.8)):
        milk(c, x, y, 0.22)
    words(c, 1.7, 0.55, "grape sugar")
    words(c, 6.75, 0.55, "Who in here knows?")
    words(c, 11.8, 0.55, "milk sugar")
