"""Q1, Chapter 6, fig:spi-table-without-pauli. The first 18 elements with all electrons in 1s: the price of the first electron and the size of the cloud."""

from _q1_06 import FULL, INK, SQUARE, WALL, first_price, hill, page, text, tint

from chb.figlib import BACK, figure

H = 2.35
NAMES = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar".split()
PLACE = [(1, 1), (18, 1)] + [(g, p) for p in (2, 3) for g in (1, 2, 13, 14, 15, 16, 17, 18)]
PRICE = [first_price(z) for z in range(1, 19)]
assert all(b > a for a, b in zip(PRICE, PRICE[1:])) and round(PRICE[-1]) == 333


@figure("q1-06-table-without-pauli", size=(FULL, H), kind="periodic-table",
        alt="The first 18 elements in the places of our table. The number in each box rises without a break from 13.6 for hydrogen to 333 for argon, and the circle in each box gets smaller.")
def table(c):
    page(c, FULL, H)
    w, h = 1.6, 1.75
    for z, ((g, p), n) in enumerate(zip(PLACE, NAMES), 1):
        x, y = 0.95 + w * ((g if g < 3 else g - 10) - 1), 5.0 - h * (p - 1)
        c.rounded_rect(x - w / 2 + 0.05, y - h / 2 + 0.05, x + w / 2 - 0.05, y + h / 2 - 0.05, 0.08, color=WALL, fill="white", width=0.7, layer=BACK)
        text(c, x - 0.42, y + 0.55, n, INK, size="small")
        v = PRICE[z - 1]
        c.circle((x + 0.22, y + 0.2), 0.42 * hill(z, z) / hill(1, 1), n=60, color=None, fill=tint(SQUARE, 0.35))
        text(c, x, y - 0.55, f"{v:.1f}" if v < 100 else f"{v:.0f}", INK)
