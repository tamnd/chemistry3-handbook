"""M1, Chapter 1, fig:btl-lab-setup. The table before the start of the lab: two bowls, a label, the pieces on a tray, a spoon and a towel."""

from _m1_01 import BRINE, GREY, WATER, bowl, page, slab, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import MARK


@figure("m1-01-lab-setup-two-bowls", size=(FULL, 1.55), kind="apparatus",
        alt="A table with a bowl of tap water, a bowl of salt water with a label that says LAB, do not drink, a tray with six pieces and their numbers, a spoon and a folded towel.")
def table(c):
    page(c, FULL, 1.55)
    y = 1.35
    c.rounded_rect(0.15, y - 0.2, 13.3, y, 0.05, fill="#D9C7A8", color="muted", width=0.8)
    for x, colour, t in ((2.0, WATER, "tap water"), (5.75, BRINE, "salt water")):
        bowl(c, x, y + 0.03, 3.4, 2.1, colour, full=0.72)
        words(c, x, 0.7, t, colour)
    c.rounded_rect(4.75, y + 0.45, 6.75, y + 1.35, 0.06, fill="white", color="ink", width=1.0, layer=MARK)
    words(c, 5.75, y + 1.12, "LAB")
    words(c, 5.75, y + 0.7, "do not drink")
    c.path([(7.85, y + 0.3), (8.0, y + 0.08), (11.0, y + 0.08), (11.15, y + 0.3)], color="ink", width=1.4)
    for k, n in enumerate("124563"):
        slab(c, 8.35 + 0.46 * k, y + 0.33, 0.38, 0.38, GREY, letter=n, k=0.7)
    words(c, 9.5, 0.7, "six pieces, counted")
    c.path([(8.3, y + 1.35), (10.2, y + 1.35)], color=GREY, width=2.6)       # the spoon lies behind the tray
    c.circle((10.45, y + 1.35), 0.24, n=30, fill=tint(GREY, 0.5), color=GREY, width=1.2)
    words(c, 9.3, y + 1.75, "spoon")
    for k in range(3):
        c.rounded_rect(11.5, y + 0.03 + 0.2 * k, 13.0, y + 0.22 + 0.2 * k, 0.09, fill=tint("#4C86C6", 0.6), color="#4C86C6", width=0.8)
    words(c, 12.25, 0.7, "towel")
