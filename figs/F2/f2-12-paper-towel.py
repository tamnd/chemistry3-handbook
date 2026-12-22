"""F2, Chapter 12, fig:nbk-paper-towel. A number on its way over a paper towel, and the short way into the book."""

from _f2_12 import ASK, INK, OK, STEEL, WATER, display, hand, page, said, smudge

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def towel(c, x, y, wet=False):
    c.polygon([(x - 0.85, y - 0.8), (x + 0.8, y - 0.9), (x + 0.9, y + 0.75), (x - 0.78, y + 0.85)], fill="#F7F7F4", color=STEEL, width=0.8)
    for i in range(1, 5):
        for j in range(1, 5):
            c.circle((x - 0.85 + 0.34 * i, y - 0.86 + 0.34 * j), 0.03, fill=tint(STEEL, 0.6), color=None)
    if wet:
        c.circle((x + 0.15, y - 0.02), 0.55, fill=tint(WATER, 0.72), color=None)


@figure("f2-12-paper-towel", size=(FULL, 4.9 / 2.54), kind="drawing",
        alt="On the left a display with 12.6 g. An upper way in four pictures: the number 12.6 on a paper towel; the towel is wet, and the 6 has run into a stain; the towel "
            "lies in the bin; in the book stands in the evening Salt: 12 point something. A lower way with one arrow goes from the display into the book: dish and salt 12.6 g, 17 April.")
def paper_towel(c):
    c.view(0, 13.46, 0, 4.9)
    display(c, 1.4, 2.55, "12.6 g")
    # the way over the towel
    towel(c, 4.3, 3.75)
    hand(c, 4.3, 3.75, "12.6", size="normalsize", pos="center")
    towel(c, 7.2, 3.75, wet=True)
    hand(c, 7.05, 3.75, "12.", size="normalsize", pos="center")
    smudge(c, 7.27, 7.62, 3.7, 0.3, tint(INK, 0.45))
    c.polygon([(9.35, 4.35), (10.75, 4.35), (10.55, 2.95), (9.55, 2.95)], fill=tint(STEEL, 0.55), width=1.0)
    c.polygon([(9.6, 4.35), (9.8, 4.68), (10.25, 4.6), (10.4, 4.35)], fill="#F7F7F4", color=STEEL, width=0.8)
    page(c, 11.8, 2.95, 13.3, 4.65, step=0.4, first=0.45)
    hand(c, 12.55, 4.15, "salt", pos="center")
    hand(c, 12.55, 3.75, "12.?", pos="center", color=ASK)
    for a, b, y0 in ((2.7, 3.3, 3.2), (5.35, 6.2, 3.75), (8.25, 9.2, 3.75), (10.9, 11.65, 3.75)):
        c.arrow((a, y0), (b, 3.75), color=ASK, width=1.2)
    # the short way
    page(c, 7.4, 0.35, 13.3, 1.85, step=0.5, first=0.5)
    hand(c, 7.7, 1.35, "Fri 17 April, 16:05")
    hand(c, 7.7, 0.85, "dish + salt  12.6 g")
    c.arrow((2.7, 1.9), (7.2, 1.1), color=OK, width=1.6)
    said(c, 4.7, 0.75, "one step, at once", color=OK, pos="center")
