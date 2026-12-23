"""S14, Chapter 10, fig:ice-prices-of-two-lines. Four prices as bars, to one scale."""

from _s14 import MARK, page
from _s14_09 import OH, F
from _s14_10 import LINE

from chb.figlib import FULL, figure, tint

ARGON = 1.19 / F                                   # the depth of the well of two argon atoms, in eV (P1, Chapter 14)
PUSH = 0.025
assert round(ARGON, 3) == 0.012 and round(OH / LINE) == 18 and round(LINE / ARGON) == 21


@figure("s14-10-prices-of-two-lines", size=(FULL, 2.35), kind="graph",
        alt="Four bars in electronvolts. The covalent bond between O and H 4.80, a long bar. The hydrogen bond in ice 0.26, a short one. The typical push at room temperature "
            "0.025 and the pull between two argon atoms 0.012, both as thin as a line.")
def prices(c):
    page(c, FULL, 2.35)
    x0, k = 4.9, 6.9 / 5
    for e in range(6):
        c.segment((x0 + k * e, 0.95), (x0 + k * e, 5.6), color="light" if e else "ink", width=0.8 if e else 1.1)
        c.text((x0 + k * e, 0.66), str(e), size="small")
    c.text((x0 + 3.45, 0.22), "price in eV", size="small")
    for j, (words, value, show, colour) in enumerate((("covalent bond O-H", OH, "4.80", "#4B5563"), ("hydrogen bond in ice", LINE, "0.26", MARK),
                                                      ("typical push, 20 °C", PUSH, "0.025", "#B45309"), ("two atoms of argon", ARGON, "0.012", "#1D4ED8"))):
        y = 5.05 - 1.1 * j
        c.text((x0 - 0.2, y), words, pos="left", gap=0, size="small")
        c.polygon([(x0, y - 0.3), (x0 + k * value, y - 0.3), (x0 + k * value, y + 0.3), (x0, y + 0.3)], fill=tint(colour, 0.4), color=colour, width=0.8)
        c.text((x0 + k * value + 0.15, y), show, pos="right", gap=0, halo=True)
