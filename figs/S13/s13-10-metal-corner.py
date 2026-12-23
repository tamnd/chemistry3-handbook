"""S13, Chapter 10, fig:tre-metal-corner. The kinds of the elements and their first prices: metals are cheap."""

from _s13 import page, tile
from _s13_10 import PRICE, ROWS, kind

from chb.figlib import FULL, figure

ALL = [s for r in ROWS.values() for s in r]
BOUND = {k: (min(PRICE[s] for s in ALL if kind(s) == k), max(PRICE[s] for s in ALL if kind(s) == k)) for k in ("metal", "between", "nonmetal")}
assert round(BOUND["metal"][1], 1) == 9.3 and round(BOUND["nonmetal"][0], 2) == 9.75
assert (round(BOUND["between"][0], 1), round(BOUND["between"][1], 1)) == (7.9, 9.8)


@figure("s13-10-metal-corner", size=(FULL, 2.85), kind="periodic-table",
        alt="The main groups of the rows 2 to 5 with the first price in electronvolts on each card. The metals, with stripes, fill the left and the lower side and cost 4.2 to 9.3. The non-metals fill the "
            "upper right and cost 9.75 to 21.6. The elements between, with dots, stand on a stair: boron 8.3, silicon 8.2, germanium 7.9, arsenic 9.8, antimony 8.6, tellurium 9.0.")
def corner(c):
    page(c, FULL, 2.85)
    for n, names in ROWS.items():
        for i, s in enumerate(names):
            tile(c, 1.0 + 1.42 * i, 5.75 - 1.4 * (n - 2), s, kind(s), low=f"{PRICE[s]:.1f}", w=1.3, h=1.28)
    for x, k, w in ((1.0, "metal", "metal"), (4.4, "between", "between"), (8.2, "nonmetal", "non-metal")):
        tile(c, x, 0.4, r"\ ", k, w=0.65, h=0.6)
        c.text((x + 0.85, 0.7), w, pos="right")
