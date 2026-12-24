"""P6, Chapter 3, fig:prt-opening. A torn receipt with one sum, and a strip with one sum for each temperature."""

from _p6_03 import BACK, FACTOR, FULL, GREY, TABLE, page, rect, words

from chb.figlib import figure


@figure("p6-03-opening-receipt", size=(FULL, 2.8), kind="drawing",
        alt="On the left a receipt with a torn upper edge. The names and the prices are gone, and only the sum "
            "18.40 is left. On the right a strip of paper for a molecule with two states: 1.0902 at 50 K, 1.3004 "
            "at 100 K and 1.6697 at 300 K.")
def f(c):
    page(c, FULL, 2.8)
    x0, x1, low = 1.3, 5.3, 0.5
    n = 14
    edge = [(x0 + (x1 - x0) * i / n, 4.75 + (0.28 if i % 2 else 0) + 0.10 * (i % 3)) for i in range(n + 1)]
    c.path([(x0, low), *edge, (x1, low)], closed=True, width=1.0, fill="white", layer=BACK)
    for i, w in enumerate((1.0, 0.55, 0.8)):
        y = 4.25 - 0.55 * i
        rect(c, x0 + 0.35, y, x0 + 0.35 + 0.5 * w, y + 0.13, color=None, fill=GREY, k=0.7)
        rect(c, x1 - 0.8, y, x1 - 0.35, y + 0.13, color=None, fill=GREY, k=0.7)
    c.segment((x0 + 0.35, 2.75), (x1 - 0.35, 2.75), width=0.9)
    words(c, x0 + 0.35, 2.3, "sum", pos="right")
    words(c, x1 - 0.35, 2.3, "18.40", pos="left")
    words(c, (x0 + x1) / 2, 1.25, "What was bought?", color=GREY)
    rect(c, 7.6, 0.5, 12.6, 6.5, width=1.0, fill=FACTOR, k=0.94, layer=BACK)
    words(c, 10.1, 6.0, "one molecule, two states")
    words(c, 8.9, 5.2, "temperature", color=GREY)
    words(c, 11.4, 5.2, "sum", color=GREY)
    for i, t in enumerate((50, 100, 300)):
        y = 4.3 - 1.05 * i
        c.segment((7.9, y + 0.48), (12.3, y + 0.48), width=0.6, color=GREY)
        words(c, 8.9, y, f"{t} K")
        words(c, 11.4, y, f"{TABLE[t][0]:.4f}", color=FACTOR)
    words(c, 10.1, 1.1, "What does it know?", color=GREY)
