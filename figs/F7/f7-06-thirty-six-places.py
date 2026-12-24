"""F7, Chapter 6, fig:chr-places. The six lists of six numbers of ammonia."""

import numpy as np
from _f7 import page
from _f7_05 import tex
from _f7_06 import KIND, ROWS, SIX, TEX, TWO, numbers, tint

from chb.figlib import FULL, figure


@figure("f7-06-thirty-six-places", size=(FULL, 2.9), kind="drawing",
        alt="A table with six columns for the six moves of ammonia and six lines. The first line has ones, the second has three times 1 and three times minus 1. The four other lines have the numbers of the places 11, 12, 21 and 22 of the matrices for x and y: ones, halves, halves of the root of three, and zeros. At the right stand the squared lengths 6, 6, 3, 3, 3, 3.")
def places(c):
    page(c, FULL, 2.9)
    lists = [[1] * 6, [ROWS["C3v"]["A2"][0 if n == "E" else 1 if n[0] == "C" else 2] for n in SIX]]
    lists += [[float(TWO[n][i, j]) for n in SIX] for i in (0, 1) for j in (0, 1)]
    square = np.array(lists) @ np.array(lists).T
    assert np.allclose(square, np.diag([6, 6, 3, 3, 3, 3]), atol=1e-6)
    names = ("ones", "signs", "place 11", "place 12", "place 21", "place 22")
    at = numbers(c, 2.6, 6.45, [[tex(v) for v in line] for line in lists], cell=(1.35, 0.98), heads=[TEX[n] for n in SIX], head_colours=[KIND[n[0]] for n in SIX],
                 shade=lambda i, j: tint("#64748B", 0.88) if i in (2, 3, 4, 5) and i % 2 == 0 else None)
    c.segment((0.3, 6.45), (13.2, 6.45), width=0.8)
    c.text((12.0, 6.98), "length$^2$", size="small")
    for i, words in enumerate(names):
        c.text((1.35, at(i, 0)[1]), words, size="small")
        c.label((12.0, at(i, 0)[1]), str(round(square[i, i])), pos="center")
    c.segment((0.3, 4.49), (13.2, 4.49), color="muted", width=0.6)
