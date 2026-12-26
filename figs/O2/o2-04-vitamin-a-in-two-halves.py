"""O2, Chapter 4, fig:gri-vitamin. Vitamin A with the cut between two halves."""

from _o2 import IN, OUT, page
from _o2_04 import band, cut, rec, say, sk

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-04-vitamin-a-in-two-halves", size=(FULL, H), kind="story",
        alt="The skeleton of vitamin A: a ring of six on the left and a long chain with four double bonds in a row and an OH group at the right end. A dotted line cuts the second double bond of the "
            "chain. The left half has a pale colour with the words 15 carbon atoms, ylide, and the right half another with the words 5 carbon atoms, aldehyde.")
def vitamin(c):
    page(c, FULL, H)
    m = rec("retinol")
    d = sk(c, "retinol", 6.73, 3.3, 0.94)
    left, todo = {9}, [9]
    while todo:
        k = todo.pop()
        for j in m._near(k - 1):
            if j + 1 not in left and {k, j + 1} != {9, 10}:
                left.add(j + 1)
                todo.append(j + 1)
    right = set(range(1, len(m.atoms) + 1)) - left
    n = [sum(m.atoms[k - 1].symbol == "C" for k in part) for part in (left, right)]
    if n != [15, 5]:
        raise ValueError(f"the halves have {n} carbon atoms")
    band(c, d, left, OUT, 0.27)
    band(c, d, right, IN, 0.27)
    cut(c, d, 9, 10, long=0.75, colour="ink")
    say(c, 3.6, 0.5, "15 carbon atoms, brings the ylide", OUT)
    say(c, 10.6, 0.5, "5 carbon atoms, an aldehyde", IN)
