"""T1, Chapter 4, Section 6. fig:rxb-cement-countries. Our balance and the published count for 2024.

The numbers are those of data/T1/cement-countries/extract/cement-2024.csv: the cement from the U.S. Geological Survey, the gas
from the data set of R. M. Andrew.
"""

from _t1 import MASS, SUGAR, page, words
from _t1_04 import block

from chb.figlib import FULL, figure

H = 3.6
DATA = (("the world", 4000, 1489.7, 1), ("China", 1900, 634.9, 1), ("India", 450, 185.5, 8), ("Vietnam", 110, 48.9, 8), ("United States", 86, 37.2, 8))
SHARE, STONE = 0.72, 0.51
OURS = {name: cement * SHARE * STONE for name, cement, _, _ in DATA}
assert [round(v, 1) for v in OURS.values()] == [1468.8, 697.7, 165.2, 40.4, 31.6]


@figure("t1-04-cement-countries", size=(FULL, H), kind="graph",
        alt="Pairs of bars in million tonnes. The world: 1469 by our balance, 1490 published. China: 698 and 635. Below, on a scale eight times larger, India: 165 and 186, Vietnam: 40 and 49, the United States: 32 and 37.")
def way(c):
    page(c, FULL, H)
    x0, k, h = 2.9, 8.6 / 1500, 0.5
    y = 8.3
    for i, (name, _, count, scale) in enumerate(DATA):
        if i == 2:
            y -= 0.75
            words(c, x0, y + 0.5, "from here on the scale is 8 times larger", pos="right", colour="mutedtext")
            c.segment((0.3, y + 0.95), (13.1, y + 0.95), color="muted", width=0.6)
        for j, (v, colour, share) in enumerate(((OURS[name], MASS, 0.4), (count, SUGAR, 0.6))):
            y1 = y - j * h
            block(c, x0, y1 - h, x0 + k * scale * v, y1, colour, share)
            words(c, x0 + k * scale * v + 0.12, y1 - h / 2, f"{v:.0f}", pos="right")
        words(c, x0 - 0.2, y - h, name, pos="left")
        y -= 1.35
    words(c, 13.2, 8.75, "carbon dioxide from the stone in 2024, million tonnes", pos="left", colour="mutedtext")
    for y, colour, share, t in ((2.3, MASS, 0.4, "our balance"), (1.65, SUGAR, 0.6, "published")):
        block(c, 9.6, y - 0.16, 10.1, y + 0.16, colour, share)
        words(c, 10.3, y, t, pos="right")
