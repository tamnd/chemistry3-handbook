from _p8 import EDGE, GREY, HEAD, STRUT, WATER, ball, page, row

from chb.figlib import FULL, figure

COLOURS = "real"
PLACES = [(1, 1), (1, 2), (1, 3), (2, 1)]            # of the marked molecule, one for each moment
WORDS = ["inside", "on the way", "at the edge", "inside again"]


@figure("p8-01-trade-places-at-the-edge", size=(FULL, 1.7), kind="particles",
        alt="Four pictures of the same small group of molecules with air above. A red molecule is inside in the first picture, one row "
            "below the edge in the second, in the top row in the third and inside again in the fourth.")
def trade_places(c):
    page(c, FULL, 1.7)
    for n, (place, words) in enumerate(zip(PLACES, WORDS, strict=True)):
        x0 = 0.45 + 3.36 * n
        at = row(4, 4, 0.68, x0, 1.0, 0.05, 20 + n)
        for p, (x, y) in at.items():
            red = p == place
            ball(c, x, y, 0.3, HEAD if red else WATER, 0.0 if red else 0.75, edge=HEAD if red else EDGE)
        c.text((x0 + 1.3, 0.35), STRUT + words)
        if n < 3:
            c.arrow((x0 + 2.66, 1.95), (x0 + 3.02, 1.95), color=GREY, width=1.0)
    c.text((0.15, 3.85), STRUT + "air", pos="right", color=GREY, gap=0)
