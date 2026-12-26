"""T1, Chapter 4, Section 6. fig:rxb-cement-two-sources. The stone and the fuel give carbon dioxide into one chimney."""

from _t1 import FIBRE, GREY, arrow, page, tint, words
from _t1_04 import COAL, MOLAR, block

from chb.figlib import FULL, figure

H = 3.1
STONE = 0.65 * MOLAR["CO2"] / MOLAR["CaO"]
assert round(STONE, 2) == 0.51


@figure("t1-04-cement-two-sources", size=(FULL, H), kind="drawing",
        alt="A kiln with a chimney. From the left limestone and fuel go in, and one tonne of clinker comes out on the right. Beside the chimney stands a pile of carbon dioxide: the lower block, 0.51 tonnes, comes from the stone. The upper block has a dashed edge and no number: it comes from the fuel and depends on the kiln.")
def way(c):
    page(c, FULL, H)
    c.path([(3.0, 1.0), (7.6, 1.0), (7.6, 2.8), (4.4, 2.8), (4.4, 6.6), (3.5, 6.6), (3.5, 2.8), (3.0, 2.8)], closed=True, color=GREY, width=1.3,
           fill=tint(GREY, 0.9))
    words(c, 5.4, 1.9, "the kiln")
    arrow(c, [(2.0, 2.3), (2.9, 2.3)], width=2.0)
    words(c, 1.9, 2.3, "stone", pos="left")
    arrow(c, [(2.0, 1.4), (2.9, 1.4)], colour=FIBRE, width=1.6)
    words(c, 1.9, 1.4, "fuel", pos="left")
    arrow(c, [(7.7, 1.9), (9.6, 1.9)], width=2.2)
    words(c, 9.7, 1.9, "1 tonne of clinker", pos="right")
    arrow(c, [(3.95, 5.6), (3.95, 7.4)], colour=COAL, width=2.0)
    c.path([(4.3, 7.2), (5.4, 7.2)], color="muted", width=0.8, dash="dashed")
    x, y, k = 5.6, 3.4, 4.4
    block(c, x, y, x + 2.8, y + k * STONE, COAL, 0.6)
    words(c, x + 1.4, y + k * STONE / 2, "0.51 tonnes", colour="ink")
    c.path([(x, y + k * STONE), (x + 2.8, y + k * STONE), (x + 2.8, 7.4), (x, 7.4)], closed=True, color=COAL, width=1.0, dash="dashed")
    words(c, x + 1.4, (y + k * STONE + 7.4) / 2, "more")
    words(c, x + 3.1, y + k * STONE / 2, ["from the stone,", "whatever heats the kiln"], pos="right")
    words(c, x + 3.1, (y + k * STONE + 7.4) / 2, ["from the fuel:", "depends on the kiln"], pos="right")
