"""S13, Chapter 9, fig:mos-two-neighbours. Tellurium and iodine side by side: the place goes up and the mass goes down."""

from _s13 import page, tile
from _s13_09 import BLUE, NUMBER, PRINTED, RED

from chb.figlib import FULL, figure


@figure("s13-09-two-neighbours", size=(FULL, 1.75), kind="drawing",
        alt="Two cells of the periodic table side by side. The left cell has the number 52, the symbol Te and the mass 127.60. The right cell has 53, I and 126.90. An arrow over the cells says: one more. An arrow under them says: less.")
def cells(c):
    page(c, FULL, 1.75)
    m, w, h = 1.27 * FULL, 2.3, 2.5
    y = 0.97
    for x, s, kind in ((m - w - 0.25, "Te", "between"), (m + 0.25, "I", "nonmetal")):
        tile(c, x, y, s, kind, str(NUMBER[s]), PRINTED[s], w, h)
    a, b = m - w / 2 - 0.25, m + w / 2 + 0.25
    c.arrow((a, y + h + 0.2), (b, y + h + 0.2), color=BLUE, width=1.4)
    c.text((m, y + h + 0.27), "one more", pos="above", color=BLUE, gap=2)
    c.arrow((a, y - 0.2), (b, y - 0.2), color=RED, width=1.4)
    c.text((m, y - 0.27), "less", pos="below", color=RED, gap=2)
    c.text((m - w - 0.55, y + 0.79 * h), "proton number", pos="left")
    c.text((m - w - 0.55, y + 0.14 * h), "mass", pos="left")
    c.text((m + w + 0.55, y + 0.47 * h), "Which one is first?", pos="right")
