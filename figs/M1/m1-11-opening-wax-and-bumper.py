"""M1, Chapter 11, fig:tac-opening. Two samples of one formula: a sticky wax with tangled chains and a bumper with straight packed ones. The three shares of the wax are computed for a coin, those of the bumper are the sample iPPhomL of Barranco-Garcia and others 2023."""

from _m1_11 import CRYSTAL, GREY, LOOSE, comb, page, panel, shares, tint, words
from chb.figlib import FULL, figure


@figure("m1-11-opening-wax-and-bumper", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Two panels. Left: a finger pulls threads from a sticky lump, and its chains have groups on both sides without order. Right: the front of a car with its bumper, and its chains have all groups on one side. Under each panel a bar shows three shares.")
def opening_wax_and_bumper(c):
    page(c, FULL, 3.3)
    for x0, title, colour in ((0.15, "a sticky wax", LOOSE), (6.95, "the bumper of a car", CRYSTAL)):
        panel(c, x0, 2.75, x0 + 6.35, 7.75, colour, 0.95)
        words(c, x0 + 0.3, 7.3, title, pos="right")
    c.path([(0.75, 4.95), (0.95, 5.35), (1.6, 5.45), (2.3, 5.55), (3.0, 5.4), (3.35, 5.05), (3.2, 4.85), (0.9, 4.8)], closed=True, fill=tint(LOOSE, 0.55), color=LOOSE, width=1.2)
    for dx in (-0.22, 0.0, 0.22):
        c.path([(2.2 + 1.5 * dx, 5.4), (2.25 + 0.6 * dx, 5.8), (2.3 + 0.7 * dx, 6.25)], color=LOOSE, width=1.6)
    c.path([(3.6, 7.05), (2.55, 6.75), (2.1, 6.45), (2.15, 6.15), (2.55, 6.15), (3.1, 6.35), (3.75, 6.4)], fill="#F3D9C4", color=GREY, width=1.1)
    for y, word in ((4.2, "uddudduuudu"), (3.25, "duuduudddud")):
        comb(c, 1.0, y, word, step=0.46, high=0.26, r=0.09)
    c.path([(8.0, 4.95), (7.75, 5.4), (7.9, 6.0), (8.6, 6.25), (9.15, 6.95), (11.1, 6.95), (11.65, 6.25), (12.35, 6.0), (12.5, 5.4), (12.25, 4.95)], closed=True, fill=tint(GREY, 0.8), color=GREY, width=1.1)
    c.path([(8.85, 6.3), (9.3, 6.8), (10.95, 6.8), (11.4, 6.3)], closed=True, fill="white", color=GREY, width=0.9)
    for x in (8.45, 11.8):
        c.circle((x, 5.85), 0.2, fill="white", color=GREY, width=1.0)
    c.rounded_rect(7.55, 4.85, 12.7, 5.5, 0.25, fill=tint(CRYSTAL, 0.5), color=CRYSTAL, width=1.4)
    for y in (4.1, 3.2):
        comb(c, 7.8, y, "uuuuuuuuuuu", step=0.46, high=0.26, r=0.09)
    shares(c, 0.15, 1.35, 6.35, 0.6, (25, 50, 25), names=("25\\%", "50\\%", "25\\%"))
    shares(c, 6.95, 1.35, 6.35, 0.6, (87.0, 8.5, 4.4), names=("87.0\\%", "", ""))
    words(c, 12.68, 2.3, "8.5", pos="center")
    words(c, 13.2, 2.3, "4.4", pos="center")
    words(c, 0.15, 2.3, "computed for a coin", pos="right", colour=GREY)
    words(c, 6.95, 2.3, "measured, a sample of 2023", pos="right", colour=GREY)
    words(c, 6.73, 0.75, "of three neighbours: all on one side, one of them on the other side, or in turn")
