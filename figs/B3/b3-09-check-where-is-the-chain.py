"""B3, Chapter 9, fig:rbs-check-chain. Three pictures of a ribosome; the reader says which moment each one shows, and which is impossible."""

from _b3 import GREY, page
from _b3_01 import panel, words
from _b3_09 import ONE, THREE, TWO, small
from chb.figlib import FULL, figure

OLD = GREY


@figure("b3-09-check-where-is-the-chain", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three ribosomes. A: transfer RNAs in the places P and A; the chain hangs on the one in A, and the one in P is empty. B: transfer RNAs in E and P; the chain hangs on the one in E. C: transfer RNAs in P and A; the chain hangs on the one in P, and a single bead on the one in A.")
def check(c):
    page(c, FULL, 1.95)
    s = 0.68
    old, new = [ONE, OLD, OLD], [TWO, ONE, OLD, OLD]
    row = [OLD, ONE, TWO, THREE]
    for k, name in enumerate("ABC"):
        x0 = 0.1 + 4.46 * k
        panel(c, x0, 0.1, x0 + 4.3, 4.85, GREY, 0.985)
        words(c, x0 + 0.2, 4.5, name, "right")
        x, y = x0 + 2.0, 1.2
        if k == 0:
            small(c, x, y, s, {"P": ONE, "A": TWO}, row, chains=[("A", new)])
        elif k == 1:
            small(c, x + 0.4, y, s, {"E": ONE, "P": TWO}, row[1:], chains=[("E", old), ("P", [TWO])])
            x += 0.4
        else:
            small(c, x, y, s, {"P": ONE, "A": TWO}, row, chains=[("P", old), ("A", [TWO])])
        for n, d in (("E", -1), ("P", 0), ("A", 1)):
            words(c, x + 1.26 * s * d, 0.35, n, colour="mutedtext")
