"""S13, Chapter 10, fig:tre-check-three-pairs. Three pairs of neighbours for the check question."""

from _s13 import page, tile
from _s13_10 import RADIUS, Z

from chb.figlib import WIDE, figure

PAIRS = (("N", "F"), ("Be", "Ca"), ("Al", "S"))
assert [max(p, key=RADIUS.get) for p in PAIRS] == ["N", "Ca", "Al"]


@figure("s13-10-check-three-pairs", size=(WIDE, 0.85), kind="drawing",
        alt="Three pairs of cards with their proton numbers. Pair 1: nitrogen 7 and fluorine 9. Pair 2: beryllium 4 and calcium 20. Pair 3: aluminium 13 and "
            "sulfur 16.")
def pairs(c):
    page(c, WIDE, 0.85)
    for i, pair in enumerate(PAIRS):
        x = 0.5 + 3.6 * i
        c.text((x, 1.1), f"{i + 1}.", pos="center")
        for j, s in enumerate(pair):
            tile(c, x + 0.4 + 1.2 * j, 0.5, s, None, top=str(Z[s]), w=1.05, h=1.25)
