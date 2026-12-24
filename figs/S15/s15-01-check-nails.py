"""S15, Chapter 1, fig:gra-check-nails. The check question: a box of nails."""

from _s15 import GREY, STRUT, page, pocket_scale

from chb.figlib import WIDE, figure, tint

assert (650 - 50) / ((62 - 50) / 10) == 500


def tray(c, x, y, nails):
    """An open box from the side with the middle of its foot at (x, y), and nails that look out of it."""
    for k in range(nails):
        u = x - 0.75 + 1.5 * (k + 0.5) / nails
        lean = 0.02 * ((k * 5) % 3 - 1)
        c.segment((u, y + 0.3), (u + lean, y + 1.15), color=GREY, width=1.1)
        c.segment((u + lean - 0.03, y + 1.15), (u + lean + 0.03, y + 1.15), color=GREY, width=1.6)
    c.path([(x - 0.95, y + 0.75), (x - 0.9, y), (x + 0.9, y), (x + 0.95, y + 0.75)], closed=True, width=0.9, fill=tint("#A16207", 0.75))


@figure("s15-01-check-nails", size=(WIDE, 1.45), kind="drawing",
        alt="Three scales. An empty box shows 50 g, the box with ten nails 62 g, and the full box 650 g with a question mark.")
def nails(c):
    page(c, WIDE, 1.45)
    for x, words, n, name in ((1.8, "50 g", 0, "empty"), (5.4, "62 g", 10, "ten nails"), (9.0, "650 g", 22, "full: how many?")):
        top = pocket_scale(c, x, 0.7, words, 2.7)
        tray(c, x, top, n)
        c.text((x, 0.3), STRUT + name)
