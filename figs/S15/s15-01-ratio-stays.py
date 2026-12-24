"""S15, Chapter 1, fig:gra-ratio-stays. The masses of equal numbers of two coins."""

from _s15 import ONE, TWO, coin, page, table

from chb.figlib import WIDE, figure


@figure("s15-01-ratio-stays", size=(WIDE, 1.85), kind="drawing",
        alt="A table with the number of coins, the mass of the small ones, the mass of the large ones, the difference and the ratio. 1: 2 g, 5 g, 3 g, 2.5. 10: 20, 50, 30 g, 2.5. "
            "100: 200, 500, 300 g, 2.5. 1000: 2000, 5000, 3000 g, 2.5.")
def ratio(c):
    page(c, WIDE, 1.85)
    rows = [[f"{n:,}".replace(",", "{,}"), f"{2 * n:,} g".replace(",", "{,}"), f"{5 * n:,} g".replace(",", "{,}"), f"{3 * n:,} g".replace(",", "{,}"), f"{5 * n / (2 * n):.1f}"] for n in (1, 10, 100, 1000)]
    table(c, 0.15, 3.7, [2.1] * 5, rows, heads=["number", "small coins", "large coins", "difference", "ratio"], high=0.72, head=0.65)
    coin(c, 3.3, 4.2, 0.25, ONE)
    coin(c, 5.4, 4.2, 0.36, TWO)
