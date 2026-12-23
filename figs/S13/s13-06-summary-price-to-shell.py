"""S13, Chapter 6, fig:tea-summary-price-to-shell. The way from a price to the shells."""

from _s13 import page
from _s13_tags import INKS, box, link

from chb.figlib import FULL, figure


@figure("s13-06-summary-price-to-shell", size=(FULL, 2.2), kind="map",
        alt="Four boxes in a row with arrows from left to right: the prices, one after another; the leap, where the price grows many "
            "times; the fence, which makes groups; the shells, for example 2, 8, 1. Under the first box stands measured, and under the last one "
            "concluded. A box under the leap has the three questions: plus, distance, electrons between.")
def way(c):
    page(c, FULL, 2.2)
    y = 4.2
    b = [box(c, x, y, 2.6, 1.5, words, colour=ink) for x, words, ink in (
        (1.6, ["the prices,", "one by one"], INKS[2]), (5.0, ["a leap:", "many times more"], INKS[1]),
        (8.45, ["a fence", "makes groups"], INKS[1]), (11.85, ["the shells:", "2, 8, 1"], INKS[0]))]
    for p, q in zip(b, b[1:], strict=False):
        link(c, p, q)
    why = box(c, 5.0, 1.3, 5.4, 1.4, ["three questions: how large a plus,", "how far, how many between?"], strong=True)
    link(c, why, b[1])
    c.text((5.15, 2.75), "explain it", pos="right", gap=2, color="mutedtext", size="footnotesize")
    c.text((1.6, 5.2), "measured", color="mutedtext", size="footnotesize")
    c.text((11.85, 5.2), "concluded", color="mutedtext", size="footnotesize")
