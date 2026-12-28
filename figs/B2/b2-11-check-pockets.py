"""B2, Chapter 11, fig:mtc-check-pockets. A head from above, before the next step."""

from _b2_11 import head, page, round_arrow, say
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-11-check-pockets", size=(FULL, H), kind="drawing",
        alt="One round head seen from above with three pockets. A, at the top, is open and empty, and the green shaft leans on it. C, at the lower "
            "right, is tight and holds ATP. B, at the lower left, is loose and holds ADP and phosphate. An arrow shows that the shaft turns "
            "clockwise.")
def draw(c):
    page(c, FULL, H)
    head(c, 5.2, 3.2, 2.5, 90)
    round_arrow(c, 5.2, 3.2, 1.2, 68, 0, width=2.2)
    for x, y, t, d in ((9.0, 5.2, "A is open", "nothing in it"), (9.0, 3.6, "B is loose", "ADP and phosphate"), (9.0, 2.0, "C is tight", "ATP")):
        say(c, x, y, r"\textbf{" + t + "}", "right")
        say(c, x, y - 0.45, d, "right")
