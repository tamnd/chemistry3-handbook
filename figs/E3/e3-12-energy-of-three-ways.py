"""E3, Chapter 12, fig:mbc-energy. What becomes of the energy of one mole of glucose on each way."""

from _e3_12 import (
    CELL,
    FULL,
    GREY,
    INK,
    SUGAR,
    figure,
    page,
    tint,
    words,
)


@figure("e3-12-energy-of-three-ways", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three bars of 2883 kilojoules each. For lactic acid and for alcohol a small dark part of 61 is caught in ATP, a small "
            "light part is spent, and more than nine tenths are still in the product. With oxygen 915 are caught in ATP, and all "
            "the rest is spent.")
def energy_of_three_ways(c):
    page(c, FULL, 2.5)
    ALL, ATP = 2883, 30.5
    x0, k = 2.55, 10.4 / 2883
    for y, name, atp, gone in ((4.6, "lactic acid", 2 * ATP, 185), (3.1, "alcohol", 2 * ATP, 231), (1.6, "with oxygen", 30 * ATP, ALL)):
        a, b, e = x0 + k * atp, x0 + k * gone, x0 + k * ALL
        words(c, x0 - 0.2, y + 0.45, name, "left")
        c.polygon([(x0, y), (a, y), (a, y + 0.9), (x0, y + 0.9)], fill=CELL, color=CELL, width=0.8)
        c.polygon([(a, y), (b, y), (b, y + 0.9), (a, y + 0.9)], fill=tint(SUGAR, 0.6), color=SUGAR, width=0.8)
        if gone < ALL:
            c.polygon([(b, y), (e, y), (e, y + 0.9), (b, y + 0.9)], fill="white", color=GREY, width=1.2)
            words(c, (b + e) / 2, y + 0.45, f"{ALL - gone} kJ still in the product")
        else:
            c.text(((x0 + a) / 2, y + 0.45), f"{atp:.0f} kJ in ATP", pos="center", gap=0, color="white")
            words(c, (a + e) / 2, y + 0.45, f"{ALL - atp:.0f} kJ spent")
    words(c, x0, 5.95, r"2 ATP: 61 kJ, about 2 \%", "right", CELL)
    c.segment((x0 + 0.11, 5.75), (x0 + 0.11, 5.52), color=CELL, width=1.0)
    for v in (0, 1000, 2000):
        c.segment((x0 + k * v, 1.3), (x0 + k * v, 1.2), color=INK, width=0.8)
        words(c, x0 + k * v, 0.92, f"{v}")
    c.segment((x0, 1.3), (x0 + k * ALL, 1.3), color=INK, width=0.8)
    words(c, x0 + k * ALL / 2, 0.4, "energy of one mole of glucose in kJ")
