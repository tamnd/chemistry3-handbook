"""O3, Chapter 2: summary price list."""

from _o3_02 import C, CH, CH2, CH3, first, GAUCHE, strain
from _o3_02_draw import FULL, page, bones, CENTRE, closed, IN, LARGE_RING, math, OUT, ring, SMALL_RING, tint, words, figure


@figure("o3-02-summary-price-list", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three price lists. Groups of an open chain: CH3 minus 42.2, CH2 minus 20.7, CH minus 7.9, C plus 2.1, a close "
            "pair plus 3.3. Rings, strain in all: three 115, four 109, five 27, six 1, seven 27, eight 40. First C-H bond: "
            "toluene 375, 2-methylpropane 400, propane 413, ethane 421, methane 440, benzene 474.")
def summary_price_list(c):
    page(c, FULL, 3.0)
    W = 4.15
    for k, (title, ink) in enumerate((("groups of a chain", IN), ("strain of a ring", OUT), ("the first C$-$H bond", CENTRE))):
        x = 0.25 + k * (W + 0.25)
        c.rounded_rect(x, 0.25, x + W, 7.3, 0.12, fill="white", color=ink, width=1.0)
        c.rounded_rect(x, 6.6, x + W, 7.3, 0.12, fill=tint(ink, 0.84), color=ink, width=1.0)
        words(c, x + 0.2, 6.95, title, ink, pos="right")
    rows = [("$\\mathrm{CH_3}$", CH3), ("$\\mathrm{CH_2}$", CH2), ("CH", CH), ("C", C), ("a close pair", GAUCHE)]
    for k, (n, v) in enumerate(rows):
        y = 6.0 - 1.08 * k
        words(c, 0.5, y, n, pos="right")
        words(c, 4.15, y, ("$-$" if v < 0 else "+") + f"{abs(v):.1f}", pos="left")
    for k, n in enumerate(range(3, 9)):
        y = 6.0 - 0.92 * k
        p = ring(n, 5.25, y - (0.08 if n == 3 else 0), 2 * 0.34 * math.sin(math.pi / n))
        bones(c, p, closed(n), SMALL_RING if n < 5 else LARGE_RING, 1.4)
        words(c, 5.9, y, "ring of " + ("three", "four", "five", "six", "seven", "eight")[k], pos="right")
        words(c, 8.55, y, f"{strain(n):.0f}", pos="left")
    for k, n in enumerate(("toluene", "2-methylpropane", "propane", "ethane", "methane", "benzene")):
        y = 6.0 - 0.92 * k
        words(c, 9.3, y, n, pos="right")
        words(c, 12.95, y, f"{first(n):.0f}", pos="left")
