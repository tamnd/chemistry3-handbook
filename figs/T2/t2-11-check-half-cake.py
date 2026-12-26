"""T2, Chapter 11, fig:scd-check-half-cake. One thick cake, and four bars for the time of two thin ones side by side."""

from _t2 import BACK, GREY, STILL, page, words
from _t2_01 import rect
from chb.figlib import figure


@figure("t2-11-check-half-cake", size=((4.77), 2.3), kind="graph",
        alt="At the top a bar for one filter with all of the slurry. Under it four bars with the letters A to D: a quarter, a half,"
            " the same and twice the length of the first.")
def views(c):
    page(c, (4.77), 2.3)
    x0, one = 4.5, 3.4
    words(c, 4.2, 5.2, "one filter, all of it", pos="left")
    rect(c, x0, 4.95, x0 + one, 5.45, colour=STILL, fill=STILL, k=0.5)
    words(c, 4.2, 4.2, "two filters, half on each:", pos="left", colour="mutedtext")
    for i, (name, f) in enumerate((("A", 0.25), ("B", 0.5), ("C", 1), ("D", 2))):
        y = 3.35 - 0.8 * i
        words(c, 4.2, y, name, pos="left")
        rect(c, x0, y - 0.25, x0 + one * f, y + 0.25, colour=GREY, fill=GREY, k=0.6)
    c.segment((x0, 0.5), (x0, 5.6), color="ink", width=1.0)
    c.segment((x0 + one, 0.5), (x0 + one, 5.6), color=GREY, width=0.7, dash="dashed", layer=BACK)
