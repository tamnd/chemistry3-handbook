"""M1, Chapter 13, fig:hrd-opening-cup-bag-band. Cup, bag and band before, during and after a load."""

from _m1_13 import HOT, TWO, bag, cup, loop, page, tint, words

from chb.figlib import FULL, figure


HEAD = ("before", "with a load", "after")


def cracked(c, x, y, apart):
    """A cup with a crack from the rim to the floor. apart moves the two parts from each other."""
    crack = [(x + 0.1, y + 1.5), (x - 0.12, y + 1.1), (x + 0.14, y + 0.75), (x - 0.05, y + 0.4), (x + 0.12, y)]
    left = [(x - 0.75, y + 1.5), *crack, (x - 0.54, y)]
    right = [(x + 0.75, y + 1.5), *crack, (x + 0.54, y)]
    for part, s in ((left, -1), (right, 1)):
        c.polygon([(p + s * apart, q) for p, q in part], fill="#E8ECF3", color="#475569", width=1.2)


@figure("m1-13-opening-cup-bag-band", size=(FULL, 3.2), kind="story",
        alt="Three rows with three pictures each: before, with a load, and after. A yoghurt cup cracks when it is bent and stays in two parts. A bag gets long thin handles under two apples and "
            "keeps them. A rubber band is short, long round a bundle of letters, and short again.")
def opening(c):
    page(c, FULL, 3.2)
    x = (4.6, 8.0, 11.6)
    for p, t in zip(x, HEAD, strict=True):
        words(c, p, 7.75, t, "mutedtext")
    for y, t in ((6.0, "yoghurt cup"), (3.25, "thin bag"), (1.0, "rubber band")):
        words(c, 0.2, y, t, pos="right")
    cup(c, x[0], 5.4, 1.5)
    cracked(c, x[1], 5.4, 0.03)
    for s in (-1, 1):
        c.arrow((x[1] + s * 1.65, 6.7), (x[1] + s * 0.9, 6.7), color=HOT, width=1.4)
    cracked(c, x[2], 5.4, 0.3)
    bag(c, x[0], 2.2, 1.2, 0.4)
    bag(c, x[1], 1.95, 1.25, 1.3, waist=0.07, load=True)
    c.arrow((x[1] + 0.95, 2.9), (x[1] + 0.95, 2.1), color=HOT, width=1.4)
    bag(c, x[2], 1.95, 1.25, 1.22, waist=0.07)
    loop(c, x[0], 0.85, 0.75, 0.3)
    c.polygon([(x[1] - 1.05, 0.3), (x[1] + 1.05, 0.3), (x[1] + 1.05, 1.4), (x[1] - 1.05, 1.4)], fill="#FFFFFF", color="#475569", width=1.0)
    for k in range(3):
        c.segment((x[1] - 1.05, 0.52 + 0.25 * k), (x[1] + 1.05, 0.52 + 0.25 * k), color="light", width=0.8)
    c.polygon([(x[1] - 0.12, 0.24), (x[1] + 0.12, 0.24), (x[1] + 0.12, 1.46), (x[1] - 0.12, 1.46)], fill=tint(TWO, 0.35), color=TWO, width=1.0)
    loop(c, x[2], 0.85, 0.75, 0.3)
