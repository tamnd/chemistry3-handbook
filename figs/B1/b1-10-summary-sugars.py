"""B1, Chapter 10, fig:swe-summary. The four steps of the chapter: the ring to learn, its two forms, the link, and the chain as a coil or as a band."""

from _b1 import page
from _b1_10 import ALPHA, BETA, GREY, Chair, arrow, heading, pair, say, tile, tiled_coil
from chb.figlib import FULL, figure

H = 2.35


@figure("b1-10-summary-sugars", size=(FULL, H), kind="story",
        alt="Four panels in a row. One: the ring of beta-D-glucose as a chair, all groups flat. Two: the end of a ring with the OH group flat, called beta, and with the OH group down, called alpha, with a double arrow between them. Three: two flat rings with a brown oxygen atom between them. Four: a chain of small hexagons as a coil with the letter alpha, and one as a straight band with the letter beta.")
def f(c):
    page(c, FULL, H)
    for k, name in enumerate(("one ring", "two forms", "the link", "the chain")):
        heading(c, 1.68 + 3.36 * k, 5.6, name)
        if k:
            arrow(c, (3.36 * k - 0.2, 5.6), (3.36 * k + 0.2, 5.6), GREY)
    Chair(c, 1.68, 3.0, size=0.72)
    say(c, 1.68, 0.4, "all groups flat", GREY)
    for y, form, sign, ink in ((4.1, "b", r"$\beta$", BETA), (1.65, "a", r"$\alpha$", ALPHA)):
        Chair(c, 5.15, y, form=form, size=0.62, leave=((2, "down"), (3, "up"), (4, "down"), (5, "up")), colours={1: ink})
        heading(c, 5.05, y, sign, ink)
    c.path([(5.05, 3.25), (5.05, 2.5)], color="ink", width=1.0, arrow="<->")
    say(c, 5.05, 0.4, "carbon 1 changes", GREY)
    pair(c, 7.45, 3.1, "maltose", size=0.62, gap=0.62, ink=ALPHA, letters=False)
    say(c, 8.4, 0.4, "carbon 1 is frozen", GREY)
    tiled_coil(c, (11.9, 3.75), 13, 0.165, 0.7, 0.3, 0.17, 1.1)
    for k in range(5):
        tile(c, (10.8 + 0.52 * k, 1.8), 0.21, 0, width=0.9)
        if k:
            c.circle((10.54 + 0.52 * k, 1.8), 0.06, color=None, fill=BETA)
    say(c, 10.3, 3.95, r"$\alpha$", ALPHA)
    say(c, 10.3, 1.8, r"$\beta$", BETA)
    say(c, 11.76, 0.4, "a coil or a band", GREY)
