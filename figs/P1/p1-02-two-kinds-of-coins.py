"""P1, Chapter 2, fig:mol-two-kinds-of-coins. The same number of two coins: the masses keep one ratio."""

from _p1_02 import COIN, COIN2, EURO1, EURO2, scale, stack

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

NUMBERS = (1, 6, 24)


@figure("p1-02-two-kinds-of-coins", size=(FULL, 3.1), kind="drawing",
        alt="Two rows of three kitchen scales. The upper row has 1, 6 and 24 coins of one euro, with 7.5, 45.0 and "
            "180.0 g. The lower row has 1, 6 and 24 coins of two euro, with 8.5, 51.0 and 204.0 g. In each column the "
            "lower mass divided by the upper one is 1.133.")
def two_kinds(c):
    for j, (mass, colour, words) in enumerate(((COIN, EURO1, "one euro"), (COIN2, EURO2, "two euro"))):
        y = 2.75 * (1 - j)
        for i, n in enumerate(NUMBERS):
            x = 4.3 * i
            pan = scale(c, x, y, f"{n * mass:.1f} g")
            piles = max(1, n // 6)
            for k in range(piles):
                stack(c, x + 0.76 * (k - (piles - 1) / 2), pan, min(n, 6), w=0.62 if j == 0 else 0.69, colour=colour)
        c.text((-2.1, y + 0.45), words, pos="left", color=colour)
    for i, n in enumerate(NUMBERS):
        assert round(n * COIN2 / (n * COIN), 3) == 1.133
        c.text((4.3 * i, -0.45), f"{n} and {n}: ratio 1.133")
