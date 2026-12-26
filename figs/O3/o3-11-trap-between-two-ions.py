"""O3, Chapter 11, fig:ipr-trap-between-two-ions. A separated pair and an ion pair of the salt change partners."""

from _o3_11 import LEFT_OVER, OUT, STRUT, page, pair_of_ions, whole, words
from chb.figlib import FULL, figure


@figure("o3-11-trap-between-two-ions", size=(FULL, 2.45), kind="drawing",
        alt="In the upper row a separated pair R plus and X minus stands beside an ion pair M plus and Z minus. An arrow leads to the lower row: R plus and Z minus are a pair now, and M plus and X minus are the other one. The arrow back to R X is crossed out, and an arrow leads from the new pair to the product.")
def views(c):
    page(c, FULL, 2.45)
    for y, a, b in ((4.35, "X", "Z"), (1.35, "Z", "X")):
        pair_of_ions(c, 5.2, y, "solvent", 0.45, "R", a)
        c.text((7.25, y), "$+$")
        pair_of_ions(c, 9.0, y, "contact", 0.45, "M", b)
    c.arrow((6.9, 3.45), (6.9, 2.3), color="ink", width=1.3)
    words(c, 7.1, 2.88, "partners change")
    whole(c, 1.3, 4.35, 0.4, right="X")
    c.arrow((3.6, 4.47), (2.4, 4.47), color=OUT, width=1.2)
    c.text((3.0, 4.85), STRUT + "back", color=OUT)
    c.text((1.3, 1.35), STRUT + "product")
    c.arrow((3.6, 1.35), (2.4, 1.35), color=LEFT_OVER, width=1.2)
    c.text((3.0, 1.73), STRUT + "on", color=LEFT_OVER)
    c.text((11.7, 4.35), STRUT + "before", color="mutedtext")
    c.text((11.7, 1.35), STRUT + "after", color="mutedtext")
