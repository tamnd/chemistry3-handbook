"""S13, Chapter 9, fig:mos-three-odd-pairs. The three pairs with their masses."""

from _s13 import page, tile
from _s13_09 import MASS, NUMBER, PRINTED, RED

from chb.figlib import FULL, figure

PAIRS = (("Ar", "nonmetal", "K", "metal"), ("Co", "metal", "Ni", "metal"), ("Te", "between", "I", "nonmetal"))


@figure("s13-09-three-odd-pairs", size=(FULL, 1.5), kind="drawing",
        alt="Three pairs of cells. Argon 18 with 39.95 and potassium 19 with 39.10: down by 0.85. Cobalt 27 with 58.93 and nickel 28 with 58.69: down by 0.24. Tellurium 52 with 127.60 and iodine 53 with 126.90: down by 0.70.")
def pairs(c):
    page(c, FULL, 1.5)
    w, h, part = 1.75, 1.9, 2.54 * FULL / 3
    for k, (a, ka, b, kb) in enumerate(PAIRS):
        m, y = part * (k + 0.5), 1.35
        tile(c, m - w - 0.1, y, a, ka, str(NUMBER[a]), PRINTED[a], w, h)
        tile(c, m + 0.1, y, b, kb, str(NUMBER[b]), PRINTED[b], w, h)
        c.arrow((m - w / 2 - 0.1, y - 0.2), (m + w / 2 + 0.1, y - 0.2), color=RED, width=1.3)
        c.text((m, y - 0.28), f"down by {MASS[a] - MASS[b]:.2f}", pos="below", color=RED, gap=2)
