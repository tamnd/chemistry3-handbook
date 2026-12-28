"""E3, Chapter 12, fig:mbc-gas. One gram of glucose and its gas at 35 degrees Celsius, to one scale."""

from _e3_12 import (
    CELL,
    FULL,
    GREY,
    SUGAR,
    arrow,
    figure,
    lines,
    page,
    tint,
    words,
)


@figure("e3-12-gas-in-dough", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="At the left a small ochre cube with an edge of 0.9 centimetres is one gram of glucose. An arrow leads to a large cube "
            "at the right with an edge of 6.6 centimetres. It is the carbon dioxide from this gram, 0.28 litres.")
def gas_in_dough(c):
    page(c, FULL, 2.45)
    def cube(x, y, e, fill, color):
        d = 0.35 * e
        c.polygon([(x, y), (x + e, y), (x + e, y + e), (x, y + e)], fill=tint(fill, 0.75), color=color, width=1.3)
        c.polygon([(x, y + e), (x + e, y + e), (x + e + d, y + e + d), (x + d, y + e + d)], fill=tint(fill, 0.88), color=color, width=1.3)
        c.polygon([(x + e, y), (x + e + d, y + d), (x + e + d, y + e + d), (x + e, y + e)], fill=tint(fill, 0.6), color=color, width=1.3)
    S = 0.57
    small = (1 / 1.54) ** (1 / 3)
    litres = 2 / 180.16 * 0.08314 * 308.15
    large = (1000 * litres) ** (1 / 3)
    assert round(small, 1) == 0.9 and round(large, 1) == 6.6 and round(litres, 2) == 0.28
    cube(2.2, 1.2, S * small, SUGAR, SUGAR)
    cube(6.3, 0.9, S * large, GREY, GREY)
    lines(c, 2.55, 3.0, ("1 g of glucose", "edge 0.9 cm"))
    arrow(c, (3.6, 1.6), (5.9, 1.6))
    words(c, 4.75, 1.2, "yeast", color=CELL)
    lines(c, 6.3 + S * large / 2, 0.9 + S * large / 2, ("0.28 L of gas", "at 35 °C", "edge 6.6 cm"))
    words(c, 2.6, 0.45, "all edges to the same scale", color="mutedtext")
