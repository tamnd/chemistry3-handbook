"""Q1, Chapter 6, fig:spi-four-spin-functions. Three spin functions of the plus kind, one of the minus kind, and the function of the places for each."""

from _q1_06 import FULL, INK, SQUARE, WALL, page, pair, plane, text, tint

from chb.figlib import BACK, figure

H = 2.75


@figure("q1-06-four-spin-functions", size=(FULL, H), kind="graph",
        alt="Left a wide frame named triplet with three spin functions: up up, down down, and up down plus down up. They have the plus sign, and below them is a square with the minus kind of function of the places. "
            "Right a frame named singlet with up down minus down up. It has the minus sign, and below it is a square with the plus kind.")
def four(c):
    page(c, FULL, H)
    s, y = 2.3, 0.75
    for x0, x1, name, spins, sg, kind, other in (
            (0.2, 7.6, "triplet", (r"$\uparrow\uparrow$", r"$\downarrow\downarrow$", r"$\uparrow\downarrow + \downarrow\uparrow$"), "$+$", -1, "$-$"),
            (8.1, 13.25, "singlet", (r"$\uparrow\downarrow - \downarrow\uparrow$",), "$-$", 1, "$+$")):
        c.rounded_rect(x0, 4.05, x1, 6.05, 0.12, color=WALL, fill=tint(WALL, 0.92), width=0.8, layer=BACK)
        mid = (x0 + x1) / 2
        text(c, mid, 5.65, name, INK, size="small")
        n = len(spins)
        for i, w in enumerate(spins):
            c.text((mid + (i - (n - 1) / 2) * 2.35, 4.95), w, pos="center", size="large", gap=0)
        text(c, mid, 4.35, "sign of the spins: " + sg, SQUARE)
        plane(c, mid - s / 2 + 0.95, y, s, pair(kind, 1, 2), words=False)
        text(c, mid - 1.55, y + s / 2 + 0.25, "sign of the", SQUARE)
        text(c, mid - 1.55, y + s / 2 - 0.2, "places: " + other, SQUARE)
    text(c, 6.72, 0.0, "plus times minus, or minus times plus: the whole has the minus sign", INK, "above", gap=1)
