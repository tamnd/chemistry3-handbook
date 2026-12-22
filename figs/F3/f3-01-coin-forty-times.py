"""F3, Chapter 1, fig:val-coin-forty-times. Forty equal displays of one coin, and the masses that all give this display."""

from _f3_01 import COIN, MEAN, READ, display, tint

from chb.figlib import WIDE, figure


@figure("f3-01-coin-forty-times", size=(WIDE, 2.7), kind="drawing",
        alt="Four rows of ten small displays, and each shows 8 g. Under them a line of masses from 7 to 9 grams. The piece from 7.5 to "
            "8.5 grams is coloured. The coin, 7.52 grams, is at the left end of the piece, and the display is in its middle.")
def coin_forty_times(c):
    for k in range(40):
        display(c, 0.9 + 1.75 * (k % 10), 7.2 - 1.05 * (k // 10), "8 g", w=1.5, h=0.78, size="footnotesize")

    def x(m):
        return 0.8 + 8.0 * (m - 7)

    c.polygon([(x(7.5), 0.9), (x(8.5), 0.9), (x(8.5), 1.6), (x(7.5), 1.6)], color=None, fill=tint(READ, 0.6))
    c.segment((x(7), 0.9), (x(9), 0.9), width=0.8)
    for t in (7, 7.5, 8, 8.5, 9):
        c.segment((x(t), 0.9), (x(t), 0.65), width=0.7)
        c.text((x(t), 0.2), f"{t:g} g", pos="center", size="footnotesize")
    c.segment((x(COIN), 0.9), (x(COIN), 2.1), color=MEAN, width=1.8)
    c.text((x(COIN) - 0.25, 2.1), "the coin, 7.52 g", pos="left", gap=0, color=MEAN)
    c.segment((x(8), 0.9), (x(8), 2.1), color=READ, width=1.8)
    c.text((x(8) + 0.25, 2.1), "forty displays", pos="right", gap=0, color=READ)
