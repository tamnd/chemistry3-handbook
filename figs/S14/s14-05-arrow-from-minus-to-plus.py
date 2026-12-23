"""S14, Chapter 5, fig:une-arrow-from-minus-to-plus. One bond with the arrow of this book, and with the arrow of many school books."""

from _s14_05 import ARROW, bond, crossed, page, vec, words
from chb.figlib import WIDE, figure


@figure("s14-05-arrow-from-minus-to-plus", size=(WIDE, 1.95), kind="drawing",
        alt="Two rows with the bond H-Cl, with delta plus at H and delta minus at Cl. In the upper row an arrow goes from Cl to H. In the lower row an arrow goes "
            "from H to Cl, and it has a small cross at the end near H.")
def arrows(c):
    page(c, WIDE, 1.95)
    for y, name, more, draw in ((3.35, "this book", "from minus to plus", 0), (1.0, "many school books", "the cross is at the plus", 1)):
        p, q = bond(c, 2.4, y, "H", "Cl", far=2.1, r=0.42, up=0.75)
        if draw:
            crossed(c, (p[0] + 0.45, y + 0.62), (q[0] - 0.45, y + 0.62))
        else:
            vec(c, (q[0] - 0.45, y + 0.62), (p[0] + 0.45, y + 0.62), ARROW)
        words(c, (5.0, y + 0.35), name, pos="right", colour="#4B5563" if draw else ARROW)
        words(c, (5.0, y - 0.15), more, size="footnotesize", pos="right")
    c.segment((0.4, 2.35), (10.4, 2.35), color="light", width=0.8)
