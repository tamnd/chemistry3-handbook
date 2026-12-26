"""T1, Chapter 1, a problem. The table of a small dairy, without its drawing."""

from _t1 import page, words
from _t1_flowsheet import Streams

from chb.figlib import FULL, figure

H = 1.75
NAMES = {1: ["milk"], 2: ["cream"], 3: ["thin", "milk{}"], 4: ["cream that", "goes back"], 5: ["milk", "for sale"], 6: ["cream", "for sale"]}
D = Streams({1: {"fat": 41, "the rest": 959}, 2: {"fat": 40, "the rest": 60}, 3: {"fat": 1, "the rest": 899},
             4: {"fat": 14, "the rest": 21}, 5: {"fat": 15, "the rest": 920}, 6: {"fat": 26, "the rest": 39}})
D.close([1], [2, 3]).close([2], [4, 6]).close([3, 4], [5]).close([1], [5, 6])


@figure("t1-01-problem-dairy", size=(FULL, H), kind="drawing",
        alt="A table with six streams, in kilograms. 1 milk: fat 41, the rest 959, sum 1000. 2 cream: 40, 60, 100. 3 thin milk: 1, 899, 900. 4 cream that goes back: 14, 21, 35. 5 milk for sale: 15, 920, 935. 6 cream for sale: 26, 39, 65.")
def way(c):
    page(c, FULL, H)
    x0, w = 2.3, 1.82
    for k, (n, name) in enumerate(NAMES.items()):
        words(c, x0 + w * (k + 0.5), 3.75, name)
    D.table(c, (x0, 3.1), ["fat", "the rest"], left=["fat, kg", "the rest, kg"], sums="sum, kg", height=0.6, widths=[w] * 6)
