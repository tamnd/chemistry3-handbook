"""S13, Chapter 4, fig:iso-one-u. One u is a twelfth of an atom of carbon-12. Hydrogen, helium and gold in this unit."""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT, RARE

from chb.figlib import FULL, figure, tint

H, HE, AU = (ISO[s][0][1] for s in ("H", "He", "Au"))
assert (f"{H:.3f}", f"{HE:.3f}", f"{AU:.2f}") == ("1.008", "4.003", "196.97")
ROWS, COLS = 9, 22


@figure("s13-04-one-u", size=(FULL, 3.1), kind="drawing",
        alt="Bricks of the mass one u. Carbon-12 is a row of exactly 12 bricks. Hydrogen is one brick, 1.008 u. Helium is four bricks, "
            "4.003 u. Gold is a wall of 197 bricks, 196.97 u.")
def bricks(c):
    page(c, FULL, 3.1)
    w, h = 0.46, 0.3

    def brick(x, y, colour, k=0.6):
        c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=colour, width=0.6, fill=tint(colour, k))

    for name, n, y, colour, words in (("carbon-12", 12, 7.0, RARE, "exactly 12 u, because the unit is made so"),
                                      ("hydrogen-1", 1, 6.1, LIGHT, "1.008 u"), ("helium-4", 4, 5.2, LIGHT, "4.003 u")):
        c.text((2.2, y + h / 2), name, pos="left", gap=3)
        for k in range(n):
            brick(2.4 + k * w, y, colour)
        c.text((2.4 + n * w + 0.15, y + h / 2), words, pos="right", gap=2, color="mutedtext")
    c.text((2.2, 4.4), "gold-197", pos="left", gap=3)
    for k in range(197):
        brick(2.4 + (k % COLS) * w, 4.4 - h / 2 - (k // COLS) * (h + 0.04), HEAVY)
    c.text((2.4, 0.75), "196.97 u: nearly 197 bricks", pos="right", gap=0, color="mutedtext")
