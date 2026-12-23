"""S14, Chapter 12, fig:des-five-glasses. Five glasses and five labels that fell off."""

from _s14_12 import PAPER, STRUT, cup, heap, page

from chb.figlib import FULL, figure

LABELS = ("sand", "table salt", "Epsom salt", "starch", "sugar")
GRAINS = (30, 14, 9, 0, 14)


@figure("s14-12-five-glasses", size=(FULL, 1.75), kind="drawing",
        alt="Five clear glasses in a row, each with a small white heap. Two heaps have small grains, one has larger ones, one has many round grains and one is a "
            "smooth powder. Five paper labels lie in front of them in another order: sand, table salt, Epsom salt, starch, sugar.")
def five(c):
    page(c, FULL, 1.75)
    order = (1, 3, 0, 4, 2)
    for k, i in enumerate(order):
        x = 1.55 + 2.6 * k
        heap(c, x, 1.9, 1.35, 0.72, colour="#F9FAFB" if i else "#EFE7D6", grains=GRAINS[i], seed=k + 1)
        cup(c, x, 1.88, 1.5, 1.9)
    c.segment((0.2, 1.86), (13.2, 1.86), color="muted", width=0.8)
    for k, word in enumerate(LABELS):
        x, y = 1.55 + 2.6 * k, 0.8 + 0.12 * (-1) ** k
        c.path([(x - 1.05, y - 0.3), (x + 1.05, y - 0.3), (x + 1.05, y + 0.3), (x - 1.05, y + 0.3)], closed=True, color="muted", width=0.8, fill=PAPER)
        c.text((x, y), STRUT + word, pos="center", size="footnotesize")
