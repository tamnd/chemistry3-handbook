"""P1, Chapter 2, fig:mol-problem-proust. What a hundred parts of copper gave in 1799 (Proust, Annales de chimie 32, 26)."""

from _p1_02 import tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COPPER, OXIDE, WATER, GREEN = 100, 125, 10, 180          # pounds, all four from the page
PARTS = ((COPPER, "copper", tint("#B45309", 0.45)), (OXIDE - COPPER, "oxygen", tint("#C30503", 0.55)),
         (GREEN - OXIDE - WATER, "gas", tint("ink", 0.75)), (WATER, "water", tint("accent", 0.65)))


@figure("p1-02-problem-proust", size=(FULL, 1.75), kind="graph",
        alt="Three bars, one below the other. Copper, 100 pounds. Black oxide, 125 pounds: the copper and 25 of oxygen. "
            "Green carbonate, 180 pounds: the copper, 25 of oxygen, 45 of a gas and 10 of water.")
def proust(c):
    s = 0.085
    for row, (words, n, total) in enumerate((("copper", 1, COPPER), ("black oxide", 2, OXIDE), ("green carbonate", 4, GREEN))):
        y, x = 3.4 - 1.5 * row, 0.0
        c.text((-0.2, y + 0.45), words, pos="left", gap=0)
        for m, name, colour in PARTS[:n]:
            c.polygon([(x, y), (x + s * m, y), (x + s * m, y + 0.9), (x, y + 0.9)], fill=colour, width=0.8)
            if name == "water":
                c.text((x + s * m + 0.15, y + 0.45), f"{m} water", pos="right", gap=0)
            elif name == "gas":
                c.label((x + s * m / 2, y + 0.45), f"{m}\\ \\ {ch.tex('CO2')}", pos="center", gap=0)
            else:
                c.text((x + s * m / 2, y + 0.45), f"{m} {name}" if name == "copper" else f"{m}", pos="center", gap=0)
            x += s * m
        assert abs(x - s * total) < 1e-9
