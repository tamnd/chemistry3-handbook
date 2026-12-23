"""A2, Chapter 1, fig:clu-two-bottles. What books say about propanal and propanone (PubChem): the same line by line."""

from _a2 import CARBON, GREY, page, tint
from _a2_01 import words

from chb.figlib import FULL, figure

H = 2.3
ROWS = (("colour", "none", "none"), ("catches fire", "easily", "easily"), ("one millilitre weighs", "0.791 g", "0.805 g"), ("boils at", "56 °C", "48 °C"))


@figure("a2-01-two-bottles-table", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two bottles without labels, and between them four lines from books. Colour: none and none. Catches fire: easily and easily. One millilitre weighs 0.791 g and "
            "0.805 g. Boils at 56 and 48 degrees Celsius.")
def two_bottles(c):
    page(c, FULL, H)
    for x, name in ((1.25, "A"), (12.2, "B")):
        c.path([(x - 0.95, 0.5), (x + 0.95, 0.5), (x + 0.95, 3.5), (x + 0.35, 4.2), (x + 0.35, 5.0), (x - 0.35, 5.0), (x - 0.35, 4.2), (x - 0.95, 3.5)],
               color="ink", width=1.2, closed=True, fill="white")
        c.path([(x - 0.93, 0.52), (x + 0.93, 0.52), (x + 0.93, 2.9), (x - 0.93, 2.9)], color=None, closed=True, fill=tint("#93C5FD", 0.7))
        c.rounded_rect(x - 0.42, 4.95, x + 0.42, 5.5, 0.08, color="ink", width=1.0, fill=tint(GREY, 0.5))
        c.rounded_rect(x - 0.65, 1.2, x + 0.65, 2.3, 0.05, color=GREY, width=0.8, fill="white", dash="dashed")
        words(c, x, 1.75, name, CARBON)
    for k, (what, a, b) in enumerate(ROWS):
        y = 4.75 - 1.2 * k
        words(c, 6.72, y, what, "mutedtext")
        words(c, 3.7, y - 0.42, a)
        words(c, 9.75, y - 0.42, b)
        same = a == b
        c.segment((5.0, y - 0.42), (8.45, y - 0.42), color=CARBON if same else "muted", width=1.2, dash="solid" if same else "dotted")
