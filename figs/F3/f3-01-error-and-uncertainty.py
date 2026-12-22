"""F3, Chapter 1, fig:val-error-and-uncertainty. Two coins with the same display: two errors and one uncertainty."""

from _f3_01 import COIN, MEAN, READ, U_STEP, tint

from chb.figlib import WIDE, figure

SECOND = 7.94                                          # g, a coin made up for the figure
assert round(SECOND) == 8 and f"{8 - SECOND:.2f}" == "0.06"


@figure("f3-01-error-and-uncertainty", size=(WIDE, 2.5), kind="drawing",
        alt="Two lines of masses from 7.4 to 8.6 grams, one for each coin. On both the display is 8 grams with a band of 0.29 grams on "
            "each side. The first coin has 7.52 grams, outside the band, and a long arrow of 0.48 grams leads from it to the display. "
            "The second has 7.94 grams, and its arrow is only 0.06 grams long.")
def error_and_uncertainty(c):
    def x(m):
        return 13.0 * (m - 7.4)

    for y, m, name in ((3.4, COIN, "first coin"), (0.0, SECOND, "second coin")):
        c.polygon([(x(8 - U_STEP), y), (x(8 + U_STEP), y), (x(8 + U_STEP), y + 0.8), (x(8 - U_STEP), y + 0.8)], color=None,
                  fill=tint(READ, 0.65))
        c.segment((x(7.4), y), (x(8.6), y), width=0.8)
        for t in (7.5, 8, 8.5):
            c.segment((x(t), y), (x(t), y - 0.2), width=0.7)
            c.text((x(t), y - 0.6), f"{t:g} g", pos="center", size="footnotesize")
        c.segment((x(8), y), (x(8), y + 1.55), color=READ, width=1.6)
        c.segment((x(m), y), (x(m), y + 1.55), color=MEAN, width=1.6)
        c.text((x(8) + 0.2, y + 1.4), "display", pos="right", gap=0, color=READ)
        c.text((x(8) + 1.95, y + 0.4), "uncertainty", pos="center")
        c.text((x(8.6) + 0.2, y + 0.3), name, pos="right", gap=0)
        if m == COIN:
            c.arrow((x(m), y + 1.2), (x(8) - 0.05, y + 1.2), color=MEAN, width=1.2)
            c.text(((x(m) + x(8)) / 2, y + 1.65), "error +0.48 g", pos="center", color=MEAN)
        else:
            c.text((x(m) - 0.2, y + 1.4), "error +0.06 g", pos="left", gap=0, color=MEAN)
