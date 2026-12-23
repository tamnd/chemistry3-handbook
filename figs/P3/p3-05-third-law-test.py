"""P3, Chapter 5, fig:low-round-trip. The round trip with the two crystals of tin."""

from _p3_05 import ENTROPY, HEAT, STOCK, page, rect, tint, words

from chb.figlib import FULL, figure

GREY_UP, CHANGE, WHITE_DOWN = 38.6, 7.8, -46.7


@figure("p3-05-third-law-test", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Four boxes in a square. Lower left grey tin near 0 K, upper left grey tin at 25 degrees, upper right white tin at 25 degrees, lower right white tin near 0 K. The arrows say plus 38.6, plus 7.8 and minus 46.7. "
            "The arrow along the bottom says zero, if the law is right.")
def trip(c):
    page(c, FULL, 2.8)
    total = GREY_UP + CHANGE + WHITE_DOWN
    assert round(total, 1) == -0.3
    xl, xr, yt, yb, w, h = 3.4, 10.1, 5.6, 1.3, 2.6, 1.0
    for x, y, name, col in ((xl, yt, "grey tin, 25 °C", "#8A8F98"), (xr, yt, "white tin, 25 °C", "#D9DDE2"), (xl, yb, "grey tin, near 0 K", "#8A8F98"), (xr, yb, "white tin, near 0 K", "#D9DDE2")):
        rect(c, x - w / 2 - 0.2, y - h / 2, x + w / 2 + 0.2, y + h / 2, tint(col, 0.55), "ink", 0.9)
        words(c, x, y, name)
    c.arrow((xl, yb + h / 2 + 0.08), (xl, yt - h / 2 - 0.08), color=HEAT, width=1.8)
    c.arrow((xl + w / 2 + 0.3, yt), (xr - w / 2 - 0.3, yt), color=HEAT, width=1.8)
    c.arrow((xr, yt - h / 2 - 0.08), (xr, yb + h / 2 + 0.08), color=HEAT, width=1.8)
    c.arrow((xl + w / 2 + 0.3, yb), (xr - w / 2 - 0.3, yb), color=ENTROPY, width=1.8, dash="dashed")
    words(c, xl - 0.2, 3.45, "$+38.6$", HEAT, pos="left")
    words(c, xl - 0.2, 2.95, "warming", "mutedtext", pos="left")
    words(c, 6.75, yt + 0.35, "$+7.8$", HEAT)
    words(c, 6.75, yt - 0.35, "changing", "mutedtext")
    words(c, xr + 0.2, 3.45, "$-46.7$", HEAT, pos="right")
    words(c, xr + 0.2, 2.95, "cooling", "mutedtext", pos="right")
    words(c, 6.75, yb + 0.35, "$0$", ENTROPY)
    words(c, 6.75, yb - 0.35, "the law", ENTROPY)
    words(c, 6.75, 3.45, "sum of the three", STOCK)
    words(c, 6.75, 2.95, "measured sides: $-0.3$", STOCK)
