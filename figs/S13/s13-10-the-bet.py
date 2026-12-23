"""S13, Chapter 10, fig:tre-the-bet. Two atoms to one scale without names, and the two cards."""

from _s13 import page, tile
from _s13_10 import RADIUS, disc

from chb.figlib import FULL, figure

K = 1.62 / RADIUS["Na"]                # cm for one picometre
assert round(RADIUS["Na"] / RADIUS["Cl"], 1) == 1.6


@figure("s13-10-the-bet", size=(FULL, 1.75), kind="drawing",
        alt="Two grey circles with no names, A and B. B is about one and a half times as wide as A. Beside them stand two cards: sodium, Na, "
            "with 11 electrons, and chlorine, Cl, with 17 electrons.")
def bet(c):
    page(c, FULL, 1.75)
    disc(c, 1.7, 2.45, RADIUS["Cl"] * K, r"\mathrm{A}")
    disc(c, 5.0, 2.45, RADIUS["Na"] * K, r"\mathrm{B}")
    c.text((7.9, 2.45), "?", size="Large")
    for x, s, n in ((9.3, "Na", 11), (11.6, "Cl", 17)):
        tile(c, x, 1.75, s, None, w=1.4, h=1.55)
        c.text((x + 0.7, 1.4), f"{n} electrons", pos="center")
