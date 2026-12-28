"""T3, Chapter 12, fig:gwr-problem-four-packs. Four packs of invented firms for the problem."""

from _t3 import GONE, GREY, MASS, ROUND, WATER, page, words
from _t3_12 import pack

from chb.figlib import FULL, figure


@figure("t3-12-problem-four-packs", size=(FULL, 2.1), kind="drawing",
        alt="Four packs. A: pouch, 70 percent less plastic than our bottle of 2022. B: Good for the planet. C: Free of "
            "microplastic. D: Made in 2026 from 90 percent old plastic, cap and bottle, report 12 on our page.")
def views(c):
    page(c, FULL, 2.1)
    for k, (kind, ink, lines) in enumerate((("bag", WATER, ["This pouch has", "70 percent less", "plastic than our", "bottle of 2022"]), ("box", GONE, ["Good for", "the planet"]), ("jar", ROUND, ["Free of", "microplastic"]), ("bottle", MASS, ["Made in 2026 from", "90 percent old", "plastic, cap and", "bottle. Report 12", "on our page"]))):
        x = 1.75 + 3.32 * k
        pack(c, x, 0.6, 3.0, 2.6, lines, kind, ink)
        words(c, x - 1.25, 3.9, "ABCD"[k], colour=ink, size="normalsize")
    c.segment((0.1, 0.56), (13.36, 0.56), color=GREY, width=2.2)
