"""Q1, Chapter 2, fig:box-opening-four-dyes. Four glasses, the light that each dye takes in most, and the four chains at one scale."""

from _q1_02 import DYES, FULL, GREY, INK, LOOKS, SEEN, SMALL, chain, glass, light, page, text

from chb.figlib import figure

COLOURS = "real"
H = 2.75


@figure("q1-02-opening-four-dyes", size=(FULL, H), kind="drawing",
        alt="Four glasses in a row with a yellow, a purple, a blue-green and a nearly pale liquid. Under them are small patches of the light that is taken in: 423 nanometres in "
            "violet, 557 in green, 650 in red and 758 in a dark red. Under these are four zigzag chains between two nitrogen atoms, with 3, 5, 7 and 9 carbon atoms.")
def opening(c):
    page(c, FULL, H)
    c.segment((0.3, 3.75), (13.2, 3.75), color=GREY, width=0.8)
    for i, ((n, w), col, name) in enumerate(zip(DYES, SEEN, LOOKS)):
        x = 1.95 + 3.2 * i
        glass(c, x, 3.75, 1.7, 2.35, col)
        text(c, x, 6.55, name, INK)
        c.circle((x - 0.62, 2.95), 0.2, n=60, color=GREY, fill=light(w), width=0.5)
        text(c, x - 0.35, 2.95, f"{w:.0f} nm", INK, "right", gap=1)
        chain(c, x, 1.75, n - 3, b=0.33)
        text(c, x, 1.0, f"{n - 3} carbons", INK, size=SMALL)
    text(c, 6.75, 0.35, "patch: the light that is taken in", GREY)
