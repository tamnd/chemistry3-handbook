"""P2, Chapter 13, fig:sea-same-ratio. Rain and sun change how much salt there is in a kilogram, and not its make-up."""

from _p2_13 import BICARB, BORATE, CARB, PLUS, SHELL, table, tint, tumbler

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

W = {r["solute"]: float(r["mass_fraction"]) for r in table("sea-water-reference", "composition.csv")}
SIX = (("Cl-", BICARB), ("Na+", PLUS), ("SO4^2-", CARB), ("Mg^2+", BORATE), ("Ca^2+", SHELL), ("K+", "#6B7280"))
WATERS = (("after rain", 30), ("open sea", 35), ("after sun and wind", 40))


@figure("p2-13-same-ratio", size=(FULL, 2.3), kind="drawing",
        alt="Three glasses. After rain a kilogram of water holds 30 g of salt, in the open sea 35 g, after sun and wind 40 g. "
            "Beside each glass a bar of its salt: the bars differ in height, and in each one chloride is 55 percent, "
            "sodium 31, sulfate 8 and all others 6 percent.")
def same_ratio(c):
    for j, (words, grams) in enumerate(WATERS):
        x = 5.0 * j
        tumbler(c, x + 0.9, 0, w=1.6, h=2.9, level=(0.9, 0.78, 0.68)[j])
        y, tall = 0.0, 0.085 * grams
        for n, colour in SIX:
            h = tall * W[n]
            c.path([(x + 2.15, y), (x + 2.95, y), (x + 2.95, y + h), (x + 2.15, y + h)], closed=True, color="ink", width=0.4,
                   fill=tint(colour, 0.5))
            if W[n] > 0.05:
                c.label((x + 3.0, y + h / 2), ch.tex(n) + f"\\ {100 * W[n]:.0f}\\%", pos="right", gap=2)
            y += h
        c.text((x + 2.55, tall + 0.28), f"{grams} g", pos="center")
        c.text((x + 1.5, -0.4), words, pos="center")
