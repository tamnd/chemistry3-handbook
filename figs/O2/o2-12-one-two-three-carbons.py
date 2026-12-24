"""O2, Chapter 12, fig:amn-one-two-three. Three amines and an ion with chains of four carbon atoms, and the count at the nitrogen atom."""

from _o2_12 import CENTRE, PAIR, PROTON, lines, mark, mole, page

from chb.figlib import FULL, figure

H = 1.85
ROW = (("butan-1-amine", 1.45, 5, (4,), ("1 carbon atom", "primary")), ("dibutylamine", 4.75, 5, (4, 6), ("2 carbon atoms", "secondary")),
       ("tributylamine", 8.35, 5, (4, 6, 10), ("3 carbon atoms", "tertiary")), ("tetrabutylammonium", 11.75, 5, (4, 6, 10, 14), ("4 carbon atoms", "ion, no pair")))


@figure("o2-12-one-two-three-carbons", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four skeletal formulas in a row, with the carbon atoms at the nitrogen atom marked by dots: butan-1-amine with one, dibutylamine with two, tributylamine with three, and the "
            "tetrabutylammonium ion with four and a plus charge.")
def row(c):
    page(c, FULL, H)
    for name, x, n, near, say in ROW:
        ion = len(near) == 4
        d = mole(c, name, x, 2.9, 0.45, pairs=() if ion else (n,))
        mark(c, d, n, PROTON if ion else PAIR, 0.27)
        for k in near:
            c.circle(d.atom(k), 0.1, n=30, color=None, fill=CENTRE)
        lines(c, x, 0.6, say)
