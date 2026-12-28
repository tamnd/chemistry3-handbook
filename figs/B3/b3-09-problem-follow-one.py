"""B3, Chapter 9, fig:rbs-problem-follow. Four moments in the life of the orange transfer RNA, in a wrong order, for a problem."""

from _b3 import GREY, page
from _b3_01 import panel, words
from _b3_09 import ONE, THREE, TWO, place, small
from chb.figlib import FULL, figure

G = [GREY] * 3


@figure("b3-09-problem-follow-one", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Four small ribosomes. A: the orange transfer RNA stands in the middle place with a chain, and the right place is empty. B: it stands in the left place without a load, and a green one in the middle holds the chain. C: it stands in the right place with one amino acid, and a blue one in the middle holds the chain. D: it stands in the right place with the chain, and the blue one in the middle is empty.")
def follow(c):
    page(c, FULL, 2.0)
    row = (("A", {"P": TWO}, (ONE, TWO, THREE), -1, [("P", [TWO, *G])]),
           ("B", {"E": TWO, "P": THREE}, (TWO, THREE, GREY), -1, [("P", [THREE, TWO, *G])]),
           ("C", {"P": ONE, "A": TWO}, (ONE, TWO), 0, [("P", [ONE, *G[:2]]), ("A", [TWO])]),
           ("D", {"P": ONE, "A": TWO}, (ONE, TWO), 0, [("A", [TWO, ONE, *G[:2]])]))
    for j, (name, standing, blocks, first, chains) in enumerate(row):
        x0 = 0.06 + 3.37 * j
        panel(c, x0, 0.1, x0 + 3.25, 5.0, GREY, 0.97)
        words(c, x0 + 0.3, 4.65, name)
        x = x0 + 1.62
        small(c, x, 1.25, 0.56, standing, blocks, first, chains)
        for u in "EPA":
            words(c, place(x, u, 0.56), 0.42, u, colour="mutedtext")
