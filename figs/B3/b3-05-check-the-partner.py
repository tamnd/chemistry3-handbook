"""B3, Chapter 5, fig:dmg-check-partner. X is the edge of G in its usual position, Y that of oG after half a turn."""

from _b3 import EDGE, page, tint
from _b3_05 import HOT, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-check-the-partner", size=(FULL, 1.7), aspect="auto", kind="structure",
        alt="Two upright bars, X and Y. At X one arrow points to the bar and two point away from it. At Y one arrow points to the bar and one points away.")
def check_the_partner(c):
    page(c, FULL, 1.7)
    for x, name, row in ((3.6, "X", ("take", "give", "give")), (9.6, "Y", ("take", "give"))):
        c.rounded_rect(x, 0.5, x + 0.45, 3.75, 0.1, fill=tint(FILL["G"], 0.4), color=EDGE, width=1.1)
        words(c, x - 0.45, 2.1, name)
        for k, what in enumerate(row):
            y = 3.25 - 1.1 * k if len(row) == 3 else 2.8 - 1.3 * k
            a, b = (x + 0.6, y), (x + 2.0, y)
            c.arrow(*((a, b) if what == "give" else (b, a)), color=HOT if what == "give" else "#1D4ED8", width=1.8)
